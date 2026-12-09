import datetime
import requests
import allure
from utils.assertions import assert_ok


@allure.title("工作计划天数据缺失日期测试")
def test_workplan_day_missing_date(crm_base, crm_headers):
    resp = requests.get(f"{crm_base}/api/workplan/day", headers=crm_headers)
    body = resp.json()
    assert body["code"] != 0
    assert "date" in body["message"]


@allure.title("工作计划天数据包含日期测试")
def test_workplan_day_with_date(crm_base, crm_headers):
    today = datetime.date.today().isoformat()
    resp = requests.get(
        f"{crm_base}/api/workplan/day",
        headers=crm_headers,
        params={"date": today},
    )
    data = assert_ok(resp)
    assert data is None or isinstance(data, (dict, list))
