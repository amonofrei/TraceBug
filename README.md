# TraceBug

Code-Guide is an AI-assisted Python debugging tutor designed for novice programmers. It supports learners in identifying and correcting a range of Python bugs through automated testing, graduated Socratic guidance, debugging-history analysis, personalised transfer practice and daily challenges.

## Current Features

- user registration and login
- topic-based Python debugging exercises
- separate Run Code and Submit Solution workflows
- automated testing with learner-facing feedback
- graduated Socratic hints with AI-generated anf predefined support
- attempt history, code comparisons and debugging journeys
- topic progress and learner Debugging Profile
- AI-generated learner progress summaries
- personalised transfer exercises (AI-generated)
- AI-generated daily challenges with clues and progress badges

## Technical Highlights
- controlled subprocess-based code execution with timeout and output limits
- structured validation of AI-generated exercises before storage
- shared models for standard, transfer and challenge exercises
- learner-specific access control for generated content
- local MCP server and client exposing read-only learner-context tools
- SQLAlchemy persistence and Flask-WTF form validation with CSRF protection

## Technology Stack

- Python
- Flask
- Jinja2
- Flask-SQLAlchemy / SQLAlchemy
- Flask-WTF and WTForms
- Flask-Login
- SQLite
- HTML and CSS
- Bootstrap
- OpenAI API
- Model Context Protocol Python SDK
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

The core exercise workflow can run without an OpenAI API key. In that case, predefined hints remain available, but AI summaries and generated practice features will not be available.

To enable AI features, create a local `.env` file in the project root and add:

```bash
OPENAI_API_KEY=your_api_key_here
```
The .env file is excluded from Git and was not committed.

Alternatively, contact the project owner to request an API key for the AI service.

6. Create and seed the database

```bash
python setup_db.py
```
This creates the SQLite database and loads the core topics, exercises and predefined hints.

Note: running `setup_db.py` clears and recreates the seeded topics, exercises, hints and stored attempts. It should therefore be used for initial setup or an intentional database reset.

7.Run the Flask application:

```bash
flask run
```

The application should then be available at:

```bash
http://127.0.0.1:5000
```

If ```python``` does not work, use ```python3``` instead.

## Running the Tests

Run the full automated test suite:

`python -m pytest -v`

Run only the code-execution tests:

`python -m pytest tests/test_code_execution.py -v`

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
│   └── test_code_execution.py
├── weekly_progress/
│   ├── app_evolution_screenshots/
│   ├── drafts_and_notes/
│   └── weekly_ending_*.md
├── .flaskenv
├── .gitignore
├── config.py
├── mcp_server.py
├── README.md
├── requirements.txt
└── setup_db.py
```

## Architecture Summary

TraceBug uses a layered Flask architecture:

- Jinja templates and CSS form the presentation layer.
- Flask routes and WTForms coordinate requests and form handling.
- SQLAlchemy models manage persistent application data.
- service modules contain reusable execution, analysis, generation and validation logic.
- a local MCP server exposes selected read-only learner-context tools.
- OpenAI services receive controlled structured context rather than direct database access.

Standard exercises, transfer exercises and daily challenges reuse the same core `Exercise`, `Hint` and `Attempt` models. Type-specific ownership and generation information is stored in separate metadata models.

## Code Execution and Safety

Learner code is executed in a separate Python subprocess rather than directly inside the Flask request process. The execution service applies a timeout, output limits, blocked interactive input and temporary working-directory isolation.

This reduces the risks associated with direct in-process execution, but it is not a complete production security sandbox. TraceBug is intended for controlled local evaluation rather than unrestricted public deployment.

## Author

Ana Maria Onofrei
MSc Computer Science
University of Birmingham

## Status

TraceBug is under active development as an MSc Computer Science project.