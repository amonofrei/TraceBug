"""
Save the transfer exercise cleanly (persistence service)

External service to avoid complicating routes.py.
"""

from typing import Any

from flask import current_app

from app import db
from app.models import Exercise, Hint, TransferExerciseMetadata


def create_transfer_exercise(
        *,
        owner_user_id: int,
        source_exercise:Exercise,
        generated: dict[str, Any]
) -> Exercise:
    """ Store a validated transfer exercise and its generated hints."""

    if source_exercise.is_transfer:
        raise ValueError(
            "A transfer exercise cannot be generated "
            "from another transfer exercise."
        )

    transfer = Exercise(
        topic_id=source_exercise.topic_id,
        exercise_number=None,
        exercise_type="transfer",
        title=generated["title"],
        description=generated["description"],
        expected_behaviour=generated["expected_behaviour"],
        starter_code=generated["starter_code"],
        test_code=generated["test_code"],

        # retain the source exercise's classification
        difficulty=source_exercise.difficulty,
        bug_type=source_exercise.bug_type,
        learning_goal=source_exercise.learning_goal,

        common_misconception=generated["common_misconception"],
        bug_explanation=generated["bug_explanation"]
    )

    transfer.transfer_metadata = TransferExerciseMetadata(
        owner_user_id=owner_user_id,
        source_exercise_id=source_exercise.id,
        generation_model=current_app.config["OPENAI_TRANSFER_MODEL"]
    )

    transfer.hints = [
        Hint(
            level=hint["level"],
            content=hint["content"]
        )
        for hint in generated["hints"]
    ]

    db.session.add(transfer)
    db.session.commit()

    return transfer