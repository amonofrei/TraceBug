from typing import Any
from collections import defaultdict

import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise

from difflib import unified_diff


# helper function for inline visual comparison between attempts
def build_code_diff(previous_code: str, current_code: str) -> list[dict]:
    diff_lines = unified_diff(
        previous_code.splitlines(),
        current_code.splitlines(),
        lineterm=''
    )

    formatted_lines = []

    for line in diff_lines:
        if line.startswith(('---', '+++', '@@')):
            continue

        if line.startswith('+'):
            line_type = 'added'
        elif line.startswith('-'):
            line_type = 'removed'
        else:
            line_type = 'context'

        formatted_lines.append({
            'type': line_type,
            'content': line
        })

    return formatted_lines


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

    total_run_code_uses = sum(
        attempt.run_code_uses or 0
        for attempt in attempts
    )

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
                "hint_level_before_submission": attempt.hint_level,
                "run_code_uses_before_submission": attempt.run_code_uses or 0,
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

    source_exercise_data = None

    if exercise.is_transfer and exercise.transfer_metadata is not None:
        source_exercise = exercise.transfer_metadata.source_exercise

        if source_exercise is not None:
            source_exercise_data = {
                "id": source_exercise.id,
                "exercise_number": source_exercise.exercise_number,
                "title": source_exercise.title
            }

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
        "total_run_code_uses": total_run_code_uses,
        "exercise": {
            "exercise_number": exercise.exercise_number,
            "title": exercise.title,
            "description": exercise.description,
            "expected_behaviour": exercise.expected_behaviour,
            "starter_code": exercise.starter_code,
            "difficulty": exercise.difficulty,
            "bug_type": exercise.bug_type,
            "learning_goal": exercise.learning_goal,
            "exercise_type": exercise.exercise_type,
            "is_transfer": exercise.is_transfer,
            "source_exercise": source_exercise_data
        },
        "attempts": structured_attempts
    }
