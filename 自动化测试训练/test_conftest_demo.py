import requests


def test_get_posts(api_base):
    resp = requests.get(f"{api_base}/todos/2")
    assert resp.status_code == 200
    assert resp.json()["id"] == 2
