# pytest -vv -s

import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def http():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json; charset=UTF-8"})
    return s

def assert_has_keys(obj, keys: set):
    missing = keys - set(obj.keys())
    assert not missing, f"Нет полей: {missing}"
