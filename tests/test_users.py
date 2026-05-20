import re

import pytest

from utils.assertions import assert_non_empty_list, assert_response_has_keys, assert_status_code
from utils.schema_validator import validate_json_schema


@pytest.mark.users
@pytest.mark.smoke
def test_get_all_users_returns_200_and_non_empty_list(users_client):
    response = users_client.get_all_users()

    assert_status_code(response, 200)
    response_json = response.json()

    assert_non_empty_list(response_json)


@pytest.mark.users
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_by_id_returns_expected_user(users_client, user_id):
    response = users_client.get_user_by_id(user_id)

    assert_status_code(response, 200)
    response_json = response.json()

    assert_response_has_keys(response_json, ["id", "name", "username", "email"])
    assert response_json["id"] == user_id
    validate_json_schema(response_json, "user_schema.json")


@pytest.mark.users
def test_user_email_has_valid_format(users_client):
    response = users_client.get_user_by_id(1)

    assert_status_code(response, 200)
    email = response.json()["email"]

    assert re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email), f"Invalid email format: {email}"