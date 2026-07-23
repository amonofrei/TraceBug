# CodeGuide

AI-assisted Python debugging tutor for novice programmers.

## Current Features

- user registration and login
- topic-based debugging exercises
- automated assertion-based testing
- correct, incorrect answer, and execution-error feedback
- predefined progressive Socratic hints
- AI-generated graduated hints with predefined fallback support
- hint-usage tracking
- attempt history and individual attempt details
- topic progress and exercise status tracking
- learner Debugging Profile
- local MCP server and client for retrieving structured debugging-profile data

## Planned Features

- AI-generated learner progress summary using MCP profile data
- additional MCP tools for personalised learning support
- user evaluation and usability testing

## Technology Stack

- Python
- Flask
- Jinja2
- Flask-SQLAlchemy / SQLAlchemy
- Flask-WTF
- SQLite
- HTML
- CSS
- Bootstrap
- OpenAI API / LM Studio

## Installation and Setup

1. Clone the repository:

```bash
git clone <repository-url>
cd CodeGuide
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

5. Set up AI hints (optional):

CodeGuide can run with either AI-generated hints or predefined fallback hints.

To enable AI-generated hints, create a local `.env` file in the root project folder and add:

```bash
OPENAI_API_KEY=your_api_key_here
```

6.Create the database tables and initial data:

```bash
python setup_db.py
```

7.Run the Flask application:

```bash
flask run
```

The application should then be available at:

```bash
http://127.0.0.1:5000
```

If ```python``` does not work, use ```python3``` instead.


## Project Structure

```text
CodeGuide/
├── app/
│   ├── static/
│   │   ├── style.css
│   │   └── images/
│   │       ├── fixing-bugs.svg
│   │       ├── solution-mindset.svg
│   │       └── start-learning.svg
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── registration.html
│   │   ├── exercise.html
│   │   ├── exercise_attempts.html
│   │   ├── topics.html 
│   │   ├── topic_exercises.html
│   │   ├── attempts.html
│   │   ├── attempt_details.html
│   │   └── debugging_profile.html
│   ├── services/
│   │   ├── ai_hints.py
│   │   ├── ai_journey_replay.py
│   │   ├── ai_profile_summary.py
│   │   ├── debugging_journey.py
│   │   ├── debugging_profile.py
│   │   ├── code_execution.py
│   │   ├── execution_worker.py
│   │   └── mcp_client.py       
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   └── routes.py
├── data/
│   └── seed_data.py
├── tests/
├── weekly_progress/    # project plans, report drafts, research/design/testing notes
│   ├── drafts_and_notes/
│   └── weekly progress logs
├── .flaskenv
├── .gitignore
├── config.py
├── mcp_server.py
├── README.md
├── requirements.txt
└── setup_db.py
```

## Author

Ana Maria Onofrei

MSc Computer Science

University of Birmingham

## Status

Project currently under development.