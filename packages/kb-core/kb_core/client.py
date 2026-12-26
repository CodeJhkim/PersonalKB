"""Client shared by the local CLI and MCP server."""

import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def request(base_url: str, route: str, payload: dict | None = None) -> dict:
    endpoint = urlsplit(base_url)
    if (
        endpoint.scheme != "http" or endpoint.hostname != "127.0.0.1"
        or endpoint.username or endpoint.password
        or endpoint.path not in ("", "/") or endpoint.query or endpoint.fragment
    ):
        raise ValueError("KB API URL must be http://127.0.0.1 with an optional port")
    body = None if payload is None else json.dumps(payload, ensure_ascii=False).encode()
    query = Request(base_url.rstrip("/") + route, data=body, headers={"Content-Type": "application/json"})
    try:
        with urlopen(query, timeout=10) as response:
            return json.load(response)
    except HTTPError as error:
        details = json.load(error)
        raise ValueError(details.get("error", "KB API request failed")) from error
    except (URLError, TimeoutError) as error:
        raise ValueError(f"KB API is unavailable at {base_url}") from error
