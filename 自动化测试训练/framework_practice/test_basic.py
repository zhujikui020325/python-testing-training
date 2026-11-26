import requests


def test_get_posts(api_base):
    resp = requests.get(f"{api_base}/posts")
    assert resp.status_code == 200
