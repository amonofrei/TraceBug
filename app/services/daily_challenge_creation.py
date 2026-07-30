from datetime import date
from typing import Any

from flask import current_app

from app import db
from app.models import Exercise, Hint, DailyChallengeMetadata


REQUIRED_FOCUS_FIELDS = {
    "topic_id",
    "bug_type",
    "learning_goal",
    "target_difficulty"
}

ALLOWED_DIFFICULTIES = {
    "Easy",
    "Medium",
    "Hard"
}


def create_daily_challenge(
    *,
    owner_user_id: int,
    challenge_date: date,
    challenge_focus: dict[str, Any],
    generated: dict[str, Any]
) -> Exercise:
    if not isinstance(challenge_focus, dict):
        raise ValueError("The daily challenge focus must be an object.")

    missing_fields = REQUIRED_FOCUS_FIELDS - challenge_focus.keys()

    if missing_fields:
        raise ValueError(
            "The daily challenge focus is missing: "
            + ", ".join(sorted(missing_fields))
        )

    if challenge_focus["target_difficulty"] not in ALLOWED_DIFFICULTIES:
        raise ValueError("The daily challenge difficulty is invalid.")

    challenge = Exercise(
        topic_id=challenge_focus["topic_id"],
        exercise_number=None,
        exercise_type="challenge",
        title=generated["title"],
        description=generated["description"],
        expected_behaviour=generated["expected_behaviour"],
        starter_code=generated["starter_code"],
        test_code=generated["test_code"],
        difficulty=challenge_focus["target_difficulty"],

        # keep the controlled classification selected from the learner's core profile
        bug_type=challenge_focus["bug_type"],
        learning_goal=challenge_focus["learning_goal"],

        common_misconception=generated[
            "common_misconception"
        ],
        bug_explanation=generated[
            "bug_explanation"
        ]
    )

    challenge.daily_challenge_metadata = (
        DailyChallengeMetadata(
            owner_user_id=owner_user_id,
            challenge_date=challenge_date,
            generation_model=current_app.config.get(
                "OPENAI_MODEL"
            )
        )
    )

    # store one generated clue using the existing Hint model
    challenge.hints = [
        Hint(
            level=1,
            content=generated["clue"]
        )
    ]

    db.session.add(challenge)
    db.session.commit()

    return challenge