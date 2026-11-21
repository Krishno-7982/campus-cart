LISTING = {
    "title": "Desk Lamp",
    "description": "Works fine",
    "price": 300,
    "category_id": 1,
    "condition": "good",
}


def auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_create_listing_requires_login(client):
    response = client.post("/listings/", json=LISTING)
    assert response.status_code in (401, 403)


def test_create_listing_success(client, make_user_token):
    token = make_user_token()
    response = client.post("/listings/", json=LISTING, headers=auth(token))
    assert response.status_code == 201
    assert response.json()["title"] == "Desk Lamp"