def test_get_all_comments(http, base_url):
    r = http.get(f"{base_url}/comments", params={"_limit": 1}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 1
    required = {"postId", "id", "name", "email", "body"}
    for item in data:
        assert required.issubset(item.keys())

def test_get_comment_by_id(http, base_url):
    r = http.get(f"{base_url}/comments/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("postId", "id", "name", "email", "body"):
        assert key in data
