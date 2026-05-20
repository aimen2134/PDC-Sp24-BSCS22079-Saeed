from fastapi.testclient import TestClient
from main import app, STUDENT_ID

client = TestClient(app)


def test_home_has_student_header():
    response = client.get("/")
    assert response.status_code == 200
    assert response.headers["X-Student-ID"] == STUDENT_ID


def test_llm_failure_returns_fallback():
    response = client.post("/ask-ai?prompt=hello")

    assert response.status_code == 503
    assert response.headers["X-Student-ID"] == STUDENT_ID
    assert response.json()["status"] == "fallback"