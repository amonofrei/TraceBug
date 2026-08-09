import pytest

from app import db
from app.models import Exercise, Hint, Topic, User
from app.routes import get_exercise_session_keys

# import the routes module so generate_ai_hint() can be
# replaced with predictable behaviour during testing
import app.routes as routes_module


TEST_PASSWORD = "test-password"


@pytest.fixture()
def hint_test_data(app):
    """
    Create one learner, one standard exercise and one predefined hint
    for testing the graduated hint workflow.
    """
    user = User(
        username="hint_test_learner",
        email="hint-test@example.com",
    )
    user.set_password(TEST_PASSWORD)

    topic = Topic(
        name="Test Functions",
        description="Exercises used for automated hint testing.",
    )

    db.session.add_all([user, topic])
    db.session.flush()

    exercise = Exercise(
        topic_id=topic.id,
        exercise_number=1,
        title="Add Two Numbers",
        description=(
            "Correct the function so that it returns the sum "
            "of two numbers."
        ),
        expected_behaviour="The function should return the sum of the two values.",
        starter_code=(
            "def add_numbers(first, second):\n"
            "    return first - second\n"
        ),
        test_code=(
            "assert add_numbers(2, 3) == 5\n"
            "assert add_numbers(-1, 1) == 0\n"
        ),
        difficulty="Easy",
        bug_type="Calculation/operator",
        learning_goal="Recognise when the wrong arithmetic operator is used.",
        bug_explanation="The function subtracted the values instead of adding them.",
        common_misconception="The learner may confuse subtraction with addition.",
        exercise_type="standard",
    )

    db.session.add(exercise)
    db.session.flush()

    # this predefined level-two hint is used to verify the fallback
    # behaviour when AI hint generation is unavailable
    fallback_hint = Hint(
        exercise_id=exercise.id,
        level=2,
        content="Check which arithmetic operator the function uses.",
    )

    db.session.add(fallback_hint)
    db.session.commit()

    return {
        "user_id": user.id,
        "username": user.username,
        "password": TEST_PASSWORD,
        "exercise_id": exercise.id,
    }


def login(client, test_data):
    """Log in the test learner."""

    response = client.post(
        "/login",
        data={
            "username": test_data["username"],
            "password": test_data["password"],
        },
        follow_redirects=False,
    )

    assert response.status_code == 302


def request_hint(client, exercise_id: int):
    """Send a request to the AI hint route."""

    return client.post(f"/exercises/{exercise_id}/ai-hint", follow_redirects=False)


def test_hint_remains_locked_before_failed_submission(client, hint_test_data, monkeypatch):
    """
    Verify that no hint is provided before the learner has made an
    unsuccessful assessed submission.
    """
    login(client, hint_test_data)

    user_id = hint_test_data["user_id"]
    exercise_id = hint_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    ai_calls = []

    # record any unexpected AI call. The route should return before
    # attempting to generate a hint
    def fake_generate_ai_hint(**kwargs):
        ai_calls.append(kwargs)
        return "This hint should not be generated."

    monkeypatch.setattr(routes_module, "generate_ai_hint", fake_generate_ai_hint)

    response = request_hint(client, exercise_id)

    assert response.status_code == 400

    data = response.get_json()

    assert data["success"] is False
    assert data["error"] == "Submit an answer to unlock hints."

    assert ai_calls == []

    with client.session_transaction() as test_session:
        assert test_session.get(session_keys["failed_attempts"], 0) == 0

        # requesting a successfully generated hint counts as one use
        assert test_session.get(session_keys["displayed_hint"]) is None

        # requesting the hint must not alter the failure count
        assert test_session.get(session_keys["hints_used"], 0) == 0


@pytest.mark.parametrize(
    "failed_attempts, expected_level",
    [
        pytest.param(1, 1, id="level-one"),
        pytest.param(2, 2, id="level-two"),
        pytest.param(3, 3, id="level-three"),
        pytest.param(5, 3, id="level-capped-at-three"),
    ],
)
def test_hint_level_matches_failed_attempt_count(client, hint_test_data, monkeypatch, failed_attempts, expected_level):
    """
    Verify that hint levels increase with failed submissions and remain
    capped at level three.
    """
    login(client, hint_test_data)

    user_id = hint_test_data["user_id"]
    exercise_id = hint_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = failed_attempts

    generated_hint = f"AI-generated hint for level {expected_level}."

    received_level = {}

    # capture the hint level passed by the route while avoiding a real
    # OpenAI API request
    # the fake accepts the same arguments as the real AI function,
    # but this test only needs to inspect the selected hint level
    def fake_generate_ai_hint(exercise, latest_attempt, hint_level):
        received_level["value"] = hint_level
        return generated_hint

    monkeypatch.setattr(routes_module, "generate_ai_hint", fake_generate_ai_hint)

    response = request_hint(client, exercise_id)

    assert response.status_code == 200

    data = response.get_json()

    assert data["success"] is True

    assert data["hint"] == {
        "level": expected_level,
        "content": generated_hint,
        "source": "ai",
    }

    assert received_level["value"] == expected_level

    with client.session_transaction() as test_session:
        displayed_hint = test_session.get(session_keys["displayed_hint"])

        assert displayed_hint == {
            "level": expected_level,
            "content": generated_hint,
            "source": "ai",
        }

        # requesting a successfully generated hint counts as one use
        assert test_session.get(session_keys["hints_used"]) == 1

        # requesting the hint must not alter the failure count
        assert test_session.get(session_keys["failed_attempts"]) == failed_attempts


def test_predefined_hint_is_used_when_ai_generation_fails(client, hint_test_data, monkeypatch):
    """
    Verify that a predefined exercise hint is displayed and counted
    when the AI hint service is unavailable.
    """
    login(client, hint_test_data)

    user_id = hint_test_data["user_id"]
    exercise_id = hint_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 2

    # simulate an unavailable AI service without making a real API call
    def unavailable_ai_hint(*args, **kwargs):
        raise RuntimeError("AI hint service unavailable")

    monkeypatch.setattr(routes_module, "generate_ai_hint", unavailable_ai_hint)

    response = request_hint(client, exercise_id)

    assert response.status_code == 200

    data = response.get_json()

    assert data["success"] is True

    assert data["hint"] == {
        "level": 2,
        "content": "Check which arithmetic operator the function uses.",
        "source": "fallback",
    }

    with client.session_transaction() as test_session:
        displayed_hint = test_session.get(session_keys["displayed_hint"])

        assert displayed_hint == {
            "level": 2,
            "content": (
                "Check which arithmetic operator the function uses."
            ),
            "source": "fallback",
        }

        # a fallback hint still counts because the learner received help
        assert test_session.get(session_keys["hints_used"]) == 1

        assert test_session.get(session_keys["failed_attempts"]) == 2


# run with:
# python -m pytest tests/test_hint_unlocking.py -v