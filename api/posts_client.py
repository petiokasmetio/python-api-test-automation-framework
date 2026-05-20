from typing import Any

from api.base_client import BaseApiClient


class PostsClient(BaseApiClient):
    def get_all_posts(self):
        return self.get("/posts")

    def get_post_by_id(self, post_id: int):
        return self.get(f"/posts/{post_id}")

    def get_comments_for_post(self, post_id: int):
        return self.get(f"/posts/{post_id}/comments")

    def create_post(self, payload: dict[str, Any]):
        return self.post("/posts", payload)

    def update_post(self, post_id: int, payload: dict[str, Any]):
        return self.put(f"/posts/{post_id}", payload)

    def patch_post(self, post_id: int, payload: dict[str, Any]):
        return self.patch(f"/posts/{post_id}", payload)

    def delete_post(self, post_id: int):
        return self.delete(f"/posts/{post_id}")