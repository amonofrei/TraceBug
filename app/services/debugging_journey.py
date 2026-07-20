from typing import Any

import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise

def build_debugging_journey(
        user_id: int,
        exercise_id: int,
) -> dict[str, Any]:
    """
    Build an ordered debugging journey for one learner and exercise.

    Attempts are returned from oldest to newest so that changes between
    submissions can be analysed correctly.
    """
    if user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    if exercise_id <= 0:
        raise ValueError("exercise_id must be a positive integer.")

    exercise = db.session.get(Exercise, exercise_id)

    if exercise is None:
        raise ValueError("Exercise not found.")

    attempts = db.session.scalars(
        sa.select(Attempt)
        .where(
            Attempt.user_id == user_id,
            Attempt.exercise_id ==exercise_id,
        )
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc(),
        )
    ).all()

    structured_attempts: list[dict[str, Any]] = []
    first_successful_attempt_number: int | None = None

    for attempt_number, attempt in enumerate(attempts, start=1):
        if attempt.passed and first_successful_attempt_number is None:
            first_successful_attempt_number = attempt_number

        structured_attempts.append(
            {
                "attempt_id": attempt.id,
                "attempt_number": attempt_number,
                "submitted_code": attempt.submitted_code,
                "passed": attempt.passed,
                "feedback": attempt.feedback or "",
                "feedback_type": attempt.feedback_type,
                # this is the number of hints requested before this submission (previously named "hints_used")
                # renamed to prevent AI from incorrectly claiming that hints were used after or during an attempt
                "hints_used_before_submission": attempt.hints_used or 0,
                "submitted_at": (
                    attempt.timestamp.isoformat(timespec="seconds")
                    if attempt.timestamp
                    else None
                ),
             }
        )
        # test_code and bug_explanation were not included in the AI journey data
        # since they could reveal the intended correction, particularly when the learner
        # has not solved the exercise

    return {
        "user_id": user_id,
        "exercise_id": exercise_id,
        "has_attempts": bool(structured_attempts),
        "attempt_count": len(structured_attempts),
        "eventually_solved": (
            first_successful_attempt_number is not None
        ),
        "first_successful_attempt_number": (
            first_successful_attempt_number
        ),
        "total_hints_used": sum(
            attempt["hints_used_before_submission"]
            for attempt in structured_attempts
        ),
        "exercise": {
            "exercise_number": exercise.exercise_number,
            "title": exercise.title,
            "description": exercise.description,
            "expected_behaviour": exercise.expected_behaviour,
            "starter_code": exercise.starter_code,
            "difficulty": exercise.difficulty,
            "bug_type": exercise.bug_type,
            "learning_goal": exercise.learning_goal,
        },
        "attempts": structured_attempts
    }
