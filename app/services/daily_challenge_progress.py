from datetime import date

import sqlalchemy as sa

from app import db
from app.models import Exercise, Attempt, DailyChallengeMetadata


BADGE_THRESHOLDS = (
    (10, "Diamond"),
    (5, "Gold"),
    (3, "Silver"),
    (1, "Bronze")
)


def get_daily_challenge_for_date(user_id: int, challenge_date: date) -> Exercise | None:
    return db.session.scalar(
        sa.select(Exercise)
        .join(
            DailyChallengeMetadata,
            DailyChallengeMetadata.exercise_id
            == Exercise.id
        )
        .where(
            Exercise.exercise_type == "challenge",
            DailyChallengeMetadata.owner_user_id
            == user_id,
            DailyChallengeMetadata.challenge_date
            == challenge_date
        )
    )


def build_daily_challenge_progress(user_id: int) -> dict:
    completed_count = db.session.scalar(
        sa.select(
            sa.func.count(
                sa.distinct(Attempt.exercise_id)
            )
        )
        .select_from(Attempt)
        .join(
            Exercise,
            Exercise.id == Attempt.exercise_id
        )
        .join(
            DailyChallengeMetadata,
            DailyChallengeMetadata.exercise_id
            == Exercise.id
        )
        .where(
            Attempt.user_id == user_id,
            Attempt.passed.is_(True),
            Exercise.exercise_type == "challenge",
            DailyChallengeMetadata.owner_user_id
            == user_id
        )
    ) or 0

    current_badge = None

    for threshold, badge_name in BADGE_THRESHOLDS:
        if completed_count >= threshold:
            current_badge = {
                "name": badge_name,
                "threshold": threshold,
                "slug": badge_name.lower()
            }
            break

    ascending_thresholds = (
        (1, "Bronze"),
        (3, "Silver"),
        (5, "Gold"),
        (10, "Diamond")
    )

    next_badge = None

    for threshold, badge_name in ascending_thresholds:
        if completed_count < threshold:
            next_badge = {
                "name": badge_name,
                "threshold": threshold,
                "remaining": threshold - completed_count
            }
            break

    return {
        "completed": completed_count,
        "badge": current_badge,
        "next_badge": next_badge
    }