import pytest

from api.posts_client import PostsClient
from api.todos_client import TodosClient
from api.users_client import UsersClient
from config.settings import settings


@pytest.fixture(scope="session")
def posts_client() -> PostsClient:
    return PostsClient(base_url=settings.base_url, timeout=settings.timeout)


@pytest.fixture(scope="session")
def users_client() -> UsersClient:
    return UsersClient(base_url=settings.base_url, timeout=settings.timeout)


@pytest.fixture(scope="session")
def todos_client() -> TodosClient:
    return TodosClient(base_url=settings.base_url, timeout=settings.timeout)


@pytest.fixture
def sample_post_payload() -> dict:
    return {
        "title": "API automation test post",
        "body": "This is a synthetic test payload created by the automation framework.",
        "userId": 1
    }


@pytest.fixture
def updated_post_payload() -> dict:
    return {
        "id": 1,
        "title": "Updated API automation test post",
        "body": "This payload is used for PUT update validation.",
        "userId": 1
    }