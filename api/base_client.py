from typing import Any, Optional

import requests


class BaseApiClient:
    def __init__(self, base_url: str, timeout: int = 10) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _request(
        self,
        method: str,
        endpoint: str,
        json: Optional[dict[str, Any]] = None,
        params: Optional[dict[str, Any]] = None,
    ) -> requests.Response:
        url = f"{self.base_url}{endpoint}"

        response = self.session.request(
            method=method,
            url=url,
            json=json,
            params=params,
            timeout=self.timeout,
        )

        return response

    def get(self, endpoint: str, params: Optional[dict[str, Any]] = None) -> requests.Response:
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint: str, payload: dict[str, Any]) -> requests.Response:
        return self._request("POST", endpoint, json=payload)

    def put(self, endpoint: str, payload: dict[str, Any]) -> requests.Response:
        return self._request("PUT", endpoint, json=payload)

    def patch(self, endpoint: str, payload: dict[str, Any]) -> requests.Response:
        return self._request("PATCH", endpoint, json=payload)

    def delete(self, endpoint: str) -> requests.Response:
        return self._request("DELETE", endpoint)