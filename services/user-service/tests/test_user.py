def test_create_user(client, capsys):
    response = client.post("/users/")

    assert response.status_code == 200

    body = response.json()

    assert body["id"] == "uuid-dummy"
    assert body["email"] == "user@demo.com"

    # Validamos que el evento se haya "publicado"
    captured = capsys.readouterr()
    assert "users.exchange:user.created" in captured.out

