from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
login = LoginManager(app)
login.login_view = 'login'
login.login_message = "Please log in before accessing the topics page."
login.login_message_category = "error"

app.config.from_object(Config)
db = SQLAlchemy(app)

from app import routes, models