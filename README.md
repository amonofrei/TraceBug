# TraceBug

TraceBug is an AI-assisted Python debugging tutor designed for novice programmers. It supports learners in identifying and correcting Python bugs through automated testing, graduated Socratic guidance, debugging-history analysis, personalised feedback, transfer practice and daily challenges.

TraceBug was developed as an MSc Computer Science project at the University of Birmingham. The system aims to keep learners actively engaged in the debugging process, using generative AI for guidance, reflection and personalised practice.

## Features

- topic-based debugging exercises built around small, self-contained Python programs with defined expected behaviour
- separate Run Code and Submit Solution workflows
- predefined assertion-based assessment with learner-facing feedback
- three levels of graduated Socratic hints (AI-generated hints with predefined hints available as a fallback)
- attempt history with code comparisons and exercise-level debugging journeys
- learner debugging profiles derived from stored attempt data
- AI-generated debugging journey replays and progress summaries
- personalised AI-generated transfer exercises based on previously solved exercises
- AI-generated daily challenges informed by learner progress and recent challenge history
- daily challenge clues, progress path and milestone badges
- topic progress tracking
- learner-specific access control for generated content
- user registration, login and protected learner routes

## Technology Stack

- Python
- Flask
- Jinja2
- Flask-SQLAlchemy / SQLAlchemy
- Flask-WTF and WTForms
- Flask-Login
- SQLite
- HTML, CSS and JavaScript
- Bootstrap
- OpenAI API
- Model Context Protocol Python SDK
- Waitress
- pytest

## Installation and Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd TraceBug
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment

On Windows PowerShell:
```bash
.venv\Scripts\activate
```

On macOS/Linux:
```bash
source .venv/bin/activate
```
4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

5. Configure AI features:

The core debugging workflow can run without an OpenAI API key. Run Code, Submit Solution, automated tests, learner analytics and predefined hints remain available. AI-generated hints, summaries and generated practice activities require API access.

A `.env` file is included in the repository with the following placeholder:

```bash
OPENAI_API_KEY=your_api_key_here
```

To enable the AI-assisted features for assessment, add the API key provided in Appendix A of the project report after `OPEN_API_KEY=`.

Private local configuration was stored separately in `env.private`, which is excluded from Git.

6. Create and seed the database

```bash
python setup_db.py
```
This creates the database tables and loads the predefined core topics, exercises and hints.

Note: running `setup_db.py` deletes existing hints, attempts, exercises and topics before reseeding them. It should therefore only be used for initial setup or an intentional database reset.

7.Run the Flask application:

```bash
flask run
```

The application should then be available at:

```bash
http://127.0.0.1:5000
```

If ```python``` does not work, use ```python3``` instead.

## Waitress study server

The project also includes a Waitress entry point:

```bash
python study_server.py
```

The application should then be available locally at:

```bash
http://127.0.0.1:5000
```

This was used for controlled study access without Flask debug mode.

## Running the Tests

Run the full automated test suite:

```bash
python -m pytest -v
```

Run only the code-execution tests:

```bash
python -m pytest tests/test_code_execution.py -v
```

The test suite covers code execution, exercise routes, hint behaviour, learner analytics, transfer practice, Daily Challenges and route protection.

## Project Structure

```text
TraceBug/
├── app/
│   ├── services/
│   │   ├── ai daily_challenge.py
│   │   ├── ai_hints.py
│   │   ├── ai_journey_replay.py
│   │   ├── ai_profile_summary.py
│   │   ├── ai_transfer_exercise.py
│   │   ├── code_execution.py
│   │   ├── daily_challenge_context.py
│   │   ├── daily_challenge_creation.py
│   │   ├── daily_challenge_progress.py
│   │   ├── daily_challenge_validation.py
│   │   ├── debugging_journey.py
│   │   ├── debugging_profile.py
│   │   ├── execution_worker.py
│   │   ├── mcp_client.py
│   │   ├── transfer_exercise_context.py
│   │   ├── transfer_exercise_creation.py
│   │   └── transfer_exercise_validation.py
│   ├── static/
│   │   ├── images/
│   │   └── style.css
│   ├── templates/
│   │   ├── _daily_challenge_history.html
│   │   ├── _daily_challenge_path.html
│   │   ├── _daily_challenge_progress.html
│   │   ├── attempt_details.html
│   │   ├── attempts.html
│   │   ├── base.html
│   │   ├── daily_challenge.html
│   │   ├── daily_challenge_landing.html
│   │   ├── debugging_profile.html
│   │   ├── exercise.html
│   │   ├── exercise_debugging_journey.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── registration.html 
│   │   ├── topic_exercises.html
│   │   └── topics.html      
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   └── routes.py
├── data/
│   └── seed_data.py
├── tests/
│   ├── conftest.py
│   ├── test_code_execution.py
│   ├── test_daily_challenge.py
│   ├── test_debugging_profile.py
│   ├── test_exercise_routes.py
│   ├── test_hint_unlocking.py
│   ├── test_route_protection.py
│   └── test_transfer_progress.py
├── weekly_progress/
│   ├── app_evolution_screenshots/
│   ├── drafts_and_notes/
│   └── weekly_ending_*.md
├── .flaskenv
├── .gitignore
├── .railwayignore
├── config.py
├── mcp_server.py
├── README.md
├── requirements.txt
├── setup_db.py
└── study_server.py
```

## Architecture Summary

TraceBug follows a layered, modular Flask architecture. Jinja/HTML templates, CSS and JavaScript provide the presentation layer, while Flask routes and WTForms coordinate requests and form handling. SQLAlchemy manages persistent application data, and service modules contain reusable learner analytics, code execution, AI generation and validation logic.

Standard exercises, transfer exercises and daily challenges reuse the same core `Exercise`, `Hint` and `Attempt` models. Type-specific ownership and generation information is stored in separate metadata models.

Learner analytics for the debugging profile and debugging journey are calculated from stored attempt data, while selected learner context is exposed to AI-assisted features through a local Model Context Protocol (MCP) interface.

Generative AI is used for hints, reflective summaries, and personalised practice. Submitted code is assessed through assertion-based tests.

## Code Execution and Safety

Run Code and Submit Solution use the same subprocess-based execution service. Learner code is executed outside the Flask application process with a timeout, bounded output, blocked interactive input, temporary working directories and process-level cleanup.

Run Code executes only the code currently in the editor and does not create an assessed attempt. Submit Solution uses the same execution pathway but also runs the stored assertions tests and retains the application's attempt, hint and progress behaviour.

These controls improve separation and failure handling but do not provide a complete production-grade security sandbox. TraceBug is intended as a controlled educational research prototype rather than a platform for unrestricted execution of arbitrary public code.

## Deployment

TraceBug has been used for controlled remote participant access through Railway, with Waitress as the WSGI server and persistent SQLite storage.

The deployed version is available at:

https://tracebug.up.railway.app/

Deployment secrets are provided through environment variables and are not stored in the repository.

## Author

Ana Maria Onofrei

MSc Computer Science

University of Birmingham
