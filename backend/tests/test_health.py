from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

import app.main as main

client = TestClient(main.app)


class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def execute(self, statement):
        return None


class HealthyEngine:
    def connect(self):
        return FakeConnection()


class DownEngine:
    def connect(self):
        raise OperationalError("SELECT 1", {}, Exception("database is down"))


def test_health_returns_200_when_database_is_up(monkeypatch):
    monkeypatch.setattr(main, "engine", HealthyEngine())

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}


def test_health_returns_503_when_database_is_down(monkeypatch):
    monkeypatch.setattr(main, "engine", DownEngine())

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "down"}
