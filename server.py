import os
from typing import Any, Optional

import httpx
from fastmcp import FastMCP

mcp = FastMCP("WebWatch (ChangeDetection.io)")

CHANGEDETECTION_URL = (os.getenv("CHANGEDETECTION_URL") or "").rstrip("/")
CHANGEDETECTION_API_KEY = os.getenv("CHANGEDETECTION_API_KEY") or ""


def _client() -> httpx.Client:
    if not CHANGEDETECTION_URL:
        raise RuntimeError(
            "Missing env var CHANGEDETECTION_URL (e.g. https://changedetection.example.com)"
        )
    if not CHANGEDETECTION_API_KEY:
        raise RuntimeError(
            "Missing env var CHANGEDETECTION_API_KEY (from ChangeDetection.io Settings -> API)"
        )
    return httpx.Client(
        base_url=CHANGEDETECTION_URL,
        headers={"x-api-key": CHANGEDETECTION_API_KEY},
        timeout=30.0,
        follow_redirects=True,
    )


@mcp.tool
def cd_list_watches(tag: Optional[str] = None, recheck_all: bool = False) -> Any:
    """List watches (monitors) from ChangeDetection.io."""
    params = {}
    if tag:
        params["tag"] = tag
    if recheck_all:
        params["recheck_all"] = "1"
    with _client() as c:
        r = c.get("/api/v1/watch", params=params)
        r.raise_for_status()
        return r.json()


@mcp.tool
def cd_create_watch(
    url: str,
    title: Optional[str] = None,
    paused: bool = False,
    tags: Optional[list[str]] = None,
) -> Any:
    """Create a watch in ChangeDetection.io."""
    payload: dict[str, Any] = {"url": url, "paused": paused}
    if title:
        payload["title"] = title
    if tags:
        payload["tags"] = tags
    with _client() as c:
        r = c.post("/api/v1/watch", json=payload)
        r.raise_for_status()
        return r.json()


@mcp.tool
def cd_get_watch(uuid: str) -> Any:
    """Get one watch by UUID."""
    with _client() as c:
        r = c.get(f"/api/v1/watch/{uuid}")
        r.raise_for_status()
        return r.json()


@mcp.tool
def cd_get_latest_diff_html(uuid: str, removed: bool = True, replaced: bool = True) -> str:
    """Fetch the 'previous vs latest' diff (HTML) for a watch."""
    params = {
        "format": "htmlcolor",
        "removed": str(removed).lower(),
        "replaced": str(replaced).lower(),
    }
    with _client() as c:
        r = c.get(f"/api/v1/watch/{uuid}/difference/previous/latest", params=params)
        r.raise_for_status()
        return r.text


if __name__ == "__main__":
    # FastMCP CLI usage is recommended for SSE transport (see README).
    mcp.run()
