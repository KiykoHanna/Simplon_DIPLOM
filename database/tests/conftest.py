
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from api.main import app
from api.dependencies import get_db
from database.connection import Base
import database.models
from api.limiter import limiter

@pytest.fixture(autouse=True)
def reset_rate_limiter():
    limiter.reset()

@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=engine)
    app.state.TestingSessionLocal = TestingSessionLocal

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app, base_url="http://localhost") as test_client:
        yield test_client

    app.dependency_overrides.clear()
    del app.state.TestingSessionLocal
    Base.metadata.drop_all(bind=engine)
    engine.dispose()

def test_trusted_host_accepts_localhost(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_trusted_host_rejects_unknown_host(client):
    response = client.get(
        "/health",
        headers={"Host": "evil.example.com"},
    )
    assert response.status_code == 400