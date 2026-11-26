import pytest

from api.todo_api import TodoApi


@pytest.mark.parametrize("todo_id", [1, 2])
def test_get_todo(api_base, todo_id):
    resp = TodoApi(api_base).get_todo(todo_id)
    assert resp.status_code == 200
    assert resp.json()["id"] == todo_id
