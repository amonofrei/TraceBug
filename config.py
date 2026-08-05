import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'REDACTED_LEGACY_KEY'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')

    OPENAI_HINT_MODEL = "gpt-5.4-mini"
    OPENAI_TRANSFER_MODEL = "gpt-5.6-terra"
    OPENAI_CHALLENGE_MODEL = "gpt-5.6-terra"
    OPENAI_ANALYSIS_MODEL = "gpt-5.6-terra"
