import os

# configure the safe test database first, and only then load the application that will use it
os.environ["DATABASE_URI"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-secret-key"

import pytest

from app import app as flask_app
from app import db


@pytest.fixture()
def app():
    """Create a clean TraceBug application for each test."""

    flask_app.config.update(
        TESTING=True,
        WTF_CSRF_ENABLED=False,
    )

    with flask_app.app_context():
        db.create_all()

        yield flask_app

        db.session.remove()
        db.drop_all()

# the client lets the tests make fake HTTP requests to TraceBug without opening a real browser or running a real web server
@pytest.fixture()
def client(app):
    """Provide a Flask test client."""

    return app.test_client()