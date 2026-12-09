import requests
import allure
from utils.assertions import assert_ok
from utils.allure_helpers import attach_summary


@allure.feature("用户中心")
@allure.story("登录")
@allure.title("获取当前登录用户信息")
@allure.severity(allure.severity_level.CRITICAL)
def test_auth_me(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/auth/me", headers=crm_headers)
    data = assert_ok(resp)
    assert data is not None
    assert data["id"] is not None
    assert isinstance(data["id"], str)
    assert data["username"] is not None
    assert isinstance(data["username"], str)
    assert data["deptId"] is not None
    attach_summary(data, name="响应摘要")
    allure.attach(
        "\n".join(sorted(data.keys())),
        name="字段名清单",
        attachment_type=allure.attachment_type.TEXT,
    )
    header = "字段名,类型名"
    rows = (
        header
        + "\n"
        + "\n".join(f"{k},{type(v).__name__}" for k, v in sorted(data.items()))
    )
    allure.attach(
        rows,
        name="字段档案",
        attachment_type=allure.attachment_type.CSV,
    )


@allure.feature("系统管理")
@allure.story("菜单管理")
@allure.title("获取系统菜单树")
@allure.severity(allure.severity_level.NORMAL)
def test_system_menus_tree(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/system/menus/tree", headers=crm_headers)
    data = assert_ok(resp)
    assert isinstance(data, list)
    if data:
        first = data[0]
        for field in ("id", "name", "parentId"):
            assert field in first
    attach_summary(data)
    allure.attach(
        "\n".join(sorted(data[0].keys()) if data else []),
        name="首条字段名清单",
        attachment_type=allure.attachment_type.TEXT,
    )
