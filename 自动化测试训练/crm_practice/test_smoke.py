import pytest
import requests
import allure
import json
from utils.assertions import assert_ok


@allure.title("接口冒烟：{path}")
@pytest.mark.parametrize(
    "path,params",
    [
        ("/api/auth/me", None),
        ("/api/system/menus/tree", None),
        ("/api/rule/region/level", {"level": "1"}),
    ],
)
def test_endpoints_envelope(crm_base, crm_headers, path, params):
    resp = requests.get(f"{crm_base}{path}", headers=crm_headers, params=params)
    assert_ok(resp)
    summary = {"path": path, "params": params}
    allure.attach(
        json.dumps(summary, ensure_ascii=False),
        name="响应摘要",
        attachment_type=allure.attachment_type.JSON,
    )
