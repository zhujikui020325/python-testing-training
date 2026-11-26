import pytest
import requests
from config_local import BASE_URL, USER_ID


@pytest.fixture
def crm_base():
    return BASE_URL


@pytest.fixture
def crm_headers(crm_base):
    resp = requests.get(
        f"{crm_base}/api/auth/debug/token",
        params={"userId": USER_ID},
    )
    body = resp.json()
    assert body["code"] == 0
    token = body["data"]
    return {"Authorization": f"Bearer {token}"}
