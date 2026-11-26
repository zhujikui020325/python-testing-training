import requests
from utils.assertions import assert_ok


def test_auth_me(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/auth/me", headers=crm_headers)
    data = assert_ok(resp)
    assert data is not None
    assert data["id"] is not None
    assert isinstance(data["id"], str)
    assert data["username"] is not None
    assert isinstance(data["username"], str)
    assert data["deptId"] is not None


def test_system_menus_tree(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/system/menus/tree", headers=crm_headers)
    data = assert_ok(resp)
    assert isinstance(data, list)
    if data:
        first = data[0]
        for field in ("id", "name", "parentId"):
            assert field in first
