from app import db, login
from werkzeug.security import generate_password_hash, check_password_hash
import sqlalchemy.orm as so
import sqlalchemy as sa
from typing import Optional
from datetime import date, datetime, timezone
from flask_login import UserMixin


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(65), index=True, unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(150), index=True, unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(255))

    attempts: so.Mapped[list['Attempt']] = so.relationship(back_populates='user')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return '<User {}>'.format(self.username)


@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))


class Attempt(db.Model):
    __tablename__ = 'attempts'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)

    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('users.id'), index=True)
    exercise_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('exercises.id'), index=True)

    submitted_code: so.Mapped[str] = so.mapped_column(sa.Text())
    passed: so.Mapped[bool] = so.mapped_column(default=False)
    feedback: so.Mapped[Optional[str]] = so.mapped_column(sa.Text())
    feedback_type: so.Mapped[Optional[str]] = so.mapped_column(sa.String(20))
    hints_used: so.Mapped[int] = so.mapped_column(default=0)

    # hint level displayed before this submission
    # None means that no hint was requested
    hint_level: so.Mapped[Optional[int]] = so.mapped_column(nullable=True)

    run_code_uses: so.Mapped[int] = so.mapped_column(default=0, nullable=False)
    timestamp: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), index=True, nullable=False, default=lambda:datetime.now(timezone.utc))

    user: so.Mapped['User'] = so.relationship(back_populates='attempts')
    exercise: so.Mapped['Exercise'] = so.relationship(back_populates='attempts')

    def __repr__(self):
        return f'<Attempt user={self.user_id} exercise={self.exercise_id} passed={self.passed}>'


class Topic(db.Model):
    __tablename__ = 'topics'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    name: so.Mapped[str] = so.mapped_column(sa.String(100), unique=True, index=True)
    description: so.Mapped[Optional[str]] = so.mapped_column(sa.Text())

    exercises: so.Mapped[list['Exercise']] = so.relationship(back_populates='topic')

    def __repr__(self):
        return f'<Topic {self.name}>'


class Exercise(db.Model):
    __tablename__ = 'exercises'

    __table_args__ = (sa.CheckConstraint("exercise_type IN ('standard', 'transfer', 'challenge')", name="ck_exercise_type"),) # ck = check constraint

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    # generated transfer exercises and daily challenges do not use core exercise numbers
    exercise_number: so.Mapped[Optional[int]] = so.mapped_column(nullable=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(150))
    description: so.Mapped[Optional[str]] = so.mapped_column(sa.Text())
    expected_behaviour: so.Mapped[str] = so.mapped_column(sa.Text())
    starter_code: so.Mapped[str] = so.mapped_column(sa.Text())
    test_code: so.Mapped[str] = so.mapped_column(sa.Text())
    difficulty: so.Mapped[Optional[str]] = so.mapped_column(sa.String(50))

    # debugging metadata
    bug_type: so.Mapped[str] = so.mapped_column(sa.String(100))
    learning_goal: so.Mapped[str] = so.mapped_column(sa.Text())
    common_misconception: so.Mapped[str] = so.mapped_column(sa.Text())
    bug_explanation: so.Mapped[str] = so.mapped_column(sa.Text())

    # distinguishes core, transfer and daily challenge exercises
    exercise_type: so.Mapped[str] = so.mapped_column(sa.String(20), nullable=False, default="standard", server_default="standard")

    topic_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('topics.id'), index=True)
    topic: so.Mapped['Topic'] = so.relationship(back_populates='exercises')

    attempts: so.Mapped[list['Attempt']] = so.relationship(back_populates='exercise')
    hints: so.Mapped[list['Hint']] = so.relationship(back_populates='exercise')

    transfer_metadata:so.Mapped[Optional["TransferExerciseMetadata"]] = so.relationship(foreign_keys="TransferExerciseMetadata.exercise_id", back_populates="exercise", uselist=False, cascade="all, delete-orphan", single_parent=True) # one-to-one relationship

    daily_challenge_metadata: so.Mapped[Optional["DailyChallengeMetadata"]] = so.relationship(foreign_keys="DailyChallengeMetadata.exercise_id", back_populates="exercise", uselist=False, cascade="all, delete-orphan", single_parent=True) # one-to-one relationship

    @property
    def is_standard(self) -> bool:
        return self.exercise_type == "standard"

    @property
    def is_transfer(self) -> bool:
        return self.exercise_type == "transfer"

    @property
    def is_challenge(self) -> bool:
        return self.exercise_type == "challenge"

    def __repr__(self):
        return f'<Exercise {self.title}>'


class TransferExerciseMetadata(db.Model):
    __tablename__ = 'transfer_exercise_metadata'

    exercise_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("exercises.id", ondelete="CASCADE"), primary_key=True)
    owner_user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("users.id"), nullable=False, index=True)
    source_exercise_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("exercises.id"), nullable=False, index=True)
    generated_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    generation_model: so.Mapped[str | None] = so.mapped_column(sa.String(100), nullable=True)

    exercise: so.Mapped["Exercise"] = so.relationship(foreign_keys=[exercise_id], back_populates="transfer_metadata")
    source_exercise: so.Mapped["Exercise"] = so.relationship(foreign_keys=[source_exercise_id])
    owner: so.Mapped["User"] = so.relationship(foreign_keys=[owner_user_id])


class DailyChallengeMetadata(db.Model):
    __tablename__ = "daily_challenge_metadata"

    __table_args__ = (sa.UniqueConstraint("owner_user_id", "challenge_date", name="uq_daily_challenge_owner_date"),) # uq = unique constraint

    exercise_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("exercises.id", ondelete="CASCADE"), primary_key=True)
    owner_user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("users.id"), nullable=False, index=True)
    challenge_date: so.Mapped[date] = so.mapped_column(sa.Date, nullable=False, index=True)
    generated_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(timezone.utc))
    generation_model: so.Mapped[Optional[str]] = so.mapped_column(sa.String(100), nullable=True)

    exercise: so.Mapped["Exercise"] = so.relationship(foreign_keys=[exercise_id], back_populates="daily_challenge_metadata")
    owner: so.Mapped["User"] = so.relationship(foreign_keys=[owner_user_id])


class Hint(db.Model):
    __tablename__ = 'hints'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    exercise_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey('exercises.id'), index=True)
    level: so.Mapped[int] = so.mapped_column() # 1, 2, or 3
    content: so.Mapped[str] = so.mapped_column(sa.Text())

    exercise: so.Mapped['Exercise'] = so.relationship(back_populates='hints')

    def __repr__(self):
        return f'<Hint exercise={self.exercise_id} level={self.level}>'