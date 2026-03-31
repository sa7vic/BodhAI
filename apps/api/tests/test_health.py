from fastapi.testclient import TestClient
from bodhai_api.main import create_app


def test_health():
    client = TestClient(create_app())
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["ok"] is True