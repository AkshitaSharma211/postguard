import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from main import app

GOOD = {"title": "Hello", "content": "This is a kind and friendly post. " * 3}


@pytest.fixture
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    TestSession = sessionmaker(bind=engine)

    def test_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def create(client, data=GOOD):
    return client.post("/posts/", json=data).json()["id"]


def test_full_flow(client):
    post_id = create(client)
    assert client.post(f"/posts/{post_id}/submit/").json()["status"] == "approved"
    assert client.patch(f"/posts/{post_id}/publish/").json()["status"] == "published"
    assert client.post(f"/posts/{post_id}/submit/").status_code == 409


def test_short_post_is_saved_then_flagged(client):
    post_id = create(client, {"title": "Hi", "content": "Too short"})
    result = client.post(f"/posts/{post_id}/submit/").json()
    assert result["status"] == "flagged"
    assert result["flagged_reasons"]
    assert client.patch(f"/posts/{post_id}/publish/").status_code == 409


def test_draft_cannot_be_published(client):
    assert client.patch(f"/posts/{create(client)}/publish/").status_code == 409


def test_errors(client):
    assert client.get("/posts/999").status_code == 404
    assert client.post("/posts/", json={"title": " ", "content": "x"}).status_code == 422
    assert client.get("/posts/?status=wrong").status_code == 422


def test_filter_by_status(client):
    create(client)
    assert len(client.get("/posts/?status=draft").json()) == 1
    assert client.get("/posts/?status=published").json() == []
