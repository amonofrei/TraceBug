# CodeGuide

AI-assisted Python debugging tutor for novice programmers.

## Current Features

- user registration and login
- topic-based debugging exercises
- automated assertion-based testing
- correct/incorrect/flawed logic feedback
- predefined progressive Socratic hints
- attempt tracking
- progress/status display

## Planned Features

- AI-generated Socratic hints
- Model Context Protocol (MCP) integration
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
│   │   ├── topics.html 
│   │   ├── topic_exercises.html
│   │   └── attempts.html
    ├── services/
        └── ai_hints.py
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   └── routes.py
├── data/
│   └── seed_data.py
├── tests/
├── weekly_progress/
│   ├── drafts_and_notes/
│   ├── week_ending_12_june.md
│   ├── week_ending_19_june.md
│   ├── week_ending_26_june.md
│   └── week_ending_3_july.md
├── .flaskenv
├── .gitignore
├── config.py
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