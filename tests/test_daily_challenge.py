from datetime import date, timedelta
from types import SimpleNamespace

import sqlalchemy as sa

from app import db
from app.models import Attempt, DailyChallengeMetadata, Exercise, Hint, Topic, User
from app.routes import get_exercise_session_keys
from app.services.daily_challenge_progress import build_daily_challenge_progress, get_daily_challenge_for_date

import app.routes as routes_module


TEST_PASSWORD = "test-password"


def create_users_and_topic():
    """Create two learners and one topic for challenge testing."""

    learner = User(username="challenge_test_learner", email="challenge-test@example.com")
    learner.set_password(TEST_PASSWORD)

    other_learner = User(username="other_challenge_learner", email="other-challenge@example.com")
    other_learner.set_password(TEST_PASSWORD)

    topic = Topic(name="Challenge Test Topic", description="Topic used for daily challenge testing.")

    db.session.add_all([learner, other_learner, topic])
    db.session.flush()

    return learner, other_learner, topic


def create_challenge(topic_id: int, owner_user_id: int, challenge_date: date, title: str) -> Exercise:
    """Create one daily challenge with a predefined clue."""

    challenge = Exercise(
        topic_id=topic_id,
        exercise_number=None,
        title=title,
        description="Correct the faulty calculation.",
        expected_behaviour="The function should return the given value.",
        starter_code=(
            "def example(value):\n"
            "    return value + 1\n"
        ),
        test_code="assert example(2) == 2",
        difficulty="Medium",
        bug_type="Calculation/operator",
        learning_goal="Practise tracing an incorrect calculation.",
        common_misconception=(
            "The learner may overlook an unnecessary operation."
        ),
        bug_explanation=(
            "The function changed the value instead of returning it."
        ),
        exercise_type="challenge",
    )

    db.session.add(challenge)
    db.session.flush()

    metadata = DailyChallengeMetadata(
        exercise_id=challenge.id,
        owner_user_id=owner_user_id,
        challenge_date=challenge_date,
        generation_model="test-model",
    )

    clue = Hint(
        exercise_id=challenge.id,
        level=1,
        content="Trace where the value is changed.",
    )

    db.session.add_all([metadata, clue])
    db.session.flush()

    return challenge


def create_attempt(user_id: int, exercise_id: int, *, passed: bool) -> Attempt:
    """Create one assessed daily challenge attempt."""

    attempt = Attempt(
        user_id=user_id,
        exercise_id=exercise_id,
        submitted_code=(
            "def example(value):\n"
            "    return value\n"
        ),
        passed=passed,
        feedback=(
            "Challenge completed."
            if passed
            else "The challenge still fails."
        ),
        feedback_type="success" if passed else "warning",
        hints_used=0,
        run_code_uses=0,
    )

    db.session.add(attempt)
    db.session.flush()

    return attempt


def login(client, username: str):
    """Log in a test learner."""

    response = client.post(
        "/login",
        data={
            "username": username,
            "password": TEST_PASSWORD,
        },
        follow_redirects=False,
    )

    assert response.status_code == 302


def test_successful_challenge_submission_records_completion(client, app, monkeypatch):
    """
    Verify that a successful assessed submission creates a passed
    attempt and awards the first challenge badge.
    """
    learner, _, topic = create_users_and_topic()

    challenge = create_challenge(topic.id, learner.id, date.today(), "Successful Challenge")

    db.session.commit()
    login(client, learner.username)

    successful_result = SimpleNamespace(
        status="success",
        error_type=None,
        error_message=None,
    )

    monkeypatch.setattr(routes_module, "test_solution", lambda **kwargs: successful_result)

    response = client.post(
        f"/daily-challenge/{challenge.id}",
        data={
            "submitted_code": (
                "def example(value):\n"
                "    return value\n"
            ),
        },
        follow_redirects=False,
    )

    assert response.status_code == 302

    attempt = db.session.scalar(
        sa.select(Attempt)
        .where(
            Attempt.user_id == learner.id,
            Attempt.exercise_id == challenge.id,
        )
    )

    assert attempt is not None
    assert attempt.passed is True

    progress = build_daily_challenge_progress(learner.id)

    assert progress["completed"] == 1
    assert progress["badge"]["name"] == "Bronze"
    assert progress["next_badge"]["name"] == "Silver"
    assert progress["next_badge"]["remaining"] == 2


def test_progress_counts_distinct_owned_challenges(app):
    """
    Verify that completed challenges are counted only for their owner.
    """

    learner, other_learner, topic = create_users_and_topic()

    today = date.today()

    first_challenge = create_challenge(topic.id, learner.id, today - timedelta(days=2), "First Challenge")
    second_challenge = create_challenge(topic.id, learner.id, today - timedelta(days=1), "Second Challenge")
    third_challenge = create_challenge(topic.id, learner.id, today, "Third Challenge")
    other_challenge = create_challenge(topic.id, other_learner.id, today, "Other Learner Challenge")

    # complete each of the learner's three challenges
    create_attempt(learner.id, first_challenge.id, passed=True)
    create_attempt(learner.id, second_challenge.id, passed=True)
    create_attempt(learner.id, third_challenge.id, passed=True)

    # this must not affect the first learner's progress
    create_attempt(other_learner.id, other_challenge.id, passed=True)

    db.session.commit()

    learner_today = get_daily_challenge_for_date(learner.id, today)
    other_today = get_daily_challenge_for_date(other_learner.id, today)

    assert learner_today.id == third_challenge.id
    assert other_today.id == other_challenge.id

    progress = build_daily_challenge_progress(learner.id)

    assert progress["completed"] == 3
    assert progress["badge"]["name"] == "Silver"
    assert progress["next_badge"]["name"] == "Gold"
    assert progress["next_badge"]["remaining"] == 2


def test_clue_unlocks_after_two_failed_submissions(client, app):
    """
    Verify that the challenge clue remains locked after one failure,
    unlocks after two failures and is counted only once.
    """
    learner, _, topic = create_users_and_topic()

    challenge = create_challenge(topic.id, learner.id, date.today(), "Clue Unlocking Challenge")

    create_attempt(learner.id, challenge.id, passed=False)

    db.session.commit()
    login(client, learner.username)

    session_keys = get_exercise_session_keys(learner.id, challenge.id)

    clue_url = f"/daily-challenge/{challenge.id}/clue"

    # one failed submission is not enough to unlock the clue
    response = client.post(clue_url, follow_redirects=False)

    assert response.status_code == 400

    data = response.get_json()

    assert data["success"] is False
    assert data["error"] == (
        "The challenge clue unlocks after two failed submissions."
    )

    with client.session_transaction() as test_session:
        assert test_session.get(session_keys["displayed_hint"]) is None

        assert test_session.get(session_keys["hints_used"], 0) == 0

    create_attempt(learner.id, challenge.id, passed=False)
    db.session.commit()

    # the second failed submission unlocks the clue
    response = client.post(clue_url, follow_redirects=False)

    assert response.status_code == 200

    data = response.get_json()

    assert data["success"] is True
    assert data["clue"] == "Trace where the value is changed."

    with client.session_transaction() as test_session:
        assert test_session[session_keys["displayed_hint"]] == {
            "level": 1,
            "content": "Trace where the value is changed.",
            "source": "challenge",
        }

        assert test_session[session_keys["hints_used"]] == 1

    # requesting the already displayed clue again must not count it twice
    response = client.post(clue_url, follow_redirects=False)

    assert response.status_code == 200

    with client.session_transaction() as test_session:
        assert test_session[session_keys["hints_used"]] == 1

    # revealing the clue must not create another assessed attempt
    attempt_count = db.session.scalar(
        sa.select(sa.func.count(Attempt.id))
        .where(
            Attempt.user_id == learner.id,
            Attempt.exercise_id == challenge.id,
        )
    )

    assert attempt_count == 2


# Run with:
# python -m pytest tests/test_daily_challenge.py -v