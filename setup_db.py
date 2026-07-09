from app import app, db
from app.models import Topic, Exercise, Hint, Attempt
from data.seed_data import EXERCISES
import sqlalchemy as sa


def clear_seed_data():
    # Delete dependent records
    db.session.execute(sa.delete(Hint))
    db.session.execute(sa.delete(Attempt))
    db.session.execute(sa.delete(Exercise))
    db.session.execute(sa.delete(Topic))
    db.session.commit()


def setup_database():
    #Create database tables
    db.create_all()

    # Clear existing seed data before inserting fresh data
    clear_seed_data()

    # Insert topics, exercise, and hints
    for topic_data in EXERCISES:
        topic = Topic(
            name=topic_data['name'],
            description=topic_data['description']
        )

        db.session.add(topic)
        db.session.flush()

        for exercise_data in topic_data['exercises']:
            exercise = Exercise(
                exercise_number=exercise_data['exercise_number'],
                title=exercise_data['title'],
                description=exercise_data["description"],
                expected_behaviour=exercise_data["expected_behaviour"],
                starter_code=exercise_data["starter_code"],
                test_code=exercise_data["test_code"],
                difficulty=exercise_data["difficulty"],

                # debugging metadata
                bug_type=exercise_data["bug_type"],
                learning_goal=exercise_data["learning_goal"],
                common_misconception=exercise_data["common_misconception"],
                bug_explanation=exercise_data["bug_explanation"],

                topic=topic
            )

            db.session.add(exercise)
            db.session.flush()

            for hint_data in exercise_data['hints']:
                hint = Hint(
                    exercise=exercise,
                    level=hint_data["level"],
                    content=hint_data["content"]
                )

                db.session.add(hint)

    db.session.commit()

    # TEST - start (to remove)
    topic_count = db.session.scalar(sa.select(sa.func.count(Topic.id)))
    exercise_count = db.session.scalar(sa.select(sa.func.count(Exercise.id)))
    hint_count = db.session.scalar(sa.select(sa.func.count(Hint.id)))

    print(f"Topics in database: {topic_count}")
    print(f"Exercises in database: {exercise_count}")
    print(f"Hints in database: {hint_count}")
    # TEST - end (to remove)

    print("Database setup completed successfully.")


if __name__ == "__main__":
    with app.app_context():
        setup_database()