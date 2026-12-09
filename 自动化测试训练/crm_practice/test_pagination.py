import requests
import allure
from utils.assertions import assert_ok


def test_project_list(crm_base, crm_headers):
    with allure.step("请求"):
        resp = requests.get(
            f"{crm_base}/api/project/list",
            headers=crm_headers,
            params={"scope": "mine", "current": 1, "size": 10},
        )
    req_log = f"GET /api/project/list -> HTTP {resp.status_code}"
    allure.attach(
        req_log,
        name="请求日志",
        attachment_type=allure.attachment_type.TEXT,
    )
    with allure.step("信封校验"):
        data = assert_ok(resp)
    with allure.step("分页规则校验"):
        assert data["current"] == 1
        assert len(data["content"]) <= data["size"]
        assert data["empty"] == (data["total"] == 0)
