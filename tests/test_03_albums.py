def test_get_all_albums(http, base_url):
    r = http.get(f"{base_url}/albums", params={"_limit": 1}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 1
    required = {"userId", "id", "title"}
    for item in data:
        assert required.issubset(item.keys())

def test_get_album_by_id(http, base_url):
    r = http.get(f"{base_url}/albums/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("userId", "id", "title"):
        assert key in data
