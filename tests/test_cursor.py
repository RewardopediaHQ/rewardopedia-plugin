"""Cursor needs a registered public OAuth client for native travel lookups."""

from pathlib import Path

from validation.constants import CANONICAL_ENDPOINT, MCP_SERVER_NAME

from .conftest import read_json


def test_cursor_native_travel_login(repo: Path) -> None:
    manifest = read_json(repo, ".cursor-plugin/plugin.json")
    assert manifest["skills"] == ["./.cursor-plugin/skills"]
    assert manifest["mcpServers"] == {
        MCP_SERVER_NAME: {
            "url": CANONICAL_ENDPOINT,
            "auth": {
                "CLIENT_ID": "https://cursor.com/oauth/mcp-client.json",
                "scopes": ["travel:read"],
            },
        }
    }


def test_cursor_skill_only_calls_travel_tools(repo: Path) -> None:
    manifest = read_json(repo, ".cursor-plugin/plugin.json")
    skill = repo / manifest["skills"][0] / "travel-recommendations" / "SKILL.md"
    instructions = skill.read_text(encoding="utf-8")
    assert set(instructions.split("`")[1::2]) == {
        "list_destinations",
        "get_destination_detail",
        "get_destination_places",
        "search_hotel_signals",
        "get_hotel_signals",
        "score_hotel_signals",
        "list_hotel_programs",
        "get_hotel_program_detail",
        "get_program_transfer_partners",
        "get_trip_card_paths",
    }
    assert "card-recommendations" not in instructions
