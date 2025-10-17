def test_get_all_todos(http, base_url):
    r = http.get(f"{base_url}/todos", params={"_limit": 1}, timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) >= 1
    required = {"userId", "id", "title", "completed"}
    for item in data:
        assert required.issubset(item.keys())

def test_get_todo_by_id(http, base_url):
    r = http.get(f"{base_url}/todos/1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 1
    for key in ("userId", "id", "title", "completed"):
        assert key in data
