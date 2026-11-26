import os
from dotenv import load_dotenv
import secrets


basedir = os.path.abspath(os.path.dirname(__file__))

# load the public environment file first
load_dotenv(os.path.join(basedir, ".env"))

# if a private local environment file exists, its values override the public ones
load_dotenv(
    os.path.join(basedir, ".env.private"),
    override=True
)

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)

    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')

    OPENAI_HINT_MODEL = "gpt-5.4-mini"
    OPENAI_TRANSFER_MODEL = "gpt-5.6-terra"
    OPENAI_CHALLENGE_MODEL = "gpt-5.6-terra"
    OPENAI_ANALYSIS_MODEL = "gpt-5.6-terra"

    REGISTRATION_INVITE_REQUIRED = (
            os.environ.get("REGISTRATION_INVITE_REQUIRED") == "1"
    )

    REGISTRATION_INVITE_TOKEN = os.environ.get(
        "REGISTRATION_INVITE_TOKEN", ""
    )
