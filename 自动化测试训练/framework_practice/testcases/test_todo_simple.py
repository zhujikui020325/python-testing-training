from api.todo_api import TodoApi


def test_get_todo(api_base):
    resp = TodoApi(api_base).get_todo(1)
    assert resp.status_code == 200
    assert resp.json()["id"] == 1
