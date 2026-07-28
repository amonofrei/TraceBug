from typing import Any

import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise


def build_transfer_exercise_context(
    user_id: int,
    exercise_id: int
) -> dict[str, Any]:
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer")

    if exercise_id <= 0:
        raise ValueError("exercise_id must be a positive integer")

    exercise = db.session.get(Exercise, exercise_id)

    if exercise is None:
        raise ValueError("Exercise not found")

    successful_attempt_id = db.session.scalar(
        sa.select(Attempt.id)
        .where(
            Attempt.user_id == user_id,
            Attempt.exercise_id == exercise_id,
            Attempt.passed.is_(True)
        )
        .limit(1)
    )

    if successful_attempt_id is None:
        raise ValueError(
            "The exercise must be solved before transfer practice "
            "can be generated"
        )

    return {
        "source_exercise_id": exercise.id,
        "title": exercise.title,
        "difficulty": exercise.difficulty,
        "bug_type": exercise.bug_type,
        "expected_behaviour": exercise.expected_behaviour,
        "starter_code": exercise.starter_code,
        "learning_goal": exercise.learning_goal,
        "common_misconception": exercise.common_misconception,
        "bug_explanation": exercise.bug_explanation
    }
