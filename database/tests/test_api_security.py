
import pytest

from api.security import create_access_token
from database.models.user import User
from datetime import datetime, timedelta, timezone

import jwt
from sqlalchemy import select

from database.config import settings


@pytest.fixture
def auth_headers(client):
    session_factory = client.app.state.TestingSessionLocal
    db = session_factory()

    test_user = User(
        username="security_test",
        email="security@example.com",
        hashed_password="not_used",
        is_active=True,
        is_admin=False,
    )
    db.add(test_user)
    db.commit()
    db.refresh(test_user)

    token = create_access_token(str(test_user.id))
    db.close()

    return {"Authorization": f"Bearer {token}"}


@pytest.mark.parametrize(
    "url",
    [
        "/datasets?offset=-1",
        "/datasets?limit=0",
        "/datasets?limit=1001",
        "/experiments?offset=-1",
        "/experiments?limit=0",
        "/tracking-results?offset=-1",
        "/tracking-results?limit=1001",
        "/evaluation-runs?limit=0",
    ],
)
def test_invalid_pagination_parameters(client, auth_headers, url):
    response = client.get(url, headers=auth_headers)
    assert response.status_code == 422


def test_protected_routes_reject_missing_token(client):
    routes = [
        "/experiments",
        "/tracking-results",
        "/evaluation-runs",
        "/datasets",
    ]

    for route in routes:
        assert client.get(route).status_code == 401


def test_protected_routes_reject_invalid_token(client):
    routes = [
        "/experiments",
        "/tracking-results",
        "/evaluation-runs",
        "/datasets",
    ]
    headers = {"Authorization": "Bearer invalid-token"}

    for route in routes:
        assert client.get(route, headers=headers).status_code == 401


def test_health_endpoint_is_public(client):
    assert client.get("/health").status_code == 200


def test_inactive_user_cannot_access_api(client, auth_headers):
    session_factory = client.app.state.TestingSessionLocal
    db = session_factory()

    test_user = db.scalar(
        select(User).where(User.username == "security_test")
    )
    test_user.is_active = False
    db.commit()
    db.close()

    response = client.get("/datasets", headers=auth_headers)

    assert response.status_code == 403
    assert response.json()["detail"] == "Inactive user"


def test_token_with_invalid_user_id_is_rejected(client):
    token = create_access_token("999999")
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get("/datasets", headers=headers)

    assert response.status_code == 401


def test_token_with_invalid_subject_is_rejected(client):
    token = jwt.encode(
        {
            "sub": "invalid",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        },
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get("/datasets", headers=headers)

    assert response.status_code == 401


@pytest.mark.parametrize(
    "url",
    [
        "/datasets?offset=1%20OR%201=1",
        "/experiments?limit=1%20OR%201=1",
        "/tracking-results/1%20OR%201=1",
        "/evaluation-runs/1%20OR%201=1",
    ],
)
def test_sql_injection_in_query_parameters_is_rejected(
    client, auth_headers, url
):
    response = client.get(url, headers=auth_headers)

    assert response.status_code in (404, 422)


@pytest.mark.parametrize(
    "url",
    [
        "/datasets/not-an-id",
        "/experiments/not-an-id",
        "/tracking-results/not-an-id",
        "/evaluation-runs/not-an-id",
    ],
)
def test_invalid_resource_ids_return_422(client, auth_headers, url):
    response = client.get(url, headers=auth_headers)
    assert response.status_code == 422


@pytest.mark.parametrize(
    "url",
    [
        "/datasets/999999",
        "/experiments/999999",
        "/tracking-results/999999",
        "/evaluation-runs/999999",
    ],
)
def test_nonexistent_resources_return_404(client, auth_headers, url):
    response = client.get(url, headers=auth_headers)
    assert response.status_code == 404


def test_invalid_authorization_header_is_rejected(client):
    response = client.get(
        "/datasets",
        headers={"Authorization": "Basic invalid"},
    )
    assert response.status_code in (401, 403)


def test_unknown_endpoint_returns_404(client):
    response = client.get("/this-endpoint-does-not-exist")
    assert response.status_code == 404

def test_trusted_host_accepts_localhost(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_trusted_host_rejects_unknown_host(client):
    response = client.get(
        "/health",
        headers={"Host": "evil.example.com"},
    )
    assert response.status_code == 400