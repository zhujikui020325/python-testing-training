import requests


class TodoApi:
    def __init__(self, base):
        self.base = base

    def get_todo(self, todo_id):
        return requests.get(f"{self.base}/todos/{todo_id}")
