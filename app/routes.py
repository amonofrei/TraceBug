from urllib.parse import urlsplit

import sqlalchemy as sa

from flask import current_app, render_template, redirect, url_for, flash, request, session, abort
from flask_login import login_user, current_user, login_required, logout_user

from app import app, db
from app.models import User, Topic, Exercise, Hint, Attempt, TransferExerciseMetadata
from app.forms import LoginForm, RegistrationForm, GenerateProfileSummaryForm, GenerateJourneyReplayForm, ExerciseCodeForm, GenerateTransferExerciseForm

from app.services.ai_hints import generate_ai_hint

from app.services.ai_profile_summary import generate_ai_profile_summary
from app.services.mcp_client import get_debugging_profile_via_mcp

from app.services.ai_journey_replay import generate_debugging_journey_replay
from app.services.mcp_client import get_debugging_journey_via_mcp

from collections import defaultdict

from app.services.debugging_profile import build_debugging_profile
from app.services.debugging_journey import build_debugging_journey, build_code_diff
from app.services.code_execution import run_code, test_solution
from app.services.ai_transfer_exercise import generate_transfer_exercise
from app.services.mcp_client import get_transfer_exercise_context_via_mcp

from app.services.transfer_exercise_validation import validate_transfer_exercise
from app.services.transfer_exercise_creation import create_transfer_exercise


OUTPUT_PREVIEW_CHARS = 1_000


# helper function to get topic progress
def get_topic_progress(user_id):
    topics = db.session.scalars(
        sa.select(Topic).order_by(Topic.name)
    ).all()

    progress = {}

    for topic in topics:
        total_exercises = db.session.scalar(
            sa.select(sa.func.count(Exercise.id))
            .where(Exercise.topic_id == topic.id,
                   Exercise.exercise_type == "standard"
                   )
        ) or 0 # counts only the standard exercises (to be differentiated from transfer exercises)

        completed = db.session.scalar(
            sa.select(sa.func.count(sa.distinct(Attempt.exercise_id)))
            .join(Exercise, Exercise.id == Attempt.exercise_id)
            .where(
                Attempt.user_id == user_id,
                Attempt.passed.is_(True),
                Exercise.topic_id == topic.id,
                Exercise.exercise_type == "standard"
            )
        ) or 0 # counts only the standard exercises (to be differentiated from transfer exercises)

        percent = int((completed / total_exercises) * 100) if total_exercises > 0 else 0

        progress[topic.id] = {
            "completed": completed,
            "total": total_exercises,
            "percent": percent
        }

    return progress


# helper function - loads an exercise and checks whether the current learner is allowed to access it
# because transfer exercises belong to one learner but core exercises remain available to all authenticated learners
# challenge exercises are available only 1 a day to each user
def get_accessible_exercise_or_404(exercise_id: int) -> Exercise:
    exercise = db.get_or_404(Exercise, exercise_id)

    if exercise.is_transfer:
        metadata = exercise.transfer_metadata

        if metadata is None or metadata.owner_user_id != current_user.id:
            abort(404)

    if exercise.is_challenge:
        metadata = exercise.daily_challenge_metadata

        if metadata is None or metadata.owner_use_id != current_user.id:
            abort(404)

    return exercise


# helper function
def get_exercise_session_keys(
        user_id: int,
        exercise_id: int
) -> dict[str, str]:
    prefix = f"user_{user_id}_exercise_{exercise_id}"

    return {
        "failed_attempts": f"failed_attempts_{prefix}",
        "displayed_hint": f"displayed_hint_{prefix}",
        "hints_used": f"hints_used_{prefix}",
        "run_code_uses": f"run_code_uses_{prefix}"
    }


# helper function
def get_generated_exercises_for_source(
        user_id: int,
        source_exercise_id: int
) -> list[Exercise]:
    return db.session.scalars(
        sa.select(Exercise)
        .join(
            TransferExerciseMetadata,
            TransferExerciseMetadata.exercise_id
            == Exercise.id
        )
        .where(
            TransferExerciseMetadata.owner_user_id
            == user_id,
            TransferExerciseMetadata.source_exercise_id
            == source_exercise_id
        )
        .order_by(
            TransferExerciseMetadata.generated_at.desc()
        )
    ).all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/topics')
@login_required
def topics():
    topics = db.session.scalars(sa.select(Topic).order_by(Topic.name)).all()

    topic_progress_by_id = get_topic_progress(current_user.id)

    return render_template(
        'topics.html',
        topics=topics,
        topic_progress_by_id=topic_progress_by_id,
        header_title='Choose a topic',
        header_subtitle="",
        title="Topics"
    )


@app.route('/topics/<int:topic_id>/exercises')
@login_required
def topic_exercises(topic_id):
    topic = db.get_or_404(Topic, topic_id)

    exercises = db.session.scalars(sa.select(Exercise).where(Exercise.topic_id == topic_id, Exercise.exercise_type == "standard").order_by(Exercise.exercise_number)).all()

    exercise_ids = [exercise.id for exercise in exercises]

    user_attempts = db.session.scalars(
        sa.select(Attempt)
        .where(
            Attempt.user_id == current_user.id,
            Attempt.exercise_id.in_(exercise_ids)
        )
    ).all()

    exercise_status = {}

    for attempt in user_attempts:
        if attempt.exercise_id not in exercise_status:
            exercise_status[attempt.exercise_id] = 'failed'

        if attempt.passed:
            exercise_status[attempt.exercise_id] = "passed"

    topic_progress = get_topic_progress(current_user.id)[topic.id]

    return render_template(
        'topic_exercises.html',
        topic=topic,
        exercises=exercises,
        header_title=topic.name.rsplit(' ', 1)[0],
        header_subtitle="",
        exercise_status=exercise_status,
        topic_progress=topic_progress,
        title=topic.name.rsplit(' ', 1)[0]
    )


@app.route('/exercises/<int:exercise_id>', methods=['GET', 'POST'])
@login_required
def exercise(exercise_id):
    exercise = get_accessible_exercise_or_404(exercise_id)

    generated_exercises = []

    if exercise.is_standard:
        generated_exercises = (
            get_generated_exercises_for_source(
                user_id=current_user.id,
                source_exercise_id=exercise.id
            )
        )

    form = ExerciseCodeForm()
    transfer_form = GenerateTransferExerciseForm()

    feedback = None
    feedback_type = None
    submitted_code = exercise.starter_code
    hints_used_this_attempt = 0
    hints_used_for_solution = 0

    keys = get_exercise_session_keys(
        current_user.id,
        exercise.id
    )

    failed_attempts_key = keys["failed_attempts"]
    displayed_hint_key = keys["displayed_hint"]
    hint_usage_key = keys["hints_used"]
    run_code_usage_key = keys["run_code_uses"]

    if failed_attempts_key not in session:
        session[failed_attempts_key] = 0

    # load the starter code when the page is first opened
    if request.method == 'GET':
        form.submitted_code.data = exercise.starter_code

        hints_used_this_attempt = session.get(hint_usage_key, 0)

    # on POST, this contains the code submitted through the form
    submitted_code = form.submitted_code.data or ''

    if form.validate_on_submit():
        submitted_code = form.submitted_code.data

        hints_used_this_attempt = session.get(hint_usage_key, 0)

        run_code_uses_this_attempt = session.get(run_code_usage_key, 0)

        # KEY IMPROVEMENT: calls test_solution() instead of running exec() directly inside Flask
        result = test_solution(
            code=submitted_code,
            test_code=exercise.test_code
        )

        passed = False
        record_attempt = True

        if result.status == 'success':

            # finds the learner's previous successful attempt for this exercise
            previous_success_id = db.session.scalar(
                sa.select(Attempt.id)
                .where(
                    Attempt.user_id == current_user.id,
                    Attempt.exercise_id == exercise.id,
                    Attempt.passed.is_(True)
                )
                .order_by(Attempt.id.desc())
                .limit(1)
            )

            journey_conditions = [
                Attempt.user_id == current_user.id,
                Attempt.exercise_id == exercise.id
            ]

            # only counts attempts made since the previous solution
            if previous_success_id is not None:
                journey_conditions.append(
                    Attempt.id > previous_success_id
                )

            previous_hints_used = db.session.scalar(
                sa.select(
                    sa.func.coalesce(
                        sa.func.sum(Attempt.hints_used),
                        0
                    )
                )
                .where(*journey_conditions)
            ) or 0

            hints_used_for_solution = (previous_hints_used + hints_used_this_attempt)

            feedback = "Correct! Well done! :)"
            feedback_type = 'success'
            passed = True

            session[failed_attempts_key] = 0 ### reset failed attempts after a correct answer

        elif result.status == 'incorrect_solution':
            feedback = "Your code runs but the logic is wrong :(. Try again!"
            feedback_type = 'warning'
            session[failed_attempts_key] = session.get(failed_attempts_key, 0) + 1

        elif result.status == 'learner_error':
            error_type = result.error_type or 'Error'
            error_message = (
                result.error_message
                or 'The code could not be executed.'
            )
            feedback = (
                f'Your code produced an error: '
                f'{error_type}: {error_message}. Try again!'
            )
            feedback_type = 'error'

            session[failed_attempts_key] = session.get(failed_attempts_key, 0) + 1

        elif result.status =='input_not_supported':
            feedback = (
                'Interactive input is not supported. '
                'Replace input() temporarily with a test value.'
            )
            feedback_type = 'error'

            session[failed_attempts_key] = session.get(failed_attempts_key, 0) + 1

        elif result.status == "timeout":
            feedback = (
                'Execution stopped because the code exceeded the '
                'time limit. Check for an infinite loop or code '
                'that does not finish.'
            )
            feedback_type = 'error'

            session[failed_attempts_key] = session.get(failed_attempts_key, 0) + 1

        elif result.status == 'output_limit':
            feedback = (
                'Execution stopped because the code produced too '
                'much console output. Check for a loop that '
                'repeatedly prints output.'
            )
            feedback_type = 'error'

            session[failed_attempts_key] = session.get(failed_attempts_key, 0) + 1

        elif result.status == 'test_error':
            feedback = (
                'CodeGuide could not complete the exercise tests. '
                'Please try again.'
            )
            feedback_type = 'error'

            # an exercise test problem should not count against the learner
            record_attempt = False

        elif result.status == 'internal_error':
            feedback = (
                'CodeGuide could not complete the code check. '
                'Please try again.'
            )
            feedback_type = 'error'

            # an execution service problem should not count as an attempt
            record_attempt = False

        else:
            feedback = (
                'CodeGuide received an unexpected execution result. '
                'Please try again or report the issue.'
            )
            feedback_type = 'error'
            record_attempt = False

        if record_attempt:
            # clears the hint displayed before this submission
            session.pop(displayed_hint_key, None)

            attempt = Attempt(
                user_id=current_user.id,
                exercise_id=exercise.id,
                submitted_code=submitted_code,
                passed=passed,
                feedback=feedback,
                feedback_type=feedback_type,
                hints_used=hints_used_this_attempt,
                run_code_uses=run_code_uses_this_attempt
            )

            db.session.add(attempt)
            db.session.commit()

            ### begin counting again for the next submission
            session.pop(hint_usage_key, None)
            session.pop(run_code_usage_key, None)

    failed_attempts = session.get(failed_attempts_key, 0)

    next_hint_level = min(failed_attempts, 3) if failed_attempts >= 1 else None

    displayed_hint = session.get(displayed_hint_key)

    attempt_results = db.session.scalars(
        sa.select(Attempt.passed)
        .where(
            Attempt.user_id == current_user.id,
            Attempt.exercise_id == exercise.id
        )
    ).all()

    if any(attempt_results):
        exercise_status = "passed"
    elif attempt_results:
        exercise_status = "failed"
    else:
        exercise_status = None

    return render_template(
        'exercise.html',
        form=form,
        transfer_form=transfer_form,
        exercise=exercise,
        generated_exercises=generated_exercises,
        exercise_status=exercise_status,
        submitted_code=submitted_code,
        feedback=feedback,
        feedback_type=feedback_type,
        failed_attempts=failed_attempts,
        next_hint_level=next_hint_level,
        displayed_hint=displayed_hint,
        hints_used_this_attempt=hints_used_this_attempt,
        hints_used_for_solution=hints_used_for_solution,
        execution_result=None,
        execution_output='',
        output_was_shortened=False,
        header_title=exercise.topic.name.rsplit(' ', 1)[0],
        header_subtitle=""
    )


@app.route('/exercises/<int:exercise_id>/run', methods=['POST'])
@login_required
def run_exercise_code(exercise_id):
    exercise = get_accessible_exercise_or_404(exercise_id)

    generated_exercises = []

    if exercise.is_standard:
        generated_exercises = (
            get_generated_exercises_for_source(
                user_id=current_user.id,
                source_exercise_id=exercise.id
            )
        )

    keys = get_exercise_session_keys(
        current_user.id,
        exercise.id
    )

    failed_attempts_key = keys["failed_attempts"]
    displayed_hint_key = keys["displayed_hint"]
    hint_usage_key = keys["hints_used"]
    run_code_usage_key = keys["run_code_uses"]

    failed_attempts = session.get(failed_attempts_key, 0)

    form = ExerciseCodeForm()
    transfer_form = GenerateTransferExerciseForm()

    if not form.validate_on_submit():
        flash('The code could not be submitted. Please try again.', 'error')

        return redirect(url_for('exercise', exercise_id=exercise.id))

    submitted_code = form.submitted_code.data

    # run_code_usage counted before execution, so every click is recorded, regardless of the outcome
    session[run_code_usage_key] = session.get(run_code_usage_key, 0) + 1

    # executes only the code currently visible in the editor, calls run_code()
    execution_result = run_code(submitted_code)

    execution_output = execution_result.stdout
    output_was_shortened = False

    if execution_result.status == 'output_limit':
        output_was_shortened = (
            len(execution_output) > OUTPUT_PREVIEW_CHARS
        )

        execution_output = execution_output[
            :OUTPUT_PREVIEW_CHARS
        ]

    next_hint_level = (
        min(failed_attempts, 3)
        if failed_attempts >= 1
        else None
    )

    attempt_results = db.session.scalars(
        sa.select(Attempt.passed)
        .where(
            Attempt.user_id == current_user.id,
            Attempt.exercise_id == exercise.id
        )
    ).all()

    if any(attempt_results):
        exercise_status = "passed"
    elif attempt_results:
        exercise_status = "failed"
    else:
        exercise_status = None

    displayed_hint = session.get(displayed_hint_key)

    return render_template(
        'exercise.html',
        form=form,
        transfer_form=transfer_form,
        exercise=exercise,
        generated_exercises=generated_exercises,
        exercise_status=exercise_status,
        submitted_code=submitted_code,
        feedback=None,
        feedback_type=None,
        failed_attempts=failed_attempts,
        next_hint_level=next_hint_level,
        displayed_hint=displayed_hint,
        hints_used_this_attempt=session.get(
            hint_usage_key,
            0
        ),
        hints_used_for_solution=0,
        execution_result=execution_result,
        execution_output=execution_output,
        output_was_shortened=output_was_shortened,
        header_title=exercise.topic.name.rsplit(' ', 1)[0],
        header_subtitle=''
    )


@app.route('/attempts')
@login_required
def attempts():
    all_attempts = db.session.scalars(
        sa.select(Attempt)
        .where(Attempt.user_id == current_user.id)
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc()
        )
    ).all()

    attempt_counts = defaultdict(int)

    for attempt in all_attempts:
        attempt_counts[attempt.exercise_id] += 1
        attempt.attempt_number = attempt_counts[attempt.exercise_id]

    ### reverse to newest first and display only the latest 10
    latest_attempts = list(reversed(all_attempts))[:10]

    return render_template(
        'attempts.html',
        header_title='Your Attempt History',
        attempts=latest_attempts,
        header_subtitle=""
    )


@app.route('/attempts/<int:attempt_id>')
@login_required
def attempt_details(attempt_id):
    attempt = db.first_or_404(
        sa.select(Attempt)
        .where(
            Attempt.id == attempt_id,
            Attempt.user_id == current_user.id
        )
    )

    # retrieve this exercise's attempts chronologically so the selected
    #attempts can be compared with the submission immediately before it
    exercise_attempts = db.session.scalars(
        sa.select(Attempt)
        .where(
            Attempt.user_id == current_user.id,
            Attempt.exercise_id == attempt.exercise_id
        )
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc()
        )
    ).all()

    for attempt_number, exercise_attempt in enumerate(
        exercise_attempts,
        start=1
    ):
        if exercise_attempt.id != attempt.id:
            continue

        attempt.attempt_number = attempt_number

        if attempt_number == 1:
            attempt.previous_attempt_number = None
            attempt.code_diff = []
        else:
            previous_attempt = exercise_attempts[
                attempt_number - 2
            ]

            attempt.previous_attempt_number = attempt_number - 1

            attempt.code_diff = build_code_diff(
                previous_code=previous_attempt.submitted_code,
                current_code=attempt.submitted_code
            )

        break

    return render_template(
        'attempt_details.html',
        attempt=attempt,
        header_title=f'Details for Attempt {attempt.attempt_number}',
        header_subtitle=""
    )


@app.route("/exercises/<int:exercise_id>/attempts", methods=["GET", "POST"])
@login_required
def exercise_attempts(exercise_id: int):
    exercise = get_accessible_exercise_or_404(exercise_id)
    journey_form = GenerateJourneyReplayForm()

    attempts = db.session.scalars(
        sa.select(Attempt)
        .where(
            Attempt.user_id == current_user.id,
            Attempt.exercise_id == exercise_id,
        )
        .order_by(
            Attempt.timestamp.asc(),
            Attempt.id.asc(),
        )
    ).all()

    previous_attempt = None

    # number attempts chronologically and compare each one with the submission immediately before it
    for attempt_number, attempt in enumerate(attempts, start=1):
        attempt.attempt_number = attempt_number

        if previous_attempt is None:
            attempt.previous_attempt_number = None
            attempt.code_diff = []
        else:
            attempt.previous_attempt_number = (
                previous_attempt.attempt_number
            )

            attempt.code_diff = build_code_diff(
                previous_code=previous_attempt.submitted_code,
                current_code=attempt.submitted_code
            )

        previous_attempt = attempt

    # build the factual journey summary without calling AI
    journey = build_debugging_journey(
        user_id=current_user.id,
        exercise_id=exercise_id
    )

    latest_attempt_passed = (
        attempts[-1].passed
        if attempts
        else None
    )

    replay = None

    if journey_form.validate_on_submit():
        try:
            # retrieve the journey through MCP for AI analysis
            mcp_journey = get_debugging_journey_via_mcp(
                user_id=current_user.id,
                exercise_id=exercise_id
            )

            replay = generate_debugging_journey_replay(mcp_journey)

        except Exception:
            current_app.logger.exception("Could not generate the AI debugging journey replay.")

            flash("The AI debugging journey is currently unavailable."
                  "Please try again.",
                  "info"
                  )

    # display the newest attempt first
    attempts.reverse()

    return render_template(
        "exercise_attempts.html",
        exercise=exercise,
        attempts=attempts,
        journey=journey,
        latest_attempt_passed=latest_attempt_passed,
        replay=replay,
        journey_form=journey_form,
        header_title="Exercise Journey and Attempts",
        header_subtitle=""
    )


@app.route("/exercises/<int:exercise_id>/ai-hint", methods=["POST"])
@login_required
def ai_hint(exercise_id):
    exercise = get_accessible_exercise_or_404(exercise_id)

    keys = get_exercise_session_keys(
        current_user.id,
        exercise.id
    )

    failed_attempts_key = keys["failed_attempts"]
    displayed_hint_key = keys["displayed_hint"]
    hint_usage_key = keys["hints_used"]

    failed_attempts = session.get(failed_attempts_key, 0)

    if failed_attempts <1:
        flash("Submit an answer to unlock hints.", "info")
        return redirect(url_for("exercise", exercise_id=exercise.id))

    hint_level = min(failed_attempts, 3)

    latest_attempt = (
        Attempt.query
        .filter_by(user_id=current_user.id, exercise_id=exercise.id)
        .order_by(Attempt.timestamp.desc())
        .first()
    )

    hint_provided = False

    try:
        ai_hint_text = generate_ai_hint(
            exercise=exercise,
            latest_attempt=latest_attempt,
            hint_level=hint_level
        )

        if not ai_hint_text:
            raise ValueError("Empty AI hint returned")

        session[displayed_hint_key] = {
            "level": hint_level,
            "content": ai_hint_text,
            "source": "ai"
        }

        hint_provided = True

    except Exception as error:
        current_app.logger.exception(
            "AI hint generation failed for exercise %s.",
            exercise.id
        )

        fallback_hint = db.session.scalar(
            sa.select(Hint)
            .where(Hint.exercise_id == exercise.id)
            .where(Hint.level == hint_level)
        )

        if fallback_hint:
            session[displayed_hint_key] = {
                "level": hint_level,
                "content": fallback_hint.content,
                "source": "fallback"
            }

            hint_provided = True

        else:
            flash("Sorry, no hint is available at the moment. Please try again later.", "error")

    if hint_provided:
        session[hint_usage_key] = session.get(hint_usage_key, 0) + 1  ### counts the hints

    return redirect(url_for("exercise", exercise_id=exercise.id))


@app.route('/debugging-profile', methods=["GET", "POST"])
@login_required
def debugging_profile():
    # use: displays the learner's debugging profile and optionally generates an AI summary

    # this function is for the normal profile display (non-AI)
    profile = build_debugging_profile(current_user.id)

    summary_form = GenerateProfileSummaryForm()
    ai_summary = None

    if summary_form.validate_on_submit():
        try:
            # retrieves structured learner data through the MCP tool interface
            # before passing it to the AI summary service
            mcp_profile = get_debugging_profile_via_mcp(
                current_user.id
            )

            ai_summary = generate_ai_profile_summary(
                mcp_profile
            )

        except Exception:
            current_app.logger.exception(
                "Unable to generate the AI debugging-profile summary."
            ) # records the full traceback properly (this replaced print())

            flash(
                "The AI progress summary is currently unavailable. "
                "Please try again.",
                "info"
            )

    return render_template(
        'debugging_profile.html',
        profile=profile,
        header_title='Your Debugging Profile',
        header_subtitle="",
        summary_form=summary_form,
        ai_summary=ai_summary
    )


@app.route(
    "/exercises/<int:exercise_id>/transfer-exercise",
    methods=["POST"]
)
@login_required
def transfer_exercise(exercise_id):
    current_exercise = get_accessible_exercise_or_404(
        exercise_id
    )

    if current_exercise.is_transfer:
        source_exercise = current_exercise.transfer_metadata.source_exercise

    else:
        source_exercise = current_exercise

    form = GenerateTransferExerciseForm()

    if not form.validate_on_submit():
        flash(
            "The transfer exercise could not be requested. "
            "Please try again.",
            "error"
        )

        return redirect(url_for("exercise", exercise_id=current_exercise.id))

    try:
        context = get_transfer_exercise_context_via_mcp(
            user_id=current_user.id,
            exercise_id=source_exercise.id
        )

        generated = generate_transfer_exercise(context)

        validate_transfer_exercise(generated)

        transfer = create_transfer_exercise(
            owner_user_id=current_user.id,
            source_exercise=source_exercise,
            generated=generated
        )

    except Exception:
        db.session.rollback()

        current_app.logger.exception(
            "Transfer exercise generation failed."
        )

        flash(
            "The similar exercise could not be generated. "
            "Please try again.",
            "error"
        )

        return redirect(url_for("exercise", exercise_id=current_exercise.id))

    return redirect(url_for("exercise", exercise_id=transfer.id))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        user = db.session.scalar(sa.select(User).where(User.username == form.username.data))
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password!', 'error')
            return redirect(url_for('login'))
        flash(f'Hello, {form.username.data}!', 'info')
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get('next')
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('index')
        return redirect(next_page)

    return render_template(
        'login.html',
        form=form
    )


@app.route('/logout')
def logout():
    logout_user()
    flash('You have been successfully logged out!', 'success')

    return redirect(url_for('index'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!', 'success')
        return redirect(url_for('login'))
    elif request.method == 'POST':
        flash('Registration failed! Please check your details.', 'error')

    return render_template(
        'registration.html',
        form=form
    )