# Rewardopedia travel tools

This guide covers the ten travel tools in the tool contract exported from
Rewardopedia's server code into
[`schemas/vendor/rewardopedia-mcp/tools.json`](https://github.com/RewardopediaHQ/rewardopedia-plugin/blob/main/schemas/vendor/rewardopedia-mcp/tools.json).
Follow the connected server's tool descriptions, schemas and annotations if
they differ. The card and context tools are in the
[card tool reference](../../card-recommendations/references/tools.md).

## Shared rules

- **Permission.** Every travel tool needs `travel:read`.
- **Read-only.** Every travel tool is read-only and idempotent. None saves
  context or adds to request history.
- **Locale and market.** `contentLocale` is `en-US` (the default) or `es-US`,
  and `market` is `US`. There is no fallback to another language: a page
  published only in English is unavailable for `es-US`.
- **Unknown values.** Unknown facts are `null` or listed as unknown, never zero
  or "no".
- **Sources.** Keep each `citationUrl`, `sourceUrl`, review date and `isStale`
  flag with the fact it supports.
- **Award charts.** No tool returns award-chart point amounts or
  cents-per-point values. Link the official chart instead.

## Destinations and places

### `list_destinations`

List published destination guides, sorted by slug. Filter with `country` (exact
name, any letter case) or `q` (matched on name, slug or country). Results are
paged with `page` and `pageSize` (default 50, at most 100); request `nextPage`
until it is `null`. Each item has its slug, name, country, last review date,
Cost Index summary and Rewardopedia page link. A `null` Cost Index means the
destination is not enrolled or has too little sampled data.

### `get_destination_detail`

Return one destination's published facts by `slug`, with citations, official
page links, the last review date and the Cost Index summary. `visaForUs` is
`null` for destinations in the United States. An unknown destination, or one not
published for the requested language, returns an error. Hotel award rates,
airlines and cruises are not included.

### `get_destination_places`

Return the published neighborhoods and activities for a `destinationSlug`.

## Hotels

Each hotel fact has one answer (`confirmed_present` or `confirmed_absent`) and a
`level`. `confirmed` means the hotel's own page states it, with a dated
`sourceUrl` and a quote. `likely` means it is probably right but not confirmed;
say so. `knownUnknowns` lists facts Rewardopedia cannot answer: never read one
as a "no".

### `search_hotel_signals`

Find hotels by published facts. Combine `requiredPresentFacts`,
`excludedPresentFacts` and `requiredAbsentFacts` (up to 20 fact keys each, such
as `parking.ev_charging`) with `minStarClass`, `maxAirportTaxiMinutes`,
`maxMinimumGuestAge` and `geoBox`. `limit` defaults to 20, at most 50. A hotel
matches only on facts Rewardopedia can answer, so a missing hotel may be unknown
rather than unsuitable.

### `get_hotel_signals`

Return the published facts for 1 to 20 `hotelSlugs`. Facts past their re-check
date carry `isStale` and appear in `staleFactKeys`. Hotels with nothing
published appear in `missingSlugs`.

### `score_hotel_signals`

Rank 1 to 20 `hotelSlugs` for one `tripContext`: `solo`, `couple`,
`family_young_kids`, `business_remote`, `accessibility_mobility`,
`accessibility_hearing`, `road_trip_ev` or `loyalty_program_context`. No
affiliate or commercial input affects the score, and an unknown fact never
lowers it. When `isScored` is `false`, too little is known: ignore `score100`
and do not report it as 0. `loyalty_program_context` is never scored.
`accessibilityTraits` are used for that call only, never logged or stored.
Accessibility verdicts never go above `verify_before_booking`, so tell the user
to confirm with the hotel.

## Loyalty and trip rewards

### `list_hotel_programs`

List published hotel loyalty programs with official links, award-chart links and
elite tier counts. Property, city and country counts are Rewardopedia's
researched coverage, not the chain's full portfolio.

### `get_hotel_program_detail`

Return one program by `programSlug`: elite tiers, official links and the US
credit cards verified to grant elite status.

### `get_program_transfer_partners`

Return the reviewed transfers into (`inbound`) and out of (`outbound`) one bank,
hotel or airline program by `programSlug`. A ratio is `null` when it is
conditional, card-specific or held for review: describe the condition and never
supply a ratio.

### `get_trip_card_paths`

Return the published links from a `destinationSlug` to hotel programs, their
co-branded cards and the bank currencies that transfer in. `missing` names links
with no data. Cards appear only when `actionableEligible` is `true`; otherwise
the result lists programs only. These links do not show that a card suits the
user or that the user holds it.
