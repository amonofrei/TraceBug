from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, BooleanField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError

from app.models import User
from app import db
import sqlalchemy as sa


class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')


class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField('Repeat Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(User.username == username.data))
        if user is not None:
            raise ValidationError('Please use a different username.')

    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user is not None:
            raise ValidationError('Please use a different email address.')


class GenerateProfileSummaryForm(FlaskForm):
    # used to request an AI-generated debugging profile/progress summary
    submit = SubmitField("Generate Profile Summary")


class GenerateJourneyReplayForm(FlaskForm):
    submit = SubmitField("See Your Debugging Journey")


class ExerciseCodeForm(FlaskForm):
    submitted_code = TextAreaField("Python code", validators=[DataRequired()])
    run_code = SubmitField("Run Code")
    submit_solution = SubmitField("Submit Solution")


class GenerateTransferExerciseForm(FlaskForm):
    submit = SubmitField("Generate Exercise")


class GenerateDailyChallengeForm(FlaskForm):
    submit = SubmitField("Generate Today's Challenge")


class RevealChallengeClueForm(FlaskForm):
    submit = SubmitField("Show Clue")
