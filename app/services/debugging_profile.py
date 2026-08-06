"""Build the learner's debugging profile from stored attempts and exercises."""

from collections import defaultdict

import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise, TransferExerciseMetadata


MIN_EXERCISES_FOR_STRENGTH = 1

# skills per area -> changed from skills per type of bug
LEARNER_SKILL_AREAS = {
    "Making decisions with conditions": {
        "Boolean logic",
        "Boundary condition",
        "Boundary condition in method",
        "Branch return logic",
        "Condition ordering",
        "Range overlap",
        "any vs all",
    },

    "Controlling loops and repeated steps": {
        "Accumulator initialisation",
        "Accumulator reset",
        "Counting/filtering condition",
        "Initial value assumption",
        "Loop boundary",
        "Loop control",
        "While loop boundary",
    },

    "Returning values from functions": {
        "Default parameter handling",
        "Missing return",
        "Return placement",
        "Return vs print",
    },

    "Using calculations and operators": {
        "Assignment operator typo",
        "Calculation order",
        "Calculation/generalisation",
        "Calculation/operator",
        "Division operator",
        "Floor division",
        "Method calculation",
        "Modulo logic",
        "Modulo vs division",
        "Operator choice",
        "Operator precedence",
        "Operator precedence/grouping",
        "Percentage calculation",
        "Percentage formula",
        "Sign/order logic",
    },

    "Working with positions and slices": {
        "Index boundary",
        "Indexing",
        "Length vs index",
        "Reverse indexing boundary",
        "Slice step",
        "Slicing direction",
        "String indexing",
        "Tuple indexing",
    },

    "Working with dictionaries": {
        "Dictionary accumulation",
        "Dictionary assignment",
        "Dictionary iteration",
        "Dictionary key lookup",
        "Dictionary merge logic",
        "Dictionary update logic",
        "Keys vs values",
        "Keys vs values in calculation",
        "Nested dictionary access",
    },

    "Working with text": {
        "Built-in/string method choice",
        "Case normalisation",
        "Case sensitivity",
        "String and variable misuse",
        "String concatenation",
        "String concatenation order",
        "String method behaviour",
        "String method choice",
        "String slicing and methods",
        "String splitting",
        "String splitting and reconstruction",
    },

    "Converting and checking input": {
        "Boolean conversion misconception",
        "Boolean parsing",
        "Conversion before comparison",
        "Conversion inside loop",
        "Empty input handling",
        "Filtered count mismatch",
        "Float conversion",
        "Lexicographic comparison",
        "String-to-int conversion",
        "Type conversion before arithmetic",
    },

    "Using collections and built-in tools": {
        "Built-in argument",
        "Comprehension condition",
        "Comprehension expression",
        "Comprehension expression with zip",
        "Dictionary comprehension structure",
        "Membership direction",
        "Order preservation with sets",
        "Set difference direction",
        "Set operation choice",
        "Set uniqueness",
        "Subset direction",
        "Tuple construction order",
        "Tuple immutability",
        "enumerate start value",
        "zip inputs",
    },

    "Updating and preserving data": {
        "Aliasing/mutability",
        "Attribute assignment",
        "Attribute assignment mix-up",
        "Class variable vs instance variable",
        "List method return value",
        "Missing assignment",
        "Mutable default argument",
        "Mutation during iteration",
        "Object state update",
        "Percentage state update",
        "State update order",
        "Variable reassignment",
    },

    "Handling errors and invalid data": {
        "Check before risky access",
        "Conversion exception",
        "Dictionary exception",
        "Exception order",
        "Exception type",
        "Finally return override",
        "Missing-key handling",
        "Validation after conversion",
        "Validation condition",
    },
}

BUG_TYPE_TO_AREA = {
    bug_type: area_name
    for area_name, bug_types in LEARNER_SKILL_AREAS.items()
    for bug_type in bug_types
}

def build_transfer_practice_profile(
    user_id: int
) -> dict:
    """
    Build separate metrics for transfer practice owned by one learner.
    """

    transfer_exercises = db.session.scalars(
        sa.select(Exercise)
        .join(
            TransferExerciseMetadata,
            TransferExerciseMetadata.exercise_id
            == Exercise.id
        )
        .where(
            Exercise.exercise_type == "transfer",
            TransferExerciseMetadata.owner_user_id
            == user_id
        )
        .order_by(
            TransferExerciseMetadata.generated_at.asc(),
            Exercise.id.asc()
        )
    ).all()

    transfer_attempts = db.session.scalars(
        sa.select(Attempt)
        .join(
            Exercise,
            Exercise.id == Attempt.exercise_id
        )
        .join(
            TransferExerciseMetadata,
            TransferExerciseMetadata.exercise_id
            == Exercise.id
        )
        .where(
            Attempt.user_id == user_id,
            Exercise.exercise_type == "transfer",
            TransferExerciseMetadata.owner_user_id
            == user_id
        )
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc()
        )
    ).all()

    transfer_attempts_by_exercise = defaultdict(list)

    for attempt in transfer_attempts:
        transfer_attempts_by_exercise[
            attempt.exercise_id
        ].append(attempt)

    generated_count = len(transfer_exercises)

    attempted_count = len(
        transfer_attempts_by_exercise
    )

    completed_count = 0
    first_attempt_solves = 0
    completed_without_hints = 0

    for attempts_for_exercise in (
        transfer_attempts_by_exercise.values()
    ):
        first_success_index = next(
            (
                index
                for index, attempt
                in enumerate(attempts_for_exercise)
                if attempt.passed
            ),
            None
        )

        if first_success_index is None:
            continue

        completed_count += 1

        if first_success_index == 0:
            first_attempt_solves += 1

        attempts_to_first_success = (
            attempts_for_exercise[
                :first_success_index + 1
            ]
        )

        hints_before_first_success = sum(
            attempt.hints_used or 0
            for attempt in attempts_to_first_success
        )

        if hints_before_first_success == 0:
            completed_without_hints += 1

    completion_rate = (
        round(
            completed_count
            / attempted_count
            * 100
        )
        if attempted_count
        else 0
    )

    milestones = [
        {
            "name": "First transfer activity completed",
            "achieved": completed_count >= 1
        },
        {
            "name": "First transfer activity completed without hints",
            "achieved": completed_without_hints >= 1
        },
        {
            "name": "First transfer activity completed on the first attempt.",
            "achieved": first_attempt_solves >= 1
        },
        {
            "name": "Three transfer activities completed",
            "achieved": completed_count >= 3
        }
    ]

    return {
        "has_activity": generated_count > 0,
        "generated": generated_count,
        "attempted": attempted_count,
        "completed": completed_count,
        "completion_rate": completion_rate,
        "first_attempt_solves": first_attempt_solves,
        "completed_without_hints":
            completed_without_hints,
        "milestones": milestones
    }

### returns progress stats, strengths, improvement areas and milestones
def build_debugging_profile(user_id: int) -> dict:
    # keep existing profile statistics limited to core exercises
    attempts = db.session.scalars(
        sa.select(Attempt)
        .join(
            Exercise,
            Exercise.id == Attempt.exercise_id
        )
        .where(
            Attempt.user_id == user_id,
            Exercise.exercise_type == "standard"
        )
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc()
        )
    ).all()

    # exclude generated exercises from curriculum completion requirements
    exercises = db.session.scalars(
        sa.select(Exercise)
        .where(Exercise.exercise_type == "standard")
    ).all()

    exercises_by_id = {
        exercise.id: exercise
        for exercise in exercises
    }

    ### group attempts by exercise
    attempts_by_exercise = defaultdict(list)

    for attempt in attempts:
        attempts_by_exercise[attempt.exercise_id].append(attempt)

    solved_exercise_ids = set()
    difficulty_completed = defaultdict(int)

    skill_area_stats = defaultdict(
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

        area_name = BUG_TYPE_TO_AREA.get(
            bug_type,
            "Other debugging skills",
        )

        area_stats = skill_area_stats[area_name]

        area_stats["attempted_exercises"].add(exercise_id)

        area_stats["failed_attempts"] += sum(
            1
            for attempt in exercise_attempts
            if not attempt.passed
        )

        area_stats["hints_used"] += sum(
            attempt.hints_used or 0
            for attempt in exercise_attempts
        )

        if first_pass_index is not None:
            solved_exercise_ids.add(exercise_id)
            area_stats["solved_exercises"] += 1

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
    area_summary = []

    for area_name, stats in skill_area_stats.items():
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

        area_summary.append({
            "display_name": area_name,
            "exercises": [
                {
                    "id": exercise_id,
                    "title": exercises_by_id[exercise_id].title,
                    "solved": exercise_id in solved_exercise_ids,
                }
                for exercise_id in sorted(
                    stats["attempted_exercises"],
                    key=lambda exercise_id: (
                        exercise_id in solved_exercise_ids,
                        exercise_id,
                    ),
                )
                if exercise_id in exercises_by_id
            ],
            "attempted": attempted_count,
            "solved": stats["solved_exercises"],
            "failed_attempts": stats["failed_attempts"],
            "hints_used": stats["hints_used"],
            "success_rate": success_rate
        })

    strengths = sorted(
        [
            item
            for item in area_summary
            if (
                item["attempted"] >= MIN_EXERCISES_FOR_STRENGTH
                and item["solved"] == item["attempted"]
            )
        ],
        key=lambda item: (
            item["solved"],
            item["success_rate"],
        ),
        reverse=True,
    )[:3]

    areas_to_improve = sorted(
        [
            item
            for item in area_summary
            if (
                item["attempted"] >= 2
                and item["solved"] < item["attempted"]
                and item["failed_attempts"] >= 2
            )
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
            "name": "First exercise completed on the first attempt.",
            "achieved": first_attempt_solves >= 1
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

    transfer_practice = build_transfer_practice_profile(user_id)

    return {
        "has_activity": bool(attempts) or transfer_practice["has_activity"],
        "has_core_activity": bool(attempts),
        "has_attempt_activity": (
            bool(attempts)
            or transfer_practice["attempted"] > 0
        ),
        "total_attempts": len(attempts),
        "total_solved": total_solved,
        "topics_completed": len(completed_topic_ids),
        "first_attempt_solves": first_attempt_solves,
        "independent_solves": independent_solves,
        "solved_after_failure": solved_after_failure,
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
        "milestones": milestones,

        "transfer_practice": transfer_practice
    }
