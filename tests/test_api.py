from fastapi.testclient import TestClient

from main import app


def test_health_endpoint() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["plugins_loaded"] >= 2


def test_list_and_get_plugins() -> None:
    with TestClient(app) as client:
        list_resp = client.get("/plugins")
        assert list_resp.status_code == 200
        ids = {item["id"] for item in list_resp.json()}
        assert {"radicador_fomag", "csv_summary"}.issubset(ids)

        detail_resp = client.get("/plugins/csv_summary")
        assert detail_resp.status_code == 200
        assert detail_resp.json()["category"] == "Data"

        missing_resp = client.get("/plugins/unknown")
        assert missing_resp.status_code == 404


def test_execute_csv_summary_plugin() -> None:
    with TestClient(app) as client:
        response = client.post(
            "/plugins/csv_summary/execute",
            json={"inputs": {"csv_text": "id,name,email\n1,Ana,ana@example.com\n2,Luis,\n"}},
        )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["plugin_id"] == "csv_summary"
    assert data["metadata"]["rows"] == 2
    assert data["metadata"]["missing_values"]["email"] == 1
    assert data["execution_id"]


def test_execute_unknown_plugin_returns_404() -> None:
    with TestClient(app) as client:
        response = client.post("/plugins/does_not_exist/execute", json={"inputs": {}})
    assert response.status_code == 404
