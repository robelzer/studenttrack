import os
import sys
 
import pytest
 
os.environ["DATABASE_URL"] = "sqlite:///:memory:"   # temporary database
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
 
import mlcore  # noqa: E402
from app import app  # noqa: E402
 
STUDENT = {"name": "Abel", "hours": 10, "attendance": 90, "previous": 70}
 
 
def register(client, username):
    return client.post("/api/register",
                       json={"username": username, "password": "secret1"})
 
 
def test_register_and_add_student():
    client = app.test_client()
    assert register(client, "sara").status_code == 201
    assert client.post("/api/students", json=STUDENT).status_code == 201
    assert client.get("/api/students").get_json()[0]["name"] == "Abel"
 
 
def test_students_require_login():
    assert app.test_client().get("/api/students").status_code == 401
 
 
def test_invalid_student_rejected():
    client = app.test_client()
    register(client, "kebede")
    bad = dict(STUDENT, attendance=150)
    assert client.post("/api/students", json=bad).status_code == 400
 
 
def test_other_user_cannot_delete_student():
    owner = app.test_client()
    register(owner, "owner1")
    created = owner.post("/api/students", json=STUDENT).get_json()
    stranger = app.test_client()
    register(stranger, "stranger1")
    r = stranger.delete("/api/students/" + str(created["id"]))
    assert r.status_code == 404
 
 
@pytest.mark.skipif(mlcore.load_model() is None,
                    reason="run: flask --app app train")
def test_prediction_returns_chance():
    client = app.test_client()
    register(client, "almaz")
    created = client.post("/api/students", json=STUDENT).get_json()
    r = client.get("/api/students/" + str(created["id"]) + "/predict")
    assert r.status_code == 200
    assert 0 <= r.get_json()["pass_chance"] <= 100
