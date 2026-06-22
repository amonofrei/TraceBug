from flask import render_template, redirect, url_for, flash, request
#from flask_login import login_user, current_user, login_required, logout_user

from app import app


@app.route('/')
def index():
    return render_template('index.html')