"""MCP tools for writing project knowledge through the personalKB API."""

import os
from urllib.parse import quote

from mcp.server.fastmcp import FastMCP

from kb_core.client import request

server = FastMCP("personal-kb")
api_url = os.getenv("PKB_API_URL", "http://127.0.0.1:8765")


@server.tool()
def get_project(project_id: str) -> dict:
    """Find project notes by stable project ID and obtain their current revision."""
    return request(api_url, f"/v1/projects/{quote(project_id, safe='')}")


@server.tool()
def save_tip(
    project_id: str, key: str, title: str, problem: str, solution: str,
    source: str, conditions: str | None = None,
) -> dict:
    """Save a tip draft. Reuse the same key within a project for retries."""
    return request(api_url, "/v1/tips", locals())


@server.tool()
def upsert_project(
    project_id: str, request_id: str, title: str, purpose: str, implemented: str,
    source: str, base_revision: str | None, stack: str | None = None,
) -> dict:
    """Save a project snapshot for review. Use get_project's revision and reuse request_id on retries."""
    return request(api_url, "/v1/projects", locals())


if __name__ == "__main__":
    server.run(transport="stdio")
