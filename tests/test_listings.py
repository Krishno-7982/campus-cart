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


def test_unverified_user_cannot_post(client):
    client.post("/user/register", json={
        "name": "New User",
        "email": "new@example.com",
        "password": "password123",
    })
    login = client.post("/user/login", json={
        "email": "new@example.com",
        "password": "password123",
    })
    token = login.json()["access_token"]

    response = client.post("/listings/", json=LISTING, headers=auth(token))
    assert response.status_code == 403


def test_browse_hides_sold_listings(client, make_user_token):
    token = make_user_token()

    created = client.post("/listings/", json=LISTING, headers=auth(token))
    listing_id = created.json()["id"]

    sold = client.patch(f"/listings/{listing_id}/sold", headers=auth(token))
    assert sold.status_code == 200

    browse = client.get("/listings/")
    ids = [item["id"] for item in browse.json()]
    assert listing_id not in ids

def test_other_user_cannot_edit(client, make_user_token):
    token_a = make_user_token("a@example.com")
    token_b = make_user_token("b@example.com")

    created = client.post("/listings/", json=LISTING, headers=auth(token_a))
    listing_id = created.json()["id"]

    response = client.patch(
        f"/listings/{listing_id}",
        json={"price": 1},
        headers=auth(token_b),
    )
    assert response.status_code == 403

def test_other_user_cannot_delete(client, make_user_token):
    token_a = make_user_token("a@example.com")
    token_b = make_user_token("b@example.com")

    created = client.post("/listings/", json=LISTING, headers=auth(token_a))
    listing_id = created.json()["id"]

    response = client.delete(f"/listings/{listing_id}", headers=auth(token_b))
    assert response.status_code == 403

    still_there = client.get(f"/listings/{listing_id}")
    assert still_there.status_code == 200


def test_report_rules(client, make_user_token):
    token_a = make_user_token("a@example.com")
    token_b = make_user_token("b@example.com")

    created = client.post("/listings/", json=LISTING, headers=auth(token_a))
    listing_id = created.json()["id"]

    own = client.post(f"/listings/{listing_id}/report",
                      json={"reason": "testing"}, headers=auth(token_a))
    assert own.status_code == 400

    first = client.post(f"/listings/{listing_id}/report",
                        json={"reason": "looks like a scam"}, headers=auth(token_b))
    assert first.status_code == 201

    second = client.post(f"/listings/{listing_id}/report",
                         json={"reason": "looks like a scam"}, headers=auth(token_b))
    assert second.status_code == 409