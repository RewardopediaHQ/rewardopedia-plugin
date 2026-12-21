# Client compatibility

A client is **Verified** only after a real, signed-in Rewardopedia account
completes actual tool calls on the listed surface against the deployed
service, with the build and package version recorded as evidence. Protocol
handshakes, API-only calls, package loading and documentation are not
verification. Every other surface is **Unverified**.

The service is deployed; `/ready` returned 200 with eleven tools on 2026-10-18.
This proves reachability, not any client's functional acceptance. Shared backend
gates plus the first independently verified surface can release; other clients
remain open. A client-specific OAuth or directory delay does not block a
qualified sibling. Prerequisite claims below require recheck at execution;
packaging/publication routes were rechecked on 2026-10-18. Codex MCP/OAuth guidance was rechecked on 2026-10-19. The ChatGPT
and Claude custom connection guides were reviewed on 2026-12-20.

### Web checks on 2026-12-20

ChatGPT web (custom MCP plugin) and Claude web (custom connector) used the
deployed service at revision `c058d3b` directly. Two disposable accounts
tested sign-in, saved facts, corrections, reconnect and account isolation.
Each client read the other’s changes in a fresh chat on the same account.
Both searched in English and Spanish for the US market and refused an
unsupported locale. A wallet item matched for exclusion after its catalog
slug was added.

Both web surfaces remain **Unverified**. These checks did not cover
selective and full deletion, stale sources, the full failure matrix or
installation from a frozen package. Website citations were missing on
tested responses. Neither web run qualifies a CLI or a marketplace install.

## v0.1.0 release evidence

The release readback ran on December 20, 2026 Eastern time (December 21 UTC).
The API served `c25aa05ec19f7deef470c939f3be4c0fff80a74c`.
MCP served `ce3717579bee64f8ebd3ad249fdf135f1ba85614` and
reported version 0.1.0 with all 21 required tools registered.

- Both production checks returned 208 publication-qualified cards in English
  and 207 in Spanish for the US market. Detail, batch and locale checks passed.
- All 39 site checks passed. From 00:38:50 to 00:39:38 UTC, all 65 observed
  GET requests to `/v1/cards` returned HTTP 200. The 95th percentile was
  1,458 ms. Serving deployment IDs were unchanged across the measurement.
- Earlier two-account checks confirmed saved-context isolation, correction
  and deletion. Revoked access returned 401 and reconnect restored access.
  At one account’s minute limit it received 429 while the other received 200.
  Separate admin and non-admin sign-ins confirmed the expected roles.
- The release owner deferred the live 60-second card withdrawal and restoration
  drill. That timing remains unverified.

The [Claude desktop evidence](evidence/claude-2026-12-03.md) applies to the
custom connector only. The release does not extend that result to other clients.

## Consumer surfaces

| Client | Tested surface | Account prerequisites | Status | Verification date | Evidence |
| --- | --- | --- | --- | --- | --- |
| [ChatGPT](clients/chatgpt.md) | chatgpt.com web, custom MCP server from Plugins (partial checks above) | Workspace permission to create plugins with MCPs; check write access in the workspace; ChatGPT receives the OpenID scopes (name, username, avatar and email); Rewardopedia account | Unverified | not yet verified | none |
| [Claude](clients/claude.md) | claude.ai custom connector using Claude's published identity, tool calls from the Claude desktop app 7.37095.0 | Free (one custom connector), Pro, Max, Ultra, Team or Enterprise; Team and Enterprise need an Owner to add it; Rewardopedia account | Verified | 2026-12-03 | [2026-12-03 run](evidence/claude-2026-12-03.md) |
| [Grok](clients/grok.md) | none yet (target: grok.com custom MCP connector) | Grok account; Business and Enterprise need admin provisioning; OAuth client registration pending; Rewardopedia account | Unverified | not yet verified | none |
| [Perplexity](clients/perplexity.md) | none yet (target: perplexity.ai custom remote connector) | Pro, Max or Enterprise; public OAuth client ID pending (no secret); Rewardopedia account | Unverified | not yet verified | none |

## Developer surfaces

These package formats are validated in CI. On 2026-09-27 a local installation
from a checkout loaded the skill and the `rewardopedia` MCP server entry in
Claude Code 2.1.283, and Codex CLI 0.156.1 installed the plugin and listed the
server entry. Each developer surface needs its own approved OAuth registration
and complete functional acceptance. Package loading alone does not qualify any
surface. A verified developer surface can release independently of the web client.

| Client | Tested surface | Account prerequisites | Status | Verification date | Evidence |
| --- | --- | --- | --- | --- | --- |
| [Claude Code](clients/claude.md#developer-surface-claude-code) | none yet (target: plugin from this repository's marketplace) | Claude Code; Rewardopedia account; OAuth prerequisites and functional acceptance pending | Unverified | not yet verified | none |
| [Codex](clients/chatgpt.md#developer-surface-codex-and-the-chatgpt-desktop-app) | none yet (target: portable plugin from a local or repository marketplace) | Codex; Rewardopedia account; OAuth prerequisites and functional acceptance pending | Unverified | not yet verified | none |
| [ChatGPT desktop](clients/chatgpt.md#developer-surface-codex-and-the-chatgpt-desktop-app) | none yet (target: portable plugin from a local or repository marketplace) | ChatGPT desktop; Rewardopedia account; OAuth prerequisites and functional acceptance pending | Unverified | not yet verified | none |
| [Grok Build](clients/grok.md#developer-surface-grok-build) | none yet (target: Claude Code-compatible plugin) | Grok Build; Rewardopedia account; OAuth prerequisites and functional acceptance pending | Unverified | not yet verified | none |
| [Cursor](clients/cursor.md) | none yet (target: portable Agent Plugin) | Cursor account and plugin support; approved OAuth registration; Rewardopedia account | Unverified | not yet verified | none |

## Recording a verification

When a surface is verified, change its row in the same pull request that adds
the evidence:

- **Tested surface:** the exact surface and app version, if shown.
- **Status:** `Verified`.
- **Verification date:** the ISO date of the test run (`YYYY-MM-DD`).
- **Evidence:** a link to sanitized evidence that records the deployed build,
  package version, account prerequisite and the successful tool calls in both
  US languages. Include context correction/deletion, two-account isolation,
  source/date links and relevant refusal/reconnect/outage behavior. Never
  include tokens, account identifiers or personal data.

CI rejects a `Verified` row without an ISO date and an evidence link, and any
other row whose verification date is not `not yet verified`.
