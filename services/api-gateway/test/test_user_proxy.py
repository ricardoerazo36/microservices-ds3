from unittest.mock import patch


def test_users_health_proxy(client):
    with patch("app.clients.user_client.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {"status": "ok"}

        response = client.get("/users/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
