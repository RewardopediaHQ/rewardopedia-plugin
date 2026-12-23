# Changelog

All notable changes to this package are documented here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) and versions
follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

- Export the tool contract for all 21 tools, including the ten travel tools, and
  add a travel tool reference. Checks now cover the travel tools and the
  `travel:read` permission.

- Fix native Cursor sign-in for read-only travel tools using Cursor's registered
  public OAuth client and the `travel:read` scope.

- Lead with destinations, hotels and trip rewards. Document all ten travel
  tools, travel permissions and account history, and clarify the limits of
  financial and investment information.

## [0.1.0] - 2026-12-20

### First stable release

- Search and compare US credit cards in English and Spanish. Review fees,
  offers, benefits and earning rates with links to the relevant card pages.
- Build qualitative shortlists using optional saved context. Inspect, correct
  or delete saved facts and request history from your Rewardopedia account.
- Explore destination facts and verified hotel signals with the travel skill.
- Connect to the hosted MCP server with OAuth using the portable plugin or
  Claude manifests. The release includes setup guides, privacy guidance,
  examples and checksums for the ZIP and tar.gz archives.

### ChatGPT sign-in

ChatGPT requests the identity scopes `openid`, `email` and `profile`.
Signing in shares your name, username, avatar and email address with ChatGPT.

### Verification scope

The Claude desktop custom connector passed live acceptance. The web checks
for ChatGPT and Claude were partial. No marketplace approval is claimed.
The owner deferred the live 60-second card withdrawal and restoration drill.
