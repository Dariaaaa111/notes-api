from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_note():
    created = client.post("/notes", json={"text": "hello"})
    assert created.status_code == 201
    note_id = created.json()["id"]
    assert client.get(f"/notes/{note_id}").json()["text"] == "hello"


def test_note_not_found():
    assert client.get("/notes/999").status_code == 404

def test_delete_note():
    created = client.post("/notes", json={"text": "to delete"})
    note_id = created.json()["id"]
    assert client.delete(f"/notes/{note_id}").status_code == 200
    assert client.get(f"/notes/{note_id}").status_code == 404