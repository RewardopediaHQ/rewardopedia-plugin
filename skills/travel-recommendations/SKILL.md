---
name: travel-recommendations
description: Use the Rewardopedia travel and knowledge-graph MCP tools to explore published destination guides, neighborhoods and activities, verified hotel entity signals, deterministic trip-fit hotel scoring, hotel loyalty programs and card status grants, transfer partners, and destination-to-card trip paths. Use when the user asks where to stay, which hotel fits a trip, destination visa/season/Cost Index facts, or which credit cards and loyalty programs connect to a destination.
license: MIT
compatibility: Requires the remote Rewardopedia MCP server at https://mcp.rewardopedia.com/mcp with the travel:read OAuth scope and a signed-in Rewardopedia account. Supported locale/market pairs are en-US/US and es-US/US only.
metadata:
  author: Rewardopedia
  status: pre-release
---

# Rewardopedia travel recommendations & knowledge graph

The Rewardopedia travel tools return published, source-referenced destination
facts, verified hotel entity signals, deterministic trip-fit hotel scores, and
travel loyalty knowledge-graph paths for `en-US/US` and `es-US/US`.

## Guardrails

- **Read-only & zero history writes:** Destination, hotel-signal, and travel
  knowledge-graph tools (`travel:read`) are strictly read-only and idempotent.
  They do not save user context or write request history.
- **Exact locale/market pairs:** Pass `contentLocale: "en-US"` or `"es-US"` and
  `market: "US"`. Never substitute English facts when Spanish is requested and
  unpublished.
- **Preserve unknowns & citations:** Report `null` fields and `knownUnknowns`
  as unknown (never `0` or `"no"`). Keep `sourceUrl`, `citationUrl`,
  `editorialLastReviewed`, and `isStale` flags attached.
- **No fabricated award charts or cpp:** Never invent hotel or airline
  award-chart point amounts or cents-per-point valuations; link official
  award-chart URLs instead.
- **Ephemeral accessibility constraints:** Never persist or log accessibility
  traits; pass them only ephemerally to `search_hotel_signals` or
  `score_hotel_signals`.
- **Informational only:** Output is for general informational purposes only and
  is not professional financial, credit, tax, or legal advice.

## Recommended Workflow

1. **Discover destination facts & places:**
   - Call `list_destinations` to find published destination slugs, then
     `get_destination_detail` (season windows, visa rules, Cost Index summary)
     and `get_destination_places` (neighborhoods and activity graph).
2. **Search & deterministically score hotels for the trip:**
   - Call `search_hotel_signals` with the user's constraints (required/excluded
     facts, star class, airport taxi minutes, geoBox) to find candidate hotel
     slugs.
   - Call `get_hotel_signals` for detailed dated receipts or
     `score_hotel_signals` to deterministically rank 1-20 verified hotels for
     the user's trip context.
3. **Connect loyalty programs, transfer partners, and credit cards:**
   - Call `get_trip_card_paths` for a destination's structural graph
     (`destination -> operating hotel programs -> cobrand & transfer cards`),
     reporting any `missing` hops explicitly.
   - Call `list_hotel_programs`, `get_hotel_program_detail` (elite tiers &
     verified card status grants), and `get_program_transfer_partners` (fixed
     vs. conditional/held transfer ratios, keeping `ratioPointsOut: null` when
     held).
   - If the user also wants a personalized credit-card shortlist, follow the
     `card-recommendations` skill (`recommend_cards`).
