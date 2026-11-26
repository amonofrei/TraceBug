import pytest


@pytest.fixture
def invitation_required(app, monkeypatch):
    monkeypatch.setitem(
        app.config, "REGISTRATION_INVITE_REQUIRED", True
    )
    monkeypatch.setitem(
        app.config, "REGISTRATION_INVITE_TOKEN", "test-invite"
    )


@pytest.mark.parametrize("method", ["GET", "POST"])
def test_registration_without_invitation(
    client, invitation_required, method
):
    response = client.open("/register", method=method)

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_invalid_invitation(client, invitation_required):
    response = client.get("/register?invite=invalid")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_valid_invitation(client, invitation_required):
    response = client.get("/register?invite=test-invite")

    assert response.status_code == 302
    assert response.headers["Location"] == "/register"

    # Registration remains accessible without the token in the URL
    response = client.get("/register")

    assert response.status_code == 200


def test_rotated_invitation_token(
    app, client, invitation_required, monkeypatch
):
    client.get("/register?invite=test-invite")

    monkeypatch.setitem(
        app.config, "REGISTRATION_INVITE_TOKEN", "new-test-invite"
    )

    response = client.get("/register")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_missing_token_configuration(
    app, client, invitation_required, monkeypatch
):
    monkeypatch.setitem(
        app.config, "REGISTRATION_INVITE_TOKEN", ""
    )

    response = client.get("/register")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_unrestricted_registration(app, client, monkeypatch):
    monkeypatch.setitem(
        app.config, "REGISTRATION_INVITE_REQUIRED", False
    )

    response = client.get("/register")

    assert response.status_code == 200


def test_invitation_cleared_after_registration(
    client, invitation_required
):
    client.get("/register?invite=test-invite")

    response = client.post(
        "/register",
        data={
            "username": "invite_tester",
            "email": "invite-tester@example.com",
            "password": "TestPassword123!",
            "password2": "TestPassword123!"
        }
    )

    # Registration succeeded
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"

    # Invitation authorisation has been cleared
    with client.session_transaction() as session:
        assert "registration_invite" not in session

    # Registration is blocked without reopening the invitation link
    response = client.get("/register")

    assert response.status_code == 302
    assert response.headers["Location"] == "/login"