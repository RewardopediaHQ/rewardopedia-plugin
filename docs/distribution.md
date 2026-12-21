# Distribution packet

The Claude desktop custom connector passed functional checks. See the
[compatibility table](compatibility.md) for the exact surface. Publishing the
package on GitHub does not establish a marketplace listing or installation.

## Shared package

- Name / publisher: Rewardopedia.
- Public source: https://github.com/RewardopediaHQ/rewardopedia-plugin
- Use the `v0.1.0` release archives and verify them against the accompanying
  `SHA256SUMS` before submission.
- Product: https://www.rewardopedia.com
- Support: https://www.rewardopedia.com/contact
- Privacy: https://www.rewardopedia.com/policy
- Terms: https://www.rewardopedia.com/terms
- Remote MCP: `https://mcp.rewardopedia.com/mcp` (HTTP transport, OAuth).
- The package covers US card comparisons, qualitative matching, optional
  saved context, destination facts and hotel signals in en-US and es-US.
  It cannot book travel, guarantee approval or execute financial transactions.
- Assets and review cases: `plugin.json`, `assets/rewardopedia-icon.png`.
- Qualification: [compatibility](compatibility.md), `release-readiness.json`.
- Example: search for dining cards, compare returned canonical identities, then
  request a Spanish US shortlist. Preserve the returned sources, dates,
  conditions and relevant Rewardopedia page links. Synthetic response examples
  live in `examples/`; they are not production acceptance evidence.

## Target packets and remaining prerequisites

| Target | Official route | Remaining prerequisite |
| --- | --- | --- |
| ChatGPT / Codex | [OpenAI submission](https://developers.openai.com/plugins/deploy/submission) | Qualify each surface's OAuth/install/tool flow; attach a real demo recording and provide reviewer access only through the secure dashboard. ZIP contains five positive and three negative review plans, not completed results. |
| Claude / Claude Code | [Claude submission portal](https://claude.com/resources/articles/build-plugins-for-claude) | Separate web connector and Code plugin OAuth/functional evidence. Validate the bundled marketplace and install the exact release. |
| Cursor | [Portable plugin reference](https://cursor.com/docs/reference/plugins) | Validate the portable manifest, OAuth prerequisites and a fresh IDE installation before marketplace submission. |
| Grok web | [Custom connectors](https://docs.x.ai/grok/connectors) | Verify account tier, registration and real tool flow; no public catalog route is claimed. |
| Grok Build | [Plugins and marketplace sources](https://docs.x.ai/build/features/skills-plugins-marketplaces) | Qualify source installation and OAuth separately from any central catalog placement. |
| Perplexity | [Remote MCP guidance](https://www.perplexity.ai/help-center/en/articles/11502712-local-and-remote-mcps-for-perplexity) | Verify supported account/surface and public OAuth registration; client values are still pending. |
| Official MCP Registry | [Publisher guide](https://modelcontextprotocol.io/registry/quickstart) | Verify namespace/domain ownership and current remote-server schema. Prepare versioned metadata against the qualified HTTPS endpoint; validate with the current publisher before authorized publication. |
| Glama | [Server directory](https://glama.ai/mcp/servers) | Verify the current listing/claim route and remote OAuth install support before filing the packet. |

Smithery is not a target: its publish route, accounts and CLI shut down on
2026-10-31 ([notice](https://smithery.ai/future)), and the remaining registry
is curated, with no self-serve listing. Re-evaluate only if a listing route
reopens.

Record package validation, direct connection, functional qualification,
submission, approval, listing availability and successful installation as
separate dated states. Keep the listing URL, link destination/attributes and
actual referral evidence. Compare successful connections, useful tool calls,
referral visits and organic-search results over comparable windows. A submission
does not establish a backlink, and a listing does not guarantee ranking gains.

Platform documentation can change; recheck it immediately before execution.
Publication and reviewer-account provisioning retain their specific approvals.
