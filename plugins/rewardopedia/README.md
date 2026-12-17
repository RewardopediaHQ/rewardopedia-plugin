# Rewardopedia Plugin for Claude

Source-backed US credit card and travel intelligence powered by the Rewardopedia MCP server (`https://mcp.rewardopedia.com/mcp`).

> **Disclaimer:** Rewardopedia provides informational comparisons and analysis only and does not provide professional financial, credit, tax, or legal advice. Always verify current issuer terms, rates, and fees directly with the card issuer or travel provider before applying or booking.

## Included Skills

- **`card-recommendations`** — Search, inspect, and compare US credit cards, and build qualitative shortlists using optional user-shared context you can inspect, correct, or delete.
- **`travel-recommendations`** — Explore published destination facts (season windows, visa rules, Cost Index summaries) and search or deterministically score verified hotel signals for a trip.

## Remote MCP Server & OAuth

This plugin connects to `https://mcp.rewardopedia.com/mcp` over HTTPS with OAuth 2.1 (`cards:read`, `context:read`, `context:write`, `travel:read`). No static API keys or credentials are stored in the plugin.

## Privacy & Terms

- [Privacy Policy](https://www.rewardopedia.com/policy)
- [Terms of Service](https://www.rewardopedia.com/terms)
- [Rewardopedia](https://www.rewardopedia.com)

Deletion of saved context from Rewardopedia is immediate; provider backup copies roll off automatically within about 8 days. For retention or account deletion questions, contact `info@rewardopedia.com`.
