from fastapi.testclient import TestClient
from app.main import app
from app.routes import health

def test_health_ok_when_dependencies_are_available(monkeypatch):
    monkeypatch.setattr(health, "check_database", lambda: True)
    monkeypatch.setattr(health, "check_redis", lambda: True)
    response = TestClient(app).get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_health_degraded_when_dependency_is_unavailable(monkeypatch):
    monkeypatch.setattr(health, "check_database", lambda: False)
    monkeypatch.setattr(health, "check_redis", lambda: True)
    response = TestClient(app).get("/api/v1/health")
    assert response.status_code == 503
    assert response.json()["detail"]["status"] == "degraded"
