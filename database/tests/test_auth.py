# tests/test_auth.py

from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
import pytest
from api.dependencies import get_current_admin
from api.limiter import limiter

import jwt
from database.config import settings


def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "testpassword123",
        },
    )

    assert response.status_code == 201

    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data
    assert "hashed_password" not in data
    assert "password" not in data


def test_register_duplicate_username(client):
    payload = {
        "username": "duplicate",
        "email": "duplicate@example.com",
        "password": "testpassword123",
    }

    first_response = client.post("/auth/register", json=payload)
    second_response = client.post("/auth/register", json={
        **payload,
        "email": "another@example.com",
    })

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_login_user(client):
    client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "testpassword123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "loginuser",
            "password": "testpassword123",
        },
    )

    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "username": "wrongpass",
            "email": "wrongpass@example.com",
            "password": "correctpassword123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "wrongpass",
            "password": "incorrectpassword",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"
    assert response.headers["www-authenticate"] == "Bearer"


def test_protected_route_without_token(client):
    response = client.get("/datasets")

    assert response.status_code == 401


def test_protected_route_with_valid_token(client):
    client.post(
        "/auth/register",
        json={
            "username": "authorized",
            "email": "authorized@example.com",
            "password": "testpassword123",
        },
    )

    login_response = client.post(
        "/auth/login",
        json={
            "username": "authorized",
            "password": "testpassword123",
        },
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/datasets",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json() == []


def test_protected_route_with_invalid_token(client):
    response = client.get(
        "/datasets",
        headers={"Authorization": "Bearer invalid.token.value"},
    )

    assert response.status_code == 401


def test_protected_route_with_expired_token(client):
    expired_token = jwt.encode(
        {
            "sub": "1",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
        },
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )

    response = client.get(
        "/datasets",
        headers={"Authorization": f"Bearer {expired_token}"},
    )

    assert response.status_code == 401



def test_regular_user_is_not_admin(client):
    from database.models.user import User

    regular_user = User(
        id=1,
        username="regular",
        email="regular@example.com",
        hashed_password="hashed",
        is_active=True,
        is_admin=False,
    )

    with pytest.raises(HTTPException) as exc_info:
        get_current_admin(current_user=regular_user)

    assert exc_info.value.status_code == 403
    assert exc_info.value.detail == "Administrator access required"


def test_admin_user_passes_admin_dependency(client):
    from database.models.user import User

    admin_user = User(
        id=2,
        username="admin",
        email="admin@example.com",
        hashed_password="hashed",
        is_active=True,
        is_admin=True,
    )

    result = get_current_admin(current_user=admin_user)

    assert result is admin_user


def test_user_response_does_not_expose_sensitive_fields(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "safe_user",
            "email": "safe@example.com",
            "password": "StrongPassword123",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert "password" not in data
    assert "hashed_password" not in data
    assert "jwt_secret_key" not in data
    assert data["is_admin"] is False


@pytest.mark.parametrize(
    "payload",
    [
        {
            "username": "ab",
            "email": "valid@example.com",
            "password": "StrongPassword123",
        },
        {
            "username": "valid_user",
            "email": "valid@example.com",
            "password": "short",
        },
        {
            "username": "valid_user",
            "email": "invalid-email",
            "password": "StrongPassword123",
        },
        {
            "username": "valid_user",
            "email": "valid@example.com",
        },
    ],
)
def test_register_rejects_invalid_data(client, payload):
    response = client.post("/auth/register", json=payload)

    assert response.status_code == 422


def test_login_unknown_user_returns_generic_error(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "unknown_user",
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


def test_login_wrong_password_returns_same_error(client):
    client.post(
        "/auth/register",
        json={
            "username": "existing_user",
            "email": "existing@example.com",
            "password": "StrongPassword123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "existing_user",
            "password": "WrongPassword123",
        },
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid username or password"


def test_register_duplicate_email(client):
    payload = {
        "username": "first_user",
        "email": "duplicate@example.com",
        "password": "StrongPassword123",
    }

    first = client.post("/auth/register", json=payload)
    assert first.status_code == 201

    second = client.post(
        "/auth/register",
        json={
            "username": "second_user",
            "email": "duplicate@example.com",
            "password": "StrongPassword123",
        },
    )

    assert second.status_code == 409


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"username": "user"},
        {"password": "StrongPassword123"},
        {"username": 123, "password": "StrongPassword123"},
    ],
)
def test_login_rejects_invalid_data(client, payload):
    response = client.post("/auth/login", json=payload)
    assert response.status_code == 422

def test_login_rate_limit(client):
    limiter.reset()

    payload = {
        "username": "unknown_user",
        "password": "WrongPassword123",
    }

    for _ in range(5):
        response = client.post("/auth/login", json=payload)
        assert response.status_code == 401

    response = client.post("/auth/login", json=payload)
    assert response.status_code == 429

    limiter.reset()