from urllib.parse import urlsplit

import sqlalchemy as sa

from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, current_user, login_required, logout_user

from app import app, db
from app.models import User, Topic
from app.forms import LoginForm, RegistrationForm


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/topics')
@login_required
def topics():
    topics = db.session.scalars(sa.select(Topic).order_by(Topic.name)).all()
    return render_template('topics.html', topics=topics)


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
        flash(f'Hello, {form.username.data}!')
        login_user(user, remember=form.remember_me.data)
        next_page = request.args.get('next')
        if not next_page or urlsplit(next_page).netloc != '':
            next_page = url_for('index')
        return redirect(next_page)
    return render_template('login.html', form=form)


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
    return render_template('registration.html', form=form)