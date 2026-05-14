import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine, select

from app.core.database import get_session
from app.core.security import verify_password
from app.main import app
from app.users.models import User


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_test_session():
        yield session

    app.dependency_overrides[get_session] = get_test_session
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_register_creates_user_and_returns_public_fields(client: TestClient, session: Session):
    response = client.post(
        "/auth/register",
        json={"email": "max@example.com", "password": "secret-password", "name": "Max"},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "max@example.com"
    assert body["name"] == "Max"
    assert body["auth_provider"] == "local"
    assert body["is_active"] is True
    assert "id" in body
    assert "password" not in body
    assert "password_hash" not in body

    stored_user = session.exec(select(User).where(User.email == "max@example.com")).one()
    assert stored_user.email == "max@example.com"
    assert stored_user.password_hash != "secret-password"
    assert verify_password("secret-password", stored_user.password_hash) is True


def test_register_rejects_duplicate_email(client: TestClient):
    payload = {"email": "max@example.com", "password": "secret-password", "name": "Max"}

    first_response = client.post("/auth/register", json=payload)
    second_response = client.post("/auth/register", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json() == {"detail": "Email already registered"}


def test_login_accepts_registered_user_credentials(client: TestClient):
    client.post(
        "/auth/register",
        json={"email": "max@example.com", "password": "secret-password", "name": "Max"},
    )

    response = client.post(
        "/auth/login",
        json={"email": "max@example.com", "password": "secret-password"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["email"] == "max@example.com"
    assert body["name"] == "Max"
    assert body["is_active"] is True
    assert "password" not in body
    assert "password_hash" not in body


def test_login_rejects_wrong_password(client: TestClient):
    client.post(
        "/auth/register",
        json={"email": "max@example.com", "password": "secret-password", "name": "Max"},
    )

    response = client.post(
        "/auth/login",
        json={"email": "max@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert response.json() == {"detail": "Invalid email or password"}
