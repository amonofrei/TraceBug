### Learner's debugging profile built from stored attempts and exercises"""

from collections import defaultdict

import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise


### returns progress stats, strengths, improvement areas and milestones
def build_debugging_profile(user_id: int) -> dict:
    attempts = db.session.scalars(
        sa.select(Attempt)
        .where(Attempt.user_id == user_id)
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc()
        )
    ).all()

    exercises = db.session.scalars(
        sa.select(Exercise)
    ).all()

    ### group attempts by exercise
    attempts_by_exercise = defaultdict(list)

    for attempt in attempts:
        attempts_by_exercise[attempt.exercise_id].append(attempt)

    solved_exercise_ids = set()
    difficulty_completed = defaultdict(int)

    bug_type_stats = defaultdict(
        lambda: {
            "attempted_exercises": set(),
            "solved_exercises": 0,
            "failed_attempts": 0,
            "hints_used": 0
        }
    )

    first_attempt_solves = 0
    independent_solves = 0
    solved_after_failure = 0
    solved_after_hint = 0

    ### analyse attempt for each exercise
    for exercise_id, exercise_attempts in attempts_by_exercise.items():
        exercise = exercise_attempts[0].exercise

        first_pass_index = next(
            (
                index
                for index, attempt in enumerate(exercise_attempts)
                if attempt.passed
            ),
            None
        )

        bug_type = exercise.bug_type or "Uncategorised"
        bug_stats = bug_type_stats[bug_type]

        bug_stats["attempted_exercises"].add(exercise_id)

        bug_stats["failed_attempts"] += sum(
            1
            for attempt in exercise_attempts
            if not attempt.passed
        )

        bug_stats["hints_used"] += sum(
            attempt.hints_used or 0
            for attempt in exercise_attempts
        )

        if first_pass_index is not None:
            solved_exercise_ids.add(exercise_id)
            bug_stats["solved_exercises"] += 1

            difficulty = (
                exercise.difficulty.capitalize()
                if exercise.difficulty
                else "Unspecified"
            )

            difficulty_completed[difficulty] += 1

            attempts_before_first_pass = exercise_attempts[
                :first_pass_index + 1
            ]

            hints_before_first_pass = sum(
                attempt.hints_used or 0
                for attempt in attempts_before_first_pass
            )

            if first_pass_index == 0:
                first_attempt_solves += 1

            if first_pass_index > 0:
                solved_after_failure += 1

            if hints_before_first_pass == 0:
                independent_solves += 1
            else:
                solved_after_hint += 1

    ### calculate topic completion
    exercises_by_topic = defaultdict(set)
    solved_by_topic = defaultdict(set)
    easy_exercises_by_topic = defaultdict(set)

    for exercise in exercises:
        exercises_by_topic[exercise.topic_id].add(exercise.id)

        if exercise.id in solved_exercise_ids:
            solved_by_topic[exercise.topic_id].add(exercise.id)

        if (
            exercise.difficulty
            and exercise.difficulty.lower() == "easy"
        ):
            easy_exercises_by_topic[exercise.topic_id].add(
                exercise.id
            )

    completed_topic_ids = {
        topic_id
        for topic_id, topic_exercise_ids
        in exercises_by_topic.items()
        if (
            topic_exercise_ids
            and topic_exercise_ids.issubset(
                solved_by_topic[topic_id]
            )
        )
    }

    completed_easy_topic_ids = {
        topic_id
        for topic_id, easy_exercise_ids
        in easy_exercises_by_topic.items()
        if (
            easy_exercise_ids
            and easy_exercise_ids.issubset(
                solved_by_topic[topic_id]
            )
        )
    }

    ### summarise performance by bug type
    bug_type_summary = []

    for bug_type, stats in bug_type_stats.items():
        attempted_count = len(
            stats["attempted_exercises"]
        )

        success_rate = (
            round(
                stats["solved_exercises"]
                / attempted_count
                * 100
            )
            if attempted_count
            else 0
        )

        bug_type_summary.append({
            "bug_type": bug_type,
            "attempted": attempted_count,
            "solved": stats["solved_exercises"],
            "failed_attempts": stats["failed_attempts"],
            "hints_used": stats["hints_used"],
            "success_rate": success_rate
        })

    strengths = sorted(
        [
            item
            for item in bug_type_summary
            if item["solved"] > 0
        ],
        key=lambda item: (
            item["solved"],
            item["success_rate"]
        ),
        reverse=True
    )[:3]

    areas_to_improve = sorted(
        [
            item
            for item in bug_type_summary
            if item["failed_attempts"] >= 2
        ],
        key=lambda item: (
            item["failed_attempts"],
            item["hints_used"]
        ),
        reverse=True
    )[:3]

    total_solved = len(solved_exercise_ids)

    milestones = [
        {
            "name": "First bug fixed",
            "achieved": total_solved >= 1
        },
        {
            "name": "Five exercises solved",
            "achieved": total_solved >= 5
        },
        {
            "name": "First topic completed",
            "achieved": len(completed_topic_ids) >= 1
        },
        {
            "name": "First independent solve",
            "achieved": independent_solves >= 1
        },
        {
            "name": "Solved after revising a failed attempt",
            "achieved": solved_after_failure >= 1
        },
        {
            "name": "Improved after using a hint",
            "achieved": solved_after_hint >= 1
        },
        {
            "name": "Completed all Easy exercises in a topic",
            "achieved": len(completed_easy_topic_ids) >= 1
        }
    ]

    return {
        "has_activity": bool(attempts),
        "total_attempts": len(attempts),
        "total_solved": total_solved,
        "topics_completed": len(completed_topic_ids),
        "first_attempt_solves": first_attempt_solves,
        "independent_solves": independent_solves,
        "total_hints_used": sum(
            attempt.hints_used or 0
            for attempt in attempts
        ),
        "difficulty_completed": {
            "Easy": difficulty_completed["Easy"],
            "Medium": difficulty_completed["Medium"],
            "Hard": difficulty_completed["Hard"]
        },
        "strengths": strengths,
        "areas_to_improve": areas_to_improve,
        "milestones": milestones
    }