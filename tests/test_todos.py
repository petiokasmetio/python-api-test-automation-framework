import pytest

from utils.assertions import assert_non_empty_list, assert_response_has_keys, assert_status_code
from utils.schema_validator import validate_json_schema


@pytest.mark.todos
@pytest.mark.smoke
def test_get_all_todos_returns_200_and_non_empty_list(todos_client):
    response = todos_client.get_all_todos()

    assert_status_code(response, 200)
    response_json = response.json()

    assert_non_empty_list(response_json)


@pytest.mark.todos
@pytest.mark.parametrize("todo_id", [1, 2, 3])
def test_get_todo_by_id_returns_expected_todo(todos_client, todo_id):
    response = todos_client.get_todo_by_id(todo_id)

    assert_status_code(response, 200)
    response_json = response.json()

    assert_response_has_keys(response_json, ["userId", "id", "title", "completed"])
    assert response_json["id"] == todo_id
    validate_json_schema(response_json, "todo_schema.json")


@pytest.mark.todos
def test_todo_completed_field_is_boolean(todos_client):
    response = todos_client.get_todo_by_id(1)

    assert_status_code(response, 200)
    response_json = response.json()

    assert isinstance(response_json["completed"], bool)