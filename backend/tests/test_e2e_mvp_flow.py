import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

from app.core.database import get_session
from app.main import app


@pytest.fixture(name="client")
def client_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        def get_test_session():
            yield session

        app.dependency_overrides[get_session] = get_test_session
        yield TestClient(app)
        app.dependency_overrides.clear()


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_complete_backend_mvp_flow_with_fake_agents(client: TestClient):
    register_response = client.post(
        "/auth/register",
        json={"email": "max@example.com", "password": "secret-password", "name": "Max"},
    )
    assert register_response.status_code == 201
    token = register_response.json()["access_token"]

    profile_response = client.put(
        "/me/profile",
        headers=auth_headers(token),
        json={
            "interests": ["ai", "productivity"],
            "skills": ["android", "python"],
            "target_goal": "side_project",
            "market_preference": "b2c",
            "complexity_preference": "medium",
            "monetization_preference": "subscription",
            "excluded_markets": ["gambling"],
            "preferred_language": "de",
        },
    )
    assert profile_response.status_code == 200

    me_response = client.get("/me", headers=auth_headers(token))
    assert me_response.status_code == 200
    assert me_response.json()["profile"]["target_goal"] == "side_project"

    idea_run_response = client.post("/idea-runs", headers=auth_headers(token), json={})
    assert idea_run_response.status_code == 201
    idea_run = idea_run_response.json()
    assert idea_run["status"] == "completed"
    assert len(idea_run["ideas"]) == 10

    idea_id = idea_run["ideas"][0]["id"]
    select_response = client.patch(
        f"/ideas/{idea_id}",
        headers=auth_headers(token),
        json={"status": "selected", "is_favorite": True},
    )
    assert select_response.status_code == 200
    assert select_response.json()["status"] == "selected"

    brief_response = client.post(f"/ideas/{idea_id}/product-brief", headers=auth_headers(token))
    assert brief_response.status_code == 201
    brief = brief_response.json()
    assert len(brief["mvp_features"]) >= 3

    landing_page_response = client.post(f"/ideas/{idea_id}/landing-page", headers=auth_headers(token))
    assert landing_page_response.status_code == 201
    landing_page = landing_page_response.json()
    landing_page_id = landing_page["id"]
    assert landing_page["slug"]

    preview_response = client.get(f"/landing-pages/{landing_page_id}/preview", headers=auth_headers(token))
    assert preview_response.status_code == 200
    assert landing_page["headline"] in preview_response.text

    publish_response = client.post(f"/landing-pages/{landing_page_id}/publish", headers=auth_headers(token))
    assert publish_response.status_code == 200
    published = publish_response.json()
    assert published["is_published"] is True

    public_response = client.get(f"/l/{published['slug']}")
    assert public_response.status_code == 200
    assert published["headline"] in public_response.text

    signup_response = client.post(
        f"/l/{published['slug']}/signup",
        json={"email": "tester@example.com", "consent": True},
    )
    assert signup_response.status_code == 201

    metrics_response = client.get(f"/landing-pages/{landing_page_id}/metrics", headers=auth_headers(token))
    assert metrics_response.status_code == 200
    metrics = metrics_response.json()
    assert metrics["pageviews"] >= 1
    assert metrics["signups"] == 1
    assert metrics["conversion_rate"] > 0

    report_response = client.post(f"/landing-pages/{landing_page_id}/validation-report", headers=auth_headers(token))
    assert report_response.status_code == 201
    report = report_response.json()
    assert report["signal"] in {"insufficient_data", "weak", "promising", "strong"}
    assert report["recommendation"]
