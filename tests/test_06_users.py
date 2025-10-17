def test_get_all_users(http, base_url):
    r = http.get(f"{base_url}/users", params={"_limit": 1}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 1
    required = {"id", "name", "username", "email", "address", "phone", "website", "company"}
    for item in data:
        assert required.issubset(item.keys())

def test_get_user_by_id(http, base_url):
    r = http.get(f"{base_url}/users/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("id", "name", "username", "email", "address", "phone", "website", "company"):
        assert key in data

def test_not_found_by_id(http, base_url):
    r = http.get(f"{base_url}/posts/999999", timeout=10)
    assert r.status_code in (200, 404)
    if r.status_code == 200:
        assert r.json() in ({}, [])
