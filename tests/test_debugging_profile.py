from app import db
from app.models import Attempt, Exercise, Topic, User
from app.services.debugging_profile import build_debugging_profile


def create_exercise(topic_id: int, exercise_number: int, title: str, *, difficulty: str = "Easy", bug_type: str = "Calculation/operator", exercise_type: str = "standard") -> Exercise:
    """Create an exercise with the fields required by the profile builder."""

    exercise = Exercise(
        topic_id=topic_id,
        exercise_number=exercise_number,
        title=title,
        description="Exercise used for automated profile testing.",
        expected_behaviour="The function should return the correct result.",
        starter_code=(
            "def example(value):\n"
            "    return value\n"
        ),
        test_code="assert example(2) == 2",
        difficulty=difficulty,
        bug_type=bug_type,
        learning_goal="Practise identifying and correcting Python bugs.",
        common_misconception="The learner may misunderstand the faulty logic.",
        bug_explanation="The original function contained incorrect logic.",
        exercise_type=exercise_type,
    )

    db.session.add(exercise)
    db.session.flush()

    return exercise


def create_attempt(user_id: int, exercise_id: int, *, passed: bool, hints_used: int = 0) -> Attempt:
    """Create one stored attempt for an exercise."""

    attempt = Attempt(
        user_id=user_id,
        exercise_id=exercise_id,
        submitted_code=(
            "def example(value):\n"
            "    return value\n"
        ),
        passed=passed,
        feedback=(
            "Correct solution."
            if passed
            else "The solution did not pass all tests."
        ),
        feedback_type="success" if passed else "warning",
        hints_used=hints_used,
        run_code_uses=0,
    )

    db.session.add(attempt)

    return attempt


def create_profile_users_and_topic():
    """Create two learners and one topic for profile testing."""

    learner = User(username="profile_test_learner", email="profile-test@example.com")
    learner.set_password("test-password")

    other_learner = User(username="other_profile_learner", email="other-profile@example.com")
    other_learner.set_password("test-password")

    topic = Topic(name="Profile Test Topic", description="Topic used for automated profile testing.")

    db.session.add_all([learner, other_learner, topic])
    db.session.flush()

    return learner, other_learner, topic


def test_profile_has_correct_empty_state(app):
    """A learner with no attempts should receive an empty profile."""

    learner, _, _ = create_profile_users_and_topic()
    db.session.commit()

    profile = build_debugging_profile(learner.id)

    assert profile["has_activity"] is False
    assert profile["has_core_activity"] is False
    assert profile["total_attempts"] == 0
    assert profile["total_solved"] == 0
    assert profile["topics_completed"] == 0
    assert profile["first_attempt_solves"] == 0
    assert profile["independent_solves"] == 0
    assert profile["solved_after_failure"] == 0
    assert profile["total_hints_used"] == 0

    assert profile["difficulty_completed"] == {"Easy": 0, "Medium": 0, "Hard": 0}

    assert profile["strengths"] == []
    assert profile["areas_to_improve"] == []


def test_profile_calculates_core_progress_and_milestones(app):
    """
    Verify the main profile statistics using one first-attempt solve and
    one exercise solved after a failed, hint-assisted attempt.
    """
    learner, _, topic = create_profile_users_and_topic()

    easy_exercise = create_exercise(topic.id, 1, "Easy First-Attempt Exercise", difficulty="Easy")

    medium_exercise = create_exercise(topic.id, 2, "Medium Revised Exercise", difficulty="Medium", bug_type="Return placement")

    # the first exercise is solved independently on the first attempt
    create_attempt(learner.id, easy_exercise.id, passed=True)

    # the second exercise is solved after one failed attempt and one hint
    create_attempt(learner.id, medium_exercise.id, passed=False, hints_used=1)
    create_attempt(learner.id, medium_exercise.id, passed=True)

    db.session.commit()

    profile = build_debugging_profile(learner.id)

    assert profile["has_core_activity"] is True
    assert profile["total_attempts"] == 3
    assert profile["total_solved"] == 2
    assert profile["topics_completed"] == 1

    assert profile["first_attempt_solves"] == 1
    assert profile["independent_solves"] == 1
    assert profile["solved_after_failure"] == 1
    assert profile["total_hints_used"] == 1

    assert profile["difficulty_completed"] == {"Easy": 1, "Medium": 1, "Hard": 0}

    milestones = {
        milestone["name"]: milestone["achieved"]
        for milestone in profile["milestones"]
    }

    assert milestones["First bug fixed"] is True
    assert milestones["First topic completed"] is True
    assert milestones["First independent solve"] is True
    assert milestones["Solved after revising a failed attempt"] is True
    assert milestones["Improved after using a hint"] is True
    assert milestones["Five exercises solved"] is False


def test_profile_identifies_strength_and_improvement_area(app):
    """
    Verify that the profile identifies a demonstrated skill and a
    recurring difficulty using its normal evidence thresholds.
    """
    learner, _, topic = create_profile_users_and_topic()

    calculation_one = create_exercise(topic.id, 1, "Calculation Exercise One", bug_type="Calculation/operator")
    calculation_two = create_exercise(topic.id, 2, "Calculation Exercise Two", bug_type="Operator choice")

    return_one = create_exercise(topic.id, 3, "Return Exercise One", bug_type="Return placement")
    return_two = create_exercise(topic.id, 4, "Return Exercise Two", bug_type="Missing return")

    # both calculation exercises are completed successfully
    create_attempt(learner.id, calculation_one.id, passed=True)
    create_attempt(learner.id, calculation_two.id, passed=True)

    # one return exercise is solved, while the other has two failures
    create_attempt(learner.id, return_one.id, passed=True)
    create_attempt(learner.id, return_two.id, passed=False)
    create_attempt(learner.id, return_two.id, passed=False, hints_used=1)

    db.session.commit()

    profile = build_debugging_profile(learner.id)

    strength_names = {
        item["display_name"]
        for item in profile["strengths"]
    }

    improvement_names = {
        item["display_name"]
        for item in profile["areas_to_improve"]
    }

    assert "Using calculations and operators" in strength_names
    assert "Returning values from functions" in improvement_names


def test_core_profile_excludes_generated_and_other_user_attempts(app):
    """
    Verify that core statistics use only the current learner's attempts
    on standard exercises.
    """
    learner, other_learner, topic = create_profile_users_and_topic()

    standard_exercise = create_exercise(topic.id, 1, "Standard Exercise")
    other_standard_exercise = create_exercise(topic.id, 2, "Other Standard Exercise")
    transfer_exercise = create_exercise(topic.id, 3, "Transfer Exercise", exercise_type="transfer")
    challenge_exercise = create_exercise(topic.id, 4, "Daily Challenge", exercise_type="challenge")

    # this is the only attempt that should enter the learner's core profile
    create_attempt(learner.id, standard_exercise.id, passed=True)

    # generated activities must not inflate core profile statistics
    create_attempt(learner.id, transfer_exercise.id, passed=True, hints_used=2)
    create_attempt(learner.id, challenge_exercise.id, passed=True, hints_used=2)

    # another learner's standard attempt must also be excluded
    create_attempt(other_learner.id, other_standard_exercise.id, passed=True, hints_used=2)

    db.session.commit()

    profile = build_debugging_profile(learner.id)

    assert profile["total_attempts"] == 1
    assert profile["total_solved"] == 1
    assert profile["first_attempt_solves"] == 1
    assert profile["independent_solves"] == 1
    assert profile["total_hints_used"] == 0


def test_profile_identifies_skill_after_one_completed_exercise(app):
    learner, _, topic = create_profile_users_and_topic()

    exercise = create_exercise(topic.id, 1, "Single Calculation Exercise", bug_type="Calculation/operator")

    create_attempt(learner.id, exercise.id, passed=True)

    db.session.commit()

    profile = build_debugging_profile(learner.id)

    strength_names = {
        item["display_name"]
        for item in profile["strengths"]
    }

    assert "Using calculations and operators" in strength_names


# run with:
# python -m pytest tests/test_debugging_profile.py -v
