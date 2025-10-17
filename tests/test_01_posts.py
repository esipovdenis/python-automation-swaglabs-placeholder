def test_get_all_posts(http, base_url):
    response = http.get(f"{base_url}/posts", params={"_limit": 1}, timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    required_fields = {"userId", "id", "title", "body"}
    for post in data:
        assert required_fields.issubset(post.keys())


def test_get_post_by_id(http, base_url):
    r = http.get(f"{base_url}/posts/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("userId", "id", "title", "body"):
        assert key in data


def test_create_post(http, base_url):
    payload = {"title": "foo", "body": "bar", "userId": 1}
    r = http.post(f"{base_url}/posts", json=payload, timeout=10)
    assert r.status_code == 201
    data = r.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data


def test_update_post_put(http, base_url):
    payload = {"id": 1, "title": "new", "body": "updated", "userId": 1}
    r = http.put(f"{base_url}/posts/1", json=payload, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data == payload


def test_update_post_patch(http, base_url):
    patch = {"title": "patched title"}
    r = http.patch(f"{base_url}/posts/1", json=patch, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["title"] == "patched title"


def test_delete_post(http, base_url):
    r = http.delete(f"{base_url}/posts/1", timeout=10)
    assert r.status_code in (200, 204)
