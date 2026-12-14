import json
import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app as api_module


client = TestClient(api_module.app)


def setup_store(monkeypatch, tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    seed = {
        "states": [{"n": "Test State", "ror": 100, "vil": 10, "clr": 8, "lat": 1, "lon": 2}],
        "resources": [],
    }
    (data_dir / "seed.json").write_text(json.dumps(seed), encoding="utf-8")
    monkeypatch.setattr(api_module, "DATA", data_dir)
    monkeypatch.setattr(api_module, "STORE", data_dir / "store.json")


def test_data_endpoint_returns_seed(monkeypatch, tmp_path):
    setup_store(monkeypatch, tmp_path)
    response = client.get("/api/data")
    assert response.status_code == 200
    assert response.json()["states"][0]["n"] == "Test State"


def test_resource_creation_and_validation(monkeypatch, tmp_path):
    setup_store(monkeypatch, tmp_path)
    created = client.post("/api/resources", json={
        "title": "A useful research source",
        "type": "Research Paper",
        "year": 2024,
        "description": "Test description",
    })
    assert created.status_code == 200
    assert created.json()["status"] == "Pending"

    invalid = client.post("/api/resources", json={"title": "no"})
    assert invalid.status_code == 400


def test_approval_is_disabled_without_admin_key(monkeypatch, tmp_path):
    setup_store(monkeypatch, tmp_path)
    monkeypatch.setattr(api_module, "ADMIN", "")
    response = client.post("/api/resources/example/approve")
    assert response.status_code == 503


def test_csv_import_updates_existing_state(monkeypatch, tmp_path):
    setup_store(monkeypatch, tmp_path)
    response = client.post(
        "/api/import",
        files={"file": ("states.csv", b"state,total_ror,total_villages,clr_villages\nTest State,120,10,9", "text/csv")},
    )
    assert response.status_code == 200
    assert response.json()["updated"] == 1
    assert client.get("/api/data").json()["states"][0]["clr"] == 9
