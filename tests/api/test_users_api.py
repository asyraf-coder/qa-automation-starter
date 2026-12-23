import pytest
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

BASE_URL = "https://jsonplaceholder.typicode.com"


def _api_session() -> requests.Session:
    """Create a requests session that retries only on transient 502/503/504 gateway errors."""
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[502, 503, 504],
        allowed_methods=["GET", "POST", "PUT", "DELETE"],
    )
    adapter = HTTPAdapter(max_retries=retry)
    session = requests.Session()
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


api = _api_session()


@pytest.mark.api
@pytest.mark.smoke
def test_get_users_returns_200_and_valid_schema():
    resp = api.get(f"{BASE_URL}/users", timeout=15)
    assert resp.status_code == 200

    users = resp.json()
    assert isinstance(users, list)
    assert len(users) > 0

    first_user = users[0]
    for field in ("id", "name", "username", "email"):
        assert field in first_user, f"Missing expected field: {field}"


@pytest.mark.api
def test_get_missing_user_returns_404():
    resp = api.get(f"{BASE_URL}/users/999999", timeout=15)
    assert resp.status_code == 404


@pytest.mark.api
def test_create_post_returns_201():
    payload = {"title": "QA Automation", "body": "Testing POST request", "userId": 1}
    resp = api.post("https://dummyjson.com/posts/add", json=payload, timeout=15)
    assert resp.status_code == 201

    created = resp.json()
    assert created["title"] == payload["title"]
    assert created["userId"] == payload["userId"]
    assert "id" in created


@pytest.mark.api
def test_update_post_returns_200():
    payload = {"title": "Updated QA Title"}
    resp = api.put("https://dummyjson.com/posts/1", json=payload, timeout=15)
    assert resp.status_code == 200

    updated = resp.json()
    assert updated["id"] == 1
    assert updated["title"] == payload["title"]


@pytest.mark.api
def test_delete_post_returns_200():
    resp = api.delete("https://dummyjson.com/posts/1", timeout=15)
    assert resp.status_code == 200

    deleted = resp.json()
    assert deleted["id"] == 1
    assert deleted["isDeleted"] is True
