from app import db
from app.models import Attempt, Exercise, Topic, TransferExerciseMetadata, User
from app.services.debugging_profile import build_transfer_practice_profile


TEST_PASSWORD = "test-password"


def create_exercise(topic_id: int, exercise_number: int, title: str, *, exercise_type: str = "standard") -> Exercise:
    """Create an exercise for transfer-progress testing."""

    exercise = Exercise(
        topic_id=topic_id,
        exercise_number=exercise_number,
        title=title,
        description="Exercise used for transfer-progress testing.",
        expected_behaviour="The function should return the correct result.",
        starter_code=(
            "def example(value):\n"
            "    return value + 1\n"
        ),
        test_code="assert example(2) == 2",
        difficulty="Easy",
        bug_type="Calculation/operator",
        learning_goal="Practise identifying an incorrect calculation.",
        common_misconception="The learner may overlook the operator.",
        bug_explanation="The function changed the value unnecessarily.",
        exercise_type=exercise_type,
    )

    db.session.add(exercise)
    db.session.flush()

    return exercise


def create_transfer_exercise(topic_id: int, exercise_number: int, title: str, *, owner_user_id: int, source_exercise_id: int) -> Exercise:
    """Create a transfer exercise owned by one learner."""

    exercise = create_exercise(topic_id, exercise_number, title, exercise_type="transfer")

    metadata = TransferExerciseMetadata(
        exercise_id=exercise.id,
        source_exercise_id=source_exercise_id,
        owner_user_id=owner_user_id,
    )

    # store a test model name when the metadata model includes this field
    if hasattr(metadata, "model_name"):
        metadata.model_name = "test-model"

    db.session.add(metadata)
    db.session.flush()

    return exercise


def create_attempt(user_id: int, exercise_id: int, *, passed: bool, hints_used: int = 0) -> Attempt:
    """Create one assessed transfer-exercise attempt."""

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

    # assign the attempt ID immediately so attempt order is predictable
    db.session.flush()

    return attempt


def create_test_data():
    """Create two learners, one topic and one source exercise."""

    learner = User(
        username="transfer_test_learner",
        email="transfer-test@example.com",
    )
    learner.set_password(TEST_PASSWORD)

    other_learner = User(
        username="other_transfer_learner",
        email="other-transfer@example.com",
    )
    other_learner.set_password(TEST_PASSWORD)

    topic = Topic(
        name="Transfer Test Topic",
        description="Topic used for transfer-progress testing.",
    )

    db.session.add_all([learner, other_learner, topic])
    db.session.flush()

    source_exercise = create_exercise(topic.id, 1, "Source Exercise")

    return learner, other_learner, topic, source_exercise


def test_transfer_progress_has_empty_state(app):
    """A learner with no generated transfer exercises has zero transfer progress."""

    learner, _, _, _ = create_test_data()
    db.session.commit()

    progress = build_transfer_practice_profile(learner.id)

    assert progress["has_activity"] is False
    assert progress["generated"] == 0
    assert progress["attempted"] == 0
    assert progress["completed"] == 0
    assert progress["completion_rate"] == 0
    assert progress["first_attempt_solves"] == 0
    assert progress["completed_without_hints"] == 0

    assert all(
        milestone["achieved"] is False
        for milestone in progress["milestones"]
    )


def test_transfer_progress_calculates_main_metrics(app):
    """
    Verify generated, attempted and completed counts, completion rate,
    first-attempt solves and completion without hints.
    """
    learner, _, topic, source_exercise = create_test_data()

    first_transfer = create_transfer_exercise(
        topic.id,
        2,
        "First Transfer Exercise",
        owner_user_id=learner.id,
        source_exercise_id=source_exercise.id,
    )

    second_transfer = create_transfer_exercise(
        topic.id,
        3,
        "Second Transfer Exercise",
        owner_user_id=learner.id,
        source_exercise_id=source_exercise.id,
    )

    third_transfer = create_transfer_exercise(
        topic.id,
        4,
        "Third Transfer Exercise",
        owner_user_id=learner.id,
        source_exercise_id=source_exercise.id,
    )

    # completed on the first attempt without hints
    create_attempt(learner.id, first_transfer.id, passed=True)

    # a repeated successful attempt must not count as another completion
    create_attempt(learner.id, first_transfer.id, passed=True)

    # completed after one failed, hint-assisted attempt
    create_attempt(learner.id, second_transfer.id, passed=False, hints_used=1)
    create_attempt(learner.id, second_transfer.id, passed=True)

    # attempted but not completed
    create_attempt(learner.id, third_transfer.id, passed=False)

    db.session.commit()

    progress = build_transfer_practice_profile(learner.id)

    assert progress["has_activity"] is True
    assert progress["generated"] == 3
    assert progress["attempted"] == 3
    assert progress["completed"] == 2
    assert progress["completion_rate"] == 67
    assert progress["first_attempt_solves"] == 1
    assert progress["completed_without_hints"] == 1

    milestones = {
        milestone["name"]: milestone["achieved"]
        for milestone in progress["milestones"]
    }

    assert milestones["First transfer activity completed"] is True
    assert milestones["Three transfer activities completed"] is False


def test_transfer_progress_uses_only_owned_activity(app):
    """
    Verify that a learner's transfer progress excludes exercises owned
    by another learner and attempts submitted by another learner.
    """
    learner, other_learner, topic, source_exercise = create_test_data()

    learner_transfer = create_transfer_exercise(topic.id, 2, "Learner Transfer Exercise", owner_user_id=learner.id, source_exercise_id=source_exercise.id)

    other_transfer = create_transfer_exercise(topic.id, 3, "Other Learner Transfer Exercise", owner_user_id=other_learner.id, source_exercise_id=source_exercise.id)

    # this is the learner's only valid transfer completion
    create_attempt(learner.id, learner_transfer.id, passed=True)

    # this attempt must be excluded because the exercise belongs to another learner
    create_attempt(learner.id, other_transfer.id, passed=True)

    # this attempt must be excluded because it belongs to another user
    create_attempt(other_learner.id, learner_transfer.id, passed=True)

    db.session.commit()

    progress = build_transfer_practice_profile(learner.id)

    assert progress["generated"] == 1
    assert progress["attempted"] == 1
    assert progress["completed"] == 1
    assert progress["completion_rate"] == 100
    assert progress["first_attempt_solves"] == 1


# Run with:
# python -m pytest tests/test_transfer_progress.py -v