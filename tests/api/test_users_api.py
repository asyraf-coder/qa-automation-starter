import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.mark.api
@pytest.mark.smoke
def test_get_users_returns_200_and_valid_schema():
    resp = requests.get(f"{BASE_URL}/users", timeout=15)
    assert resp.status_code == 200

    users = resp.json()
    assert isinstance(users, list)
    assert len(users) > 0

    first_user = users[0]
    for field in ("id", "name", "username", "email"):
        assert field in first_user, f"Missing expected field: {field}"


@pytest.mark.api
def test_get_missing_user_returns_404():
    resp = requests.get(f"{BASE_URL}/users/999999", timeout=15)
    assert resp.status_code == 404


@pytest.mark.api
def test_create_post_returns_201():
    payload = {"title": "QA Automation", "body": "Testing POST request", "userId": 1}
    resp = requests.post(f"{BASE_URL}/posts", json=payload, timeout=15)
    assert resp.status_code == 201

    created = resp.json()
    assert created["title"] == payload["title"]
    assert created["userId"] == payload["userId"]
    assert "id" in created
