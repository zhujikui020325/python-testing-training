import requests
from utils.assertions import assert_ok


def test_project_list(crm_base, crm_headers):
    resp = requests.get(
        f"{crm_base}/api/project/list",
        headers=crm_headers,
        params={"scope": "mine", "current": 1, "size": 10},
    )
    data = assert_ok(resp)
    assert data["current"] == 1
    assert len(data["content"]) <= data["size"]
    assert data["empty"] == (data["total"] == 0)
