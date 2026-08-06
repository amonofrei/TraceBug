from datetime import date

import pytest

from app import db
from app.models import Attempt, DailyChallengeMetadata, Exercise, Topic, TransferExerciseMetadata, User


TEST_PASSWORD = "test-password"


def create_exercise(topic_id: int, exercise_number: int, title: str, *, exercise_type: str = "standard") -> Exercise:
    """Create an exercise for route-protection testing."""

    exercise = Exercise(
        topic_id=topic_id,
        exercise_number=exercise_number,
        title=title,
        description="Exercise used for route-protection testing.",
        expected_behaviour="The function should return the value.",
        starter_code=(
            "def return_value(value):\n"
            "    return value + 1\n"
        ),
        test_code="assert return_value(2) == 2",
        difficulty="Easy",
        bug_type="Calculation/operator",
        learning_goal="Practise tracing a simple calculation.",
        common_misconception=(
            "The learner may overlook an unnecessary operation."
        ),
        bug_explanation=(
            "The function changed the value instead of returning it."
        ),
        exercise_type=exercise_type,
    )

    db.session.add(exercise)
    db.session.flush()

    return exercise


@pytest.fixture
def route_protection_data(app):
    """Create two learners and private records owned by one of them."""

    owner = User(username="route_owner", email="route-owner@example.com")
    owner.set_password(TEST_PASSWORD)

    other_learner = User(username="other_route_learner", email="other-route-learner@example.com")
    other_learner.set_password(TEST_PASSWORD)

    topic = Topic(name="Route Protection Topic", description="Topic used for route-protection testing.")

    db.session.add_all([owner, other_learner, topic])
    db.session.flush()

    source_exercise = create_exercise(topic.id, 1, "Source Exercise")

    transfer_exercise = create_exercise(topic.id, 2, "Private Transfer Exercise", exercise_type="transfer")

    challenge = create_exercise(topic.id, 3, "Private Daily Challenge", exercise_type="challenge")

    transfer_metadata = TransferExerciseMetadata(
        exercise_id=transfer_exercise.id,
        source_exercise_id=source_exercise.id,
        owner_user_id=owner.id,
    )

    challenge_metadata = DailyChallengeMetadata(
        exercise_id=challenge.id,
        owner_user_id=owner.id,
        challenge_date=date.today(),
        generation_model="test-model",
    )

    owner_attempt = Attempt(
        user_id=owner.id,
        exercise_id=source_exercise.id,
        submitted_code=source_exercise.starter_code,
        passed=False,
        feedback="The exercise still fails.",
        feedback_type="warning",
        hints_used=0,
        run_code_uses=0,
    )

    db.session.add_all([transfer_metadata, challenge_metadata, owner_attempt])
    db.session.commit()

    return {
        "owner_attempt_id": owner_attempt.id,
        "transfer_exercise_id": transfer_exercise.id,
        "challenge_id": challenge.id,
        "other_username": other_learner.username,
    }


def login(client, username: str):
    """Log in one test learner."""

    response = client.post(
        "/login",
        data={
            "username": username,
            "password": TEST_PASSWORD,
        },
        follow_redirects=False,
    )

    assert response.status_code == 302


@pytest.mark.parametrize(
    "protected_url",
    [
        "/topics",
        "/attempts",
        "/debugging-profile",
        "/daily-challenge",
    ],
)
def test_protected_routes_require_login(client, protected_url):
    """Verify that protected pages redirect unauthenticated users."""

    response = client.get(
        protected_url,
        follow_redirects=False,
    )

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_learner_cannot_access_another_learners_private_records(client, route_protection_data):
    """
    Verify that changing a URL ID does not expose another learner's
    attempt, transfer exercise or daily challenge.
    """
    login(client, route_protection_data["other_username"])

    private_urls = [
        (
            f"/attempts/"
            f"{route_protection_data['owner_attempt_id']}"
        ),
        (
            f"/exercises/"
            f"{route_protection_data['transfer_exercise_id']}"
        ),
        (
            f"/daily-challenge/"
            f"{route_protection_data['challenge_id']}"
        ),
    ]

    for private_url in private_urls:
        response = client.get(private_url)

        assert response.status_code == 404


# run with:
# python -m pytest tests/test_route_protection.py -v

# to run all the tests:
# python -m pytest tests -v
