"""Real integration tests against SQLite (upstream had no tests)."""
import os, tempfile, pytest
_t = tempfile.mkdtemp(prefix="gen-test-")
os.environ["DATABASE_URL"] = f"sqlite:///{os.path.join(_t, 't.db')}"
from fastapi.testclient import TestClient
from app.main import app
from app.db import engine, todos

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c: yield c

@pytest.fixture(autouse=True)
def clean():
    with engine.begin() as c: c.execute(todos.delete())
    yield

def make_payload(i=0):
    return {"title": "sample", "description": "sample"}

def test_ping(client):
    assert client.get("/ping").json() == {"ping": "pong!"}

def test_create_read(client):
    r = client.post("/api/", json=make_payload())
    assert r.status_code == 201
    iid = r.json()["id"]
    assert client.get(f"/api/{iid}/").status_code == 200

def test_missing(client):
    assert client.get("/api/999/").status_code == 404

def test_update_delete(client):
    iid = client.post("/api/", json=make_payload()).json()["id"]
    assert client.put(f"/api/{iid}/", json=make_payload()).status_code == 200
    assert client.delete(f"/api/{iid}/").status_code == 200
    assert client.get(f"/api/{iid}/").status_code == 404

def test_pagination(client):
    for i in range(10): client.post("/api/", json=make_payload(i))
    assert client.get("/api/meta/count").json()["count"] == 10
    p1 = client.get("/api/?limit=3&offset=0").json()
    p2 = client.get("/api/?limit=3&offset=3").json()
    assert len(p1) == 3 and len(p2) == 3
    assert {x["id"] for x in p1}.isdisjoint({x["id"] for x in p2})

def test_bad_pagination(client):
    assert client.get("/api/?limit=0").status_code == 422
