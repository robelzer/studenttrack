import os
import tempfile
import unittest
 
import joblib
from django.test import TestCase
from rest_framework.test import APIClient
 
import mlcore
 
STUDENT = {"name": "Abel", "hours": 10, "attendance": 90, "previous": 70}
 
 
def logged_in_client(username="sara"):
    client = APIClient()
    response = client.post(
        "/api/register",
        {"username": username, "password": "secret1"}, format="json")
    assert response.status_code == 201
    return client
 
 
class StudentApiTests(TestCase):
    def test_register_and_add_student(self):
        client = logged_in_client()
        r = client.post("/api/students", STUDENT, format="json")
        self.assertEqual(r.status_code, 201)
        r = client.get("/api/students")
        self.assertEqual(r.json()[0]["name"], "Abel")
 
    def test_students_require_login(self):
        r = APIClient().get("/api/students")
        self.assertIn(r.status_code, (401, 403))
 
    def test_invalid_student_rejected(self):
        client = logged_in_client()
        bad = dict(STUDENT, attendance=150)
        r = client.post("/api/students", bad, format="json")
        self.assertEqual(r.status_code, 400)
 
    def test_other_user_cannot_see_student(self):
        owner = logged_in_client("sara")
        created = owner.post("/api/students", STUDENT, format="json").json()
        stranger = logged_in_client("kebede")
        r = stranger.get("/api/students/" + str(created["id"]))
        self.assertEqual(r.status_code, 404)
 
    @unittest.skipIf(mlcore.load_model() is None,
                     "run: python manage.py train_model")
    def test_prediction_returns_chance(self):
        client = logged_in_client()
        created = client.post("/api/students", STUDENT, format="json").json()
        r = client.get("/api/students/" + str(created["id"]) + "/predict")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(0 <= r.json()["pass_chance"] <= 100)
 
 
class MlCoreTests(TestCase):
    def test_train_and_rank(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "model.pkl")
            accuracy = mlcore.train_and_save(path)
            self.assertGreater(accuracy, 0.7)
            model = joblib.load(path)
            strong = model.predict_proba([[25, 95, 90]])[0][1]
            weak = model.predict_proba([[1, 45, 25]])[0][1]
            self.assertGreater(strong, weak)
