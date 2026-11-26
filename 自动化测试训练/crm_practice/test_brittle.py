import requests

from utils.assertions import assert_ok


def test_project_list_rules(crm_base, crm_headers):
    resp = requests.get(
        f"{crm_base}/api/project/list",
        params={"scope": "mine", "current": 1, "size": 10},
        headers=crm_headers,
    )
    data = assert_ok(resp)
    assert data["current"] == 1
    assert len(data["content"]) <= data["size"]
    assert data["empty"] == (data["total"] == 0)


# # 错误 ①（自相矛盾）：这两条永远不可能同时成立。
# 真有 10 条数据，total 至少是 10，不可能为 0；total == 0 时 content 必然为空，len 必然不是 10。所以这个测试无论数据怎样都是红的——它不是「失败测试」，是逻辑上不可满足的测试。

# 错误 ②（更根本）：断的是「今天的数据」，不是「接口的规则」。
# len(content) == 10 的含义是「此刻这个账号恰好有 10 个项目」。数据一变就误报。你现在的 len(content) == total == 0 犯的是同一个错——它断言「此刻恰好有 0 个项目」。明天这个账号建一个项目，测试就红，可接口一点毛病没有
