from api.base_client import BaseApiClient


class TodosClient(BaseApiClient):
    def get_all_todos(self):
        return self.get("/todos")

    def get_todo_by_id(self, todo_id: int):
        return self.get(f"/todos/{todo_id}")