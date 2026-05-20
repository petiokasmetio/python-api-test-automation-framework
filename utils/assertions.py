from requests import Response


def assert_status_code(response: Response, expected_status_code: int) -> None:
    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, "
        f"but got {response.status_code}. Response body: {response.text}"
    )


def assert_response_has_keys(response_json: dict, expected_keys: list[str]) -> None:
    for key in expected_keys:
        assert key in response_json, f"Expected key '{key}' was not found in response: {response_json}"


def assert_non_empty_list(response_json: list) -> None:
    assert isinstance(response_json, list), f"Expected list, but got {type(response_json)}"
    assert len(response_json) > 0, "Expected non-empty list, but response list was empty"