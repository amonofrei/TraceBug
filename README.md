# CodeGuide

AI-assisted Python debugging tutor for novice programmers.

## Current and Planned Features

- User authentication
- Debugging exercises
- Automated testing
- Socratic hints
- Progress tracking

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

5. Create the database tables and initial data:

```bash
python setup_db.py
```

6. Run the Flask application:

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
│   │   └── style.css
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   ├── registration.html
│   │   ├── exercise.html
│   │   ├── topics.html 
│   │   ├── topic_exercises.html
│   │   └── attempts.html
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   └── routes.py
├── data/
│   └── seed_data.py
├── tests/
├── weekly_progress/
│   ├── week_ending_12_june.md
│   ├── week_ending_19_june.md
│   └── week_ending_26_june.md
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