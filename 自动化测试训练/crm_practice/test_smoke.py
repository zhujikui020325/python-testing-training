import requests

from utils.assertions import assert_ok


def test_auth_me(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/auth/me", headers=crm_headers)
    assert_ok(resp)


def test_system_menus_tree(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/system/menus/tree", headers=crm_headers)
    assert_ok(resp)


def test_region_level(crm_base, crm_headers):
    resp = requests.get(
        f"{crm_base}/api/rule/region/level",
        headers=crm_headers,
        params={"level": "1"},
    )
    assert_ok(resp)
