def test_get_all_photos(http, base_url):
    r = http.get(f"{base_url}/photos", params={"_limit": 1}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 1
    required = {"albumId", "id", "title", "url", "thumbnailUrl"}
    for item in data:
        assert required.issubset(item.keys())

def test_get_photo_by_id(http, base_url):
    r = http.get(f"{base_url}/photos/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("albumId", "id", "title", "url", "thumbnailUrl"):
        assert key in data
