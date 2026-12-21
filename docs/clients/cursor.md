# Connect Rewardopedia to Cursor

**Status: unverified.** The travel checks below cover the native Cursor CLI.
See the [compatibility table](../compatibility.md) for full client qualification.

1. Install the plugin from the repository root. For a local CLI test, run
   `cursor-agent --plugin-dir /path/to/rewardopedia-plugin` in an empty workspace.
2. In `/mcp list`, choose **Rewardopedia (plugin)**, then **Login**. Sign in to
   Rewardopedia and check the permissions before consenting.
3. Ask for a destination in English or Spanish for the US market. For example,
   “Find Paris and show me two neighborhoods with sources.”

The native manifest in `.cursor-plugin/plugin.json` connects to
`https://mcp.rewardopedia.com/mcp` using Cursor's public client metadata URL.
It requests only `travel:read`. Clerk also shows the option to remember the
login. No personal API key or separate workspace MCP configuration is needed.
Travel lookups do not write saved preferences or request history.
Read [privacy and memory](../privacy-and-memory.md) before connecting.

## Travel checks

On 2026-12-21, Cursor Agent 2026.11.17-f532c45 loaded the local 0.1.0
development checkout with the native manifest. The same workspace previously
reported “Authentication URL unavailable” with the portable manifest alone.
After native sign-in, all ten travel tools succeeded against production.
The English checks covered destination listing, Paris details and places,
trip rewards paths, hotel search, details and scoring, hotel programs,
program details and transfer partners. Spanish listing and detail returned
New York. These checks used no card searches or saved context.

See [Cursor sources](../sources.md#cursor-checked-2026-12-21).
