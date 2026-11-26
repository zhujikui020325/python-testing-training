def assert_ok(resp):
    body = resp.json()
    assert resp.status_code == 200, f"HTTP 状态码异常：{resp.status_code}"
    assert body["code"] == 0, (
        f"业务码异常：{body['code']}，message={body.get('message')}"
    )
    assert body["success"] is True, f"success 为假，message={body.get('message')}"
    return body["data"]
