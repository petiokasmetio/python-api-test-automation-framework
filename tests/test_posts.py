import pytest

from utils.assertions import assert_non_empty_list, assert_response_has_keys, assert_status_code
from utils.schema_validator import validate_json_schema


@pytest.mark.posts
@pytest.mark.smoke
def test_get_all_posts_returns_200_and_non_empty_list(posts_client):
    response = posts_client.get_all_posts()

    assert_status_code(response, 200)
    response_json = response.json()
    assert_non_empty_list(response_json)


@pytest.mark.posts
@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_post_by_id_returns_expected_post(posts_client, post_id):
    response = posts_client.get_post_by_id(post_id)

    assert_status_code(response, 200)
    response_json = response.json()

    assert_response_has_keys(response_json, ["userId", "id", "title", "body"])
    assert response_json["id"] == post_id
    validate_json_schema(response_json, "post_schema.json")


@pytest.mark.posts
def test_get_comments_for_post_returns_comments_linked_to_post(posts_client):
    post_id = 1
    response = posts_client.get_comments_for_post(post_id)

    assert_status_code(response, 200)
    response_json = response.json()

    assert_non_empty_list(response_json)
    assert all(comment["postId"] == post_id for comment in response_json)


@pytest.mark.posts
def test_create_post_returns_201(posts_client, sample_post_payload):
    response = posts_client.create_post(sample_post_payload)

    assert_status_code(response, 201)
    response_json = response.json()

    assert_response_has_keys(response_json, ["title", "body", "userId", "id"])
    assert response_json["title"] == sample_post_payload["title"]
    assert response_json["body"] == sample_post_payload["body"]
    assert response_json["userId"] == sample_post_payload["userId"]


@pytest.mark.posts
def test_update_post_returns_200(posts_client, updated_post_payload):
    response = posts_client.update_post(post_id=1, payload=updated_post_payload)

    assert_status_code(response, 200)
    response_json = response.json()

    assert response_json["id"] == 1
    assert response_json["title"] == updated_post_payload["title"]


@pytest.mark.posts
def test_patch_post_returns_200(posts_client):
    payload = {
        "title": "Partially updated title"
    }

    response = posts_client.patch_post(post_id=1, payload=payload)

    assert_status_code(response, 200)
    response_json = response.json()

    assert response_json["title"] == payload["title"]


@pytest.mark.posts
def test_delete_post_returns_200(posts_client):
    response = posts_client.delete_post(post_id=1)

    assert_status_code(response, 200)