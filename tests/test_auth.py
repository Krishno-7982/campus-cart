USER = {
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123",
}


def test_register_success(client):
    response = client.post("/user/register", json=USER)
    assert response.status_code == 201
    assert response.json()["email"] == USER["email"]
    assert "password" not in response.json()
    assert "hashed_password" not in response.json()


def test_register_duplicate_email(client):
    first = client.post("/user/register", json=USER)
    assert first.status_code == 201

    second = client.post("/user/register", json=USER)
    assert second.status_code == 409


def test_login_success(client):
    client.post("/user/register", json=USER)

    response = client.post("/user/login", json={
        "email": USER["email"],
        "password": USER["password"],
    })
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post("/user/register", json=USER)

    response = client.post("/user/login", json={
        "email": USER["email"],
        "password": "wrong-password",
    })
    assert response.status_code == 401