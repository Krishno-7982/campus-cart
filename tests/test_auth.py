from tests.test_listings import LISTING, auth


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

    
def test_phone_hidden_from_anonymous(client, make_user_token):
    token = make_user_token()
    created = client.post("/listings/", json=LISTING, headers=auth(token))
    listing_id = created.json()["id"]

    anonymous = client.get(f"/listings/{listing_id}")
    assert anonymous.json()["seller"]["phone"] is None

    logged_in = client.get(f"/listings/{listing_id}", headers=auth(token))
    assert logged_in.json()["seller"]["phone"] == "9876543210"


def test_register_rejects_other_domains(client, monkeypatch):
    from app.config import settings
    monkeypatch.setattr(settings, "ALLOWED_EMAIL_DOMAIN", "college.edu")

    bad = client.post("/user/register", json={
        "name": "Test User", "email": "a@gmail.com", "password": "password123"})
    assert bad.status_code == 400

    good = client.post("/user/register", json={
        "name": "Test User", "email": "a@college.edu", "password": "password123"})
    assert good.status_code == 201


def test_email_is_case_insensitive(client):
    client.post("/user/register", json={
        "name": "Test User", "email": "Test@Example.com", "password": "password123"})

    duplicate = client.post("/user/register", json={
        "name": "Test User", "email": "test@example.com", "password": "password123"})
    assert duplicate.status_code == 409

    login = client.post("/user/login", json={
        "email": "TEST@example.com", "password": "password123"})
    assert login.status_code == 200


