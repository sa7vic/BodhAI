from fastapi.testclient import TestClient
from bodhai_api.main import create_app


def test_analyze_flow_csv(tmp_path, monkeypatch):
    monkeypatch.setenv("BODHAI_DATA_DIR", str(tmp_path))

    client = TestClient(create_app())

    csv = b"product,qty\nA,2\nB,5\nA,3\n"
    up = client.post("/datasets/upload", files={"file": ("sales.csv", csv, "text/csv")})
    assert up.status_code == 200
    dataset_id = up.json()["dataset_id"]

    res = client.post("/analyze", json={"dataset_id": dataset_id, "question": "describe this dataset"})
    assert res.status_code == 200
    body = res.json()
    assert body["dataset_id"] == dataset_id
    assert "plan" in body
    assert "result" in body