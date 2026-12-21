"""Cursor needs a registered public OAuth client for native travel lookups."""

from pathlib import Path

from validation.constants import CANONICAL_ENDPOINT, MCP_SERVER_NAME

from .conftest import read_json


def test_cursor_native_travel_login(repo: Path) -> None:
    manifest = read_json(repo, ".cursor-plugin/plugin.json")
    assert manifest["skills"] == ["./skills/travel-recommendations"]
    assert manifest["mcpServers"] == {
        MCP_SERVER_NAME: {
            "url": CANONICAL_ENDPOINT,
            "auth": {
                "CLIENT_ID": "https://cursor.com/oauth/mcp-client.json",
                "scopes": ["travel:read"],
            },
        }
    }
