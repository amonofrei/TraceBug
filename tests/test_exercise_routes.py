import pytest
import sqlalchemy as sa

from app import db
from app.models import Attempt, Exercise, Topic, User
from app.routes import get_exercise_session_keys, get_topic_progress
from app.services.code_execution import ExecutionResult

# import the routes module itself so run_code() can be
# replaced with a predictable result during route testing
import app.routes as routes_module


TEST_PASSWORD = "test-password"


@pytest.fixture()
def exercise_test_data(app):
    """
    Create the database records (a learner, one standard exercise and
    one completed attempt) required by the Run Code tests.

    An existing successful attempt is included so the test can verify
    that Run Code does not alter an already completed exercise or its
    topic-progress calculation.
    """
    user = User(username="route_test_learner", email="route-test@example.com")
    user.set_password(TEST_PASSWORD)

    topic = Topic(name="Test Functions", description="Exercises used for automated route testing.")

    db.session.add_all([user, topic])

    # flush() assigns database IDs without completing the transaction
    # allowing the IDs to be used by the related exercise below
    db.session.flush()

    exercise = Exercise(
        topic_id=topic.id,
        exercise_number=1,
        title="Add Two Numbers",
        description="Correct the function so that it returns the sum of two numbers.",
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
        common_misconception="The learner may confuse subtraction with addition.",
        bug_explanation="The function subtracted the values instead of adding them.",
        exercise_type="standard",
    )

    db.session.add(exercise)
    db.session.flush()

    # this attempt marks the exercise as completed before Run Code is used
    # Run Code must not remove or duplicate this completion information
    existing_attempt = Attempt(
        user_id=user.id,
        exercise_id=exercise.id,
        submitted_code=(
            "def add_numbers(first, second):\n"
            "    return first + second\n"
        ),
        passed=True,
        feedback="Correct! Well done! :)",
        feedback_type="success",
        hints_used=0,
        run_code_uses=0,
    )

    db.session.add(existing_attempt)
    db.session.commit()

    # return IDs instead of model objects because database sessions can
    # expire model instances after a commit or between test operations
    return {
        "user_id": user.id,
        "username": user.username,
        "password": TEST_PASSWORD,
        "topic_id": topic.id,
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

    # a successful login redirects the learner to another page
    assert response.status_code == 302


def count_user_attempts(user_id: int) -> int:
    """Return the learner's stored attempt count."""

    return db.session.scalar(
        sa.select(sa.func.count(Attempt.id))
        .where(Attempt.user_id == user_id)
    ) or 0


def exercise_is_completed(
        user_id: int,
        exercise_id: int,
) -> bool:
    """Return whether the learner has passed the exercise."""

    successful_attempt_id = db.session.scalar(
        sa.select(Attempt.id)
        .where(
            Attempt.user_id == user_id,
            Attempt.exercise_id == exercise_id,
            Attempt.passed.is_(True),
        )
        .limit(1)
    )

    return successful_attempt_id is not None


# helper
def get_latest_attempt(user_id: int, exercise_id: int) -> Attempt | None:
    """Return the learner's most recently stored attempt."""

    return db.session.scalar(
        sa.select(Attempt)
        .where(
            Attempt.user_id == user_id,
            Attempt.exercise_id == exercise_id,
        )
        .order_by(Attempt.id.desc())
        .limit(1)
    )

# helper
def submit_exercise_solution(client, exercise_id: int, submitted_code: str):
    """Submit code through the exercise Submit Solution route."""

    return client.post(
        f"/exercises/{exercise_id}",
        data={
            "submitted_code": submitted_code,
            "submit_solution": "Submit Solution",
        },
        follow_redirects=False,
    )


# the same route behaviour is checked against several execution outcomes
# Run Code should not affect attempts or learner progress regardless of
# whether execution succeeds, raises an error, times out or exceeds output
@pytest.mark.parametrize(
    "submitted_code, execution_result",
    [
        pytest.param(
            'print("Hello from TraceBug")',
            ExecutionResult(
                status="success",
                stdout="Hello from TraceBug\n",
            ),
            id="successful-run",
        ),
        pytest.param(
            "result = 10 / 0",
            ExecutionResult(
                status="learner_error",
                error_type="ZeroDivisionError",
                error_message="division by zero",
            ),
            id="learner-runtime-error",
        ),
        pytest.param(
            "while True:\n    pass",
            ExecutionResult(
                status="timeout",
                error_type="TimeoutError",
                error_message=(
                    "Execution exceeded the allowed time limit."
                ),
            ),
            id="timeout",
        ),
        pytest.param(
            'print("x" * 1_000_000)',
            ExecutionResult(
                status="output_limit",
                stdout="x" * 100,
                error_type="OutputLimitExceeded",
                error_message="The code produced too much output.",
            ),
            id="output-limit",
        ),
    ],
)
def test_run_code_does_not_change_attempts_or_progress(client, exercise_test_data, monkeypatch, submitted_code, execution_result):
    """
    Verify that Run Code executes code without changing stored progress.

    Run Code may increment its own usage counter, but it must not create
    an Attempt, unlock hints, change completion status or alter topic
    progress.
    """
    login(client, exercise_test_data)

    user_id = exercise_test_data["user_id"]
    topic_id = exercise_test_data["topic_id"]
    exercise_id = exercise_test_data["exercise_id"]

    # use the same user-specific and exercise-specific session keys
    # that the real route uses
    session_keys = get_exercise_session_keys(user_id, exercise_id)

    displayed_hint = {
        "level": 2,
        "content": "Check the arithmetic operator.",
        "source": "fallback",
    }

    # give the learner existing failed-attempt and hint state
    # these values should be unchanged after Run Code
    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 2
        test_session[session_keys["hints_used"]] = 1
        test_session[session_keys["displayed_hint"]] = displayed_hint
        test_session[session_keys["run_code_uses"]] = 3

    # capture all relevant values before sending the request
    attempts_before = count_user_attempts(user_id)

    completion_before = exercise_is_completed(user_id, exercise_id)

    progress_before = get_topic_progress(user_id)[topic_id].copy()

    # replace the real subprocess call with the supplied result
    # the subprocess behaviour is already tested separately in
    # test_code_execution.py; this test focuses on route side effects
    monkeypatch.setattr(routes_module, "run_code", lambda code: execution_result)

    response = client.post(
        f"/exercises/{exercise_id}/run",
        data={
            "submitted_code": submitted_code,
        },
        follow_redirects=False,
    )

    # read the same values again after the Run Code request
    attempts_after = count_user_attempts(user_id)

    completion_after = exercise_is_completed(user_id, exercise_id)

    progress_after = get_topic_progress(user_id)[topic_id].copy()

    with client.session_transaction() as test_session:
        failed_attempts_after = test_session.get(
            session_keys["failed_attempts"]
        )
        hints_used_after = test_session.get(
            session_keys["hints_used"]
        )
        displayed_hint_after = test_session.get(
            session_keys["displayed_hint"]
        )
        run_code_uses_after = test_session.get(
            session_keys["run_code_uses"]
        )

    # Run Code should return its result without reloading the exercise page
    assert response.status_code == 200

    data = response.get_json()

    assert data["success"] is True
    assert data["status"] == execution_result.status

    # run Code must never create an attempt
    assert attempts_after == attempts_before

    # Run Code must not affect failed attempts or hint progression
    assert failed_attempts_after == 2
    assert hints_used_after == 1
    assert displayed_hint_after == displayed_hint

    # a Run Code click should still be counted for the next submission
    assert run_code_uses_after == 4

    # existing completion and topic progress must remain unchanged
    assert completion_after == completion_before
    assert progress_after == progress_before


def test_incorrect_submission_creates_one_failed_attempt(client, exercise_test_data, monkeypatch):
    """
    Verify that an incorrect submission creates exactly one failed attempt.

    The attempt should store the submitted code and the hint and Run Code
    usage accumulated before submission.
    """
    login(client, exercise_test_data)

    user_id = exercise_test_data["user_id"]
    exercise_id = exercise_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    submitted_code = (
        "def add_numbers(first, second):\n"
        "    return first - second\n"
    )

    # set usage values that should be transferred to the new Attempt
    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 0
        test_session[session_keys["hints_used"]] = 1
        test_session[session_keys["run_code_uses"]] = 2

    incorrect_result = ExecutionResult(
        status="incorrect_solution",
        error_type="AssertionError",
        error_message=(
            "One or more assertion-based tests failed."
        ),
    )

    # this route test checks database and session effects rather than
    # repeating the real subprocess tests
    monkeypatch.setattr(
        routes_module,
        "test_solution",
        lambda **kwargs: incorrect_result,
    )

    attempts_before = count_user_attempts(user_id)

    response = submit_exercise_solution(client, exercise_id, submitted_code)

    attempts_after = count_user_attempts(user_id)

    latest_attempt = get_latest_attempt(user_id, exercise_id)

    assert response.status_code == 302
    assert attempts_after == attempts_before + 1

    assert latest_attempt is not None

    assert f"attempt_id={latest_attempt.id}" in response.headers["Location"]

    assert latest_attempt.passed is False
    assert latest_attempt.submitted_code == submitted_code
    assert latest_attempt.hints_used == 1
    assert latest_attempt.run_code_uses == 2

    with client.session_transaction() as test_session:
        # a genuine incorrect submission should increase the failure count
        assert test_session.get(session_keys["failed_attempts"]) == 1

        # usage values were stored with the attempt and should now reset
        assert test_session.get(session_keys["hints_used"], 0) == 0

        assert test_session.get(session_keys["run_code_uses"], 0) == 0


def test_correct_submission_creates_passing_attempt_and_resets_state(client, exercise_test_data, monkeypatch):
    """
    Verify that a correct submission creates one passing attempt and
    clears the exercise-specific failure and hint state.
    """
    login(client, exercise_test_data)

    user_id = exercise_test_data["user_id"]
    exercise_id = exercise_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    submitted_code = (
        "def add_numbers(first, second):\n"
        "    return first + second\n"
    )

    displayed_hint = {
        "level": 2,
        "content": "Check the arithmetic operator.",
        "source": "fallback",
    }

    # simulate state accumulated before the correct submission
    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 2
        test_session[session_keys["hints_used"]] = 1
        test_session[session_keys["displayed_hint"]] = displayed_hint
        test_session[session_keys["run_code_uses"]] = 3

    success_result = ExecutionResult(
        status="success",
    )

    monkeypatch.setattr(
        routes_module,
        "test_solution",
        lambda **kwargs: success_result,
    )

    attempts_before = count_user_attempts(user_id)

    response = submit_exercise_solution(client, exercise_id, submitted_code)

    attempts_after = count_user_attempts(user_id)

    latest_attempt = get_latest_attempt(user_id, exercise_id)

    assert response.status_code == 302
    assert attempts_after == attempts_before + 1

    assert latest_attempt is not None

    assert f"attempt_id={latest_attempt.id}" in response.headers["Location"]

    assert latest_attempt.passed is True
    assert latest_attempt.submitted_code == submitted_code
    assert latest_attempt.hints_used == 1
    assert latest_attempt.run_code_uses == 3

    display_response = client.get(
        response.headers["Location"]
    )

    assert display_response.status_code == 200

    assert b"You did it! Congratulations! :)" in display_response.data

    assert b"You are too good! No hints needed :)" not in display_response.data

    with client.session_transaction() as test_session:
        # a successful solution should clear the previous exercise state
        assert test_session.get(session_keys["failed_attempts"], 0) == 0

        assert test_session.get(session_keys["hints_used"], 0) == 0

        assert test_session.get(session_keys["displayed_hint"]) is None

        assert test_session.get(session_keys["run_code_uses"], 0) == 0


@pytest.mark.parametrize(
    "execution_result",
    [
        pytest.param(
            ExecutionResult(
                status="test_error",
                error_type="RuntimeError",
                error_message=(
                    "The stored tests could not be completed."
                ),
            ),
            id="test-error",
        ),
        pytest.param(
            ExecutionResult(
                status="internal_error",
                error_type="ExecutionServiceError",
                error_message="The execution worker failed.",
            ),
            id="internal-error",
        ),
    ],
)
def test_system_failure_does_not_create_attempt_or_change_hint_state(client, exercise_test_data, monkeypatch, execution_result):
    """
    Verify that a technical execution failure is not recorded as a
    learner mistake and does not change hint progression.
    """
    login(client, exercise_test_data)

    user_id = exercise_test_data["user_id"]
    exercise_id = exercise_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    displayed_hint = {
        "level": 1,
        "content": "Check the returned value.",
        "source": "fallback",
    }

    # these existing values must remain unchanged because the execution
    # failure is not a genuine incorrect learner submission
    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 1
        test_session[session_keys["hints_used"]] = 1
        test_session[session_keys["displayed_hint"]] = displayed_hint
        test_session[session_keys["run_code_uses"]] = 2

    monkeypatch.setattr(routes_module, "test_solution", lambda **kwargs: execution_result)

    attempts_before = count_user_attempts(user_id)

    response = submit_exercise_solution(
        client,
        exercise_id,
        (
            "def add_numbers(first, second):\n"
            "    return first + second\n"
        ),
    )

    attempts_after = count_user_attempts(user_id)

    assert response.status_code == 200

    # technical failures must not be stored as failed learner attempts
    assert attempts_after == attempts_before

    with client.session_transaction() as test_session:
        # technical failures must not unlock another hint or reset
        # usage that still belongs to the learner's next submission
        assert test_session.get(session_keys["failed_attempts"]) == 1

        assert test_session.get(session_keys["hints_used"]) == 1

        assert test_session.get(session_keys["displayed_hint"]) == displayed_hint

        assert test_session.get(session_keys["run_code_uses"]) == 2


@pytest.mark.parametrize(
    "execution_result",
    [
        pytest.param(
            ExecutionResult(
                status="timeout",
                error_type="TimeoutError",
                error_message=(
                    "Execution exceeded the time limit."
                ),
            ),
            id="timeout",
        ),
        pytest.param(
            ExecutionResult(
                status="output_limit",
                error_type="OutputLimitExceeded",
                error_message=(
                    "The code produced too much output."
                ),
            ),
            id="output-limit",
        ),
    ],
)
def test_execution_limit_creates_failed_attempt(client, exercise_test_data, monkeypatch, execution_result):
    """
    Verify that a timeout or output limit is stored as an unsuccessful
    learner attempt and contributes to hint progression.
    """
    login(client, exercise_test_data)

    user_id = exercise_test_data["user_id"]
    exercise_id = exercise_test_data["exercise_id"]

    session_keys = get_exercise_session_keys(user_id, exercise_id)

    displayed_hint = {
        "level": 1,
        "content": "Check the returned value.",
        "source": "fallback",
    }

    # these values should be stored with the submitted attempt
    with client.session_transaction() as test_session:
        test_session[session_keys["failed_attempts"]] = 1
        test_session[session_keys["hints_used"]] = 1
        test_session[session_keys["displayed_hint"]] = displayed_hint
        test_session[session_keys["run_code_uses"]] = 2

    monkeypatch.setattr(routes_module, "test_solution", lambda **kwargs: execution_result)

    attempts_before = count_user_attempts(user_id)

    response = submit_exercise_solution(
        client,
        exercise_id,
        (
            "def add_numbers(first, second):\n"
            "    return first + second\n"
        ),
    )

    attempts_after = count_user_attempts(user_id)

    latest_attempt = get_latest_attempt(user_id, exercise_id)

    assert response.status_code == 302

    # the learner submitted code that exceeded an execution limit,
    # so one unsuccessful attempt should be stored.
    assert attempts_after == attempts_before + 1

    assert latest_attempt is not None
    assert f"attempt_id={latest_attempt.id}" in response.headers["Location"]
    assert latest_attempt.passed is False
    assert latest_attempt.feedback_type == "error"
    assert latest_attempt.hints_used == 1
    assert latest_attempt.run_code_uses == 2

    with client.session_transaction() as test_session:
        # the unsuccessful submission contributes to hint progression
        assert test_session.get(session_keys["failed_attempts"]) == 2

        # usage values were stored and should reset for the next attempt
        assert test_session.get(session_keys["hints_used"], 0) == 0

        assert test_session.get(session_keys["run_code_uses"], 0) == 0

        assert test_session.get(session_keys["displayed_hint"]) is None

# run with: python -m pytest tests/test_exercise_routes.py -v