"""
This builder:

- prioritises exercises from the learner’s current practice areas
- falls back to standard exercises when the profile has limited evidence
- selects only one temporary challenge focus
- avoids recently used bug types where possible
- does not retain or return a core exercise ID
- returns controlled topic, skill and learning-goal information for AI generation

The selected exercise is used only to create the context. It will not become a permanent source relationship (like transfer practice).
"""

from typing import Any

import sqlalchemy as sa

from app import db
from app.models import Exercise, DailyChallengeMetadata

from app.services.debugging_profile import build_debugging_profile, BUG_TYPE_TO_AREA

MAX_FOCUS_EXERCISES = 5
MAX_RECENT_CHALLENGES = 5


def build_daily_challenge_context(user_id: int) -> dict[str, Any]:
    profile = build_debugging_profile(user_id)

    target_difficulty = (
        "Medium"
        if profile["has_core_activity"]
        else "Easy"
    )

    candidate_ids: list[int] = []

    # prioritise exercises from the learner's identified practice areas
    for area in profile["areas_to_improve"]:
        for exercise in area["exercises"]:
            exercise_id = exercise["id"]

            if exercise_id not in candidate_ids:
                candidate_ids.append(exercise_id)

            if len(candidate_ids) >= MAX_FOCUS_EXERCISES:
                break

        if len(candidate_ids) >= MAX_FOCUS_EXERCISES:
            break

    # fallback to core exercises when there is not enough profile evidence to identify improvement areas
    if len(candidate_ids) < MAX_FOCUS_EXERCISES:
        fallback_exercises = db.session.scalars(
            sa.select(Exercise)
            .where(
                Exercise.exercise_type == "standard",
                Exercise.topic_id.is_not(None),
                Exercise.bug_type.is_not(None),
                Exercise.learning_goal.is_not(None)
            )
            .order_by(
                Exercise.id.asc()
            )
        ).all()

        for exercise in fallback_exercises:
            if exercise.id not in candidate_ids:
                candidate_ids.append(exercise.id)

            if len(candidate_ids) >= MAX_FOCUS_EXERCISES:
                break

    candidate_exercises = db.session.scalars(
        sa.select(Exercise)
        .where(
            Exercise.id.in_(candidate_ids),
            Exercise.exercise_type == "standard"
        )
    ).all()

    candidate_by_id = {
        exercise.id: exercise
        for exercise in candidate_exercises
    }

    ordered_candidates = [
        candidate_by_id[exercise_id]
        for exercise_id in candidate_ids
        if exercise_id in candidate_by_id
    ]

    if not ordered_candidates:
        raise ValueError(
            "No core exercises are available for daily challenge generation."
        )

    recent_rows = db.session.execute(
        sa.select(
            Exercise.title,
            Exercise.bug_type
        )
        .join(
            DailyChallengeMetadata,
            DailyChallengeMetadata.exercise_id
            == Exercise.id
        )
        .where(
            DailyChallengeMetadata.owner_user_id
            == user_id
        )
        .order_by(
            DailyChallengeMetadata.generated_at.desc()
        )
        .limit(MAX_RECENT_CHALLENGES)
    ).all()

    recent_bug_types = {
        bug_type
        for _, bug_type in recent_rows
        if bug_type
    }

    # prefer a focus that has not been used in the learner's most recent challenges
    selected_exercise = next(
        (
            exercise
            for exercise in ordered_candidates
            if exercise.bug_type not in recent_bug_types
        ),
        ordered_candidates[0]
    )

    selected_skill_area = BUG_TYPE_TO_AREA.get(
        selected_exercise.bug_type,
        "Other debugging skills"
    )

    return {
        "user_id": user_id,
        "core_progress": {
            "total_solved": profile["total_solved"],
            "strengths": [
                strength["display_name"]
                for strength in profile["strengths"]
            ],
            "areas_to_improve": [
                area["display_name"]
                for area in profile["areas_to_improve"]
            ]
        },
        "challenge_focus": {
                "topic_id": selected_exercise.topic_id,
                "bug_type": selected_exercise.bug_type,
                "learning_goal": selected_exercise.learning_goal,
                "skill_area": selected_skill_area,
                "target_difficulty": target_difficulty
        },
        "recent_challenges": [
            {
                "title": title,
                "bug_type": bug_type
            }
            for title, bug_type in recent_rows
        ]
    }
