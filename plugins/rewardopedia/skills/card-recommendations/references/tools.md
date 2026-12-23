# Rewardopedia card and context tools

The server at `https://mcp.rewardopedia.com/mcp` is live. The package is
in pre-release. This guide covers the eleven card and context tools in the
tool contract exported from Rewardopedia's server code into
[`schemas/vendor/rewardopedia-mcp/tools.json`](https://github.com/RewardopediaHQ/rewardopedia-plugin/blob/main/schemas/vendor/rewardopedia-mcp/tools.json),
and CI checks examples against that contract. Follow the connected
server’s tool descriptions, schemas and annotations if they differ.

The candidate contract includes `canonicalUrl` on search hits, card details
and available comparison entries. Use the returned link for the requested
language. An older deployment may omit it or return `null`. In that case,
say the website link is unavailable. Keep issuer evidence separate and
never substitute an application link for a missing citation.

## Shared rules

- **Identity.** The signed-in Rewardopedia account is determined from the OAuth
  connection. No tool accepts an account, user or customer identifier.
- **Arguments.** Argument names are camelCase, exactly as in each tool's input
  schema. Card tools and `recommend_cards` require `contentLocale` and
  `market`.
- **Locale and market.** Supported pairs are exactly `contentLocale` `en-US` or
  `es-US` with `market` `US`. Other pairs are refused; there is no fallback to
  another language or market.
- **Qualification.** Card results come only from cards with an eligible
  Rewardopedia publication for exactly the requested pair. A card missing from
  a result is not evidence that it does not exist.
- **Source text language.** Some source text is the issuer's or source's own
  English (`en-US`) wording at every `contentLocale`, including `es-US`:
  earning-rate category and conditions, a benefit's name and its
  `displayTitle` unless `displayTitleSource` is `card_copy`, string values in
  `benefitSpecificData`, source titles and `sourceExcerpts` (verbatim quotes),
  an offer's `qualifyingSpendScope`, a fee's `waiverConditions`, and the fixed
  label `Waived first year` (read `waivedFirstYear`, which is
  language-neutral). It is not a fallback to another publication. Benefit
  `plainEnglishSummary`, `whatToWatchFor` and `cardCopy` are written for the
  exact pair, or empty or absent when none is published for it. Wording
  Rewardopedia reviewed for the exact pair, when it exists, is returned beside
  the English text; prefer it. A translation the assistant makes is its own,
  not Rewardopedia's.
- **Unknown values.** Unknown facts are `null` or listed as unknown, never zero,
  `false` or "none".
- **Bounded output.** Lists are paged or capped. A short list is not proof that
  no other cards exist.
- **Request history.** Every card or context tool call except `forget_my_context` is recorded
  in the account's sanitized request history (operation, sanitized inputs,
  outcome and context version). Card tools record interest only (search text
  with long numbers, credentials and links redacted, filters and card slugs),
  never ownership. A call that cannot be recorded returns an error instead of
  its result, so no card or context tool is read-only. See
  [the privacy guide](https://github.com/RewardopediaHQ/rewardopedia-plugin/blob/main/docs/privacy-and-memory.md).
- **Quotas.** Each account is limited across all connected clients: 100
  requests per minute and 1,000 per hour.
- **Errors.** Missing or expired sign-in and missing permissions return
  authorization errors that ask the client to re-authorize. Quota exhaustion,
  unavailable card data and unavailable saved-context storage return distinct
  errors. A failed call never reports a saved change as successful.

## Permissions

| Permission | Allows |
| --- | --- |
| `cards:read` | The seven card tools, `recommend_cards`, and the card, issuer and category resources |
| `context:read` | `get_my_context`, and reading saved context in `recommend_cards` |
| `context:write` | `update_my_context` and `forget_my_context` |

`recommend_cards` needs `cards:read` and `context:read`. It accepts no context
updates and never changes saved context; save facts with `update_my_context`.

## Card tools (`cards:read`)

All seven take `contentLocale` and `market`. Except `search_cards`, each takes
one `slug` (a canonical slug from `search_cards` or a retired alias); results
name the canonical slug. A slug with no eligible publication for the pair
returns an error.

### `search_cards`

Find cards by `q` (one phrase matched against card name, issuer name or slug),
`issuer` (canonical issuer slug), `category` (canonical card category) and
`ranking` (a published Rewardopedia best list, returned in its order with each
card's published rank). Filters combine. Results are paged with `page` and
`pageSize` (at most 20); request `nextPage` until it is `null`. Results are
search results, not recommendations.

Each result is a summary: canonical slug, name, issuer, publication identity,
card type, audience, network and tier, reward currency and program, category
slugs, the served annual-fee and foreign-transaction-fee rows, the headline
welcome offer, APR, the short description and, for a `ranking` request, the
published rank. A retired product carries a `retired` marker. Earning rates,
benefits, every offer leg and every other fee are not in search results. Call
`get_card_detail` or the fact tools for earning rates, benefits and fees, and
`get_card_offers` for every offer leg. A `null` fee row means no row is
served, not a $0 or waived fee.

The travel, hotel, airline and cash back best lists are the personal-card view
Rewardopedia's website publishes; business cards are on the business list.
Other lists include every audience.

### `get_card_detail`

Return one card's compact fact summary for the pair: canonical slug, name,
issuer, publication identity (with its `verifiedAt`), type, audience, network
and tier, reward currency and program, category slugs and published best-list
ranks, every served fee row with `unreportedFeeTypes` (fee types with no row:
unknown, never zero), the headline welcome offer, APR, credit score required,
earning rates (row `documentId`, category, rate in its native `rateUnit`,
conditions, cap, effective window, enrollment) with `sharedCaps`, one row per
rich benefit (key, title, category, coverage tier and type, approved summary,
confidence, `lastVerifiedAt` and source URLs), simple benefit rows, the short
description, best-for line, pros, cons, competitive edge, hidden gems, value
proposition, editorial verdict, the localized Rewardopedia page URL,
the issuer's apply and rates-and-fees links and `updatedAt`. Unknown
values are `null`. Narrative sections (pros, cons, competitive edge, hidden
gems) may be `null` or empty when Rewardopedia has nothing verified to say
there; that is not an unknown fact.

The summary does not carry, and its absence is never evidence of absence:
benefit limits, activation requirements, covered and excluded items, claim
process and source excerpts (call `get_card_benefits`); typed rate
components, thresholds and merchant inclusions or exclusions (call
`get_earning_rates`); every other offer leg and offer limitations (call
`get_card_offers`). Long descriptions, FAQs and ranking explanations are not
served.

### `compare_cards`

Compare 2 to 5 cards given as `slugs`, in the requested order. Each entry is
`available` (with a shorter summary that omits narrative and earning-rate
conditions, which you can retrieve with `get_card_detail`), `duplicate` (an alias or repeat of an
earlier entry, named by position) or `unavailable`. `complete` is `false`
whenever an entry is unavailable: never present an incomplete comparison as
covering every requested card. Rewardopedia does not score or rank compared
cards; present trade-offs, keep conditions attached, and do not treat
different reward currencies as equal.

### `get_card_offers`

Return the card's current welcome-offer legs as the server evaluates them on
its `asOf` UTC date (legs past their end date or before their start date are
excluded). Legs sharing `offerGroupId` are additive parts of one offer;
different offers are alternatives and are never added together. Each leg keeps
its bonus in its own unit. `expiryKnown: false` means no end date is recorded,
which is not proof the offer is still available. A leg may carry a
`composition`: every part of the welcome offer (points, miles, cash back,
statement credits, free nights and so on), each in its own kind and unit, never
added together or converted. `perUnitCap` is the maximum for one unit, never
multiplied by the count. `limitations` lists material gaps. The tool cannot
determine whether the user is eligible.

### `get_card_benefits`

Return the card's benefits as served: rich benefit details (coverage, limits
with amounts, units and periods, activation requirements, covered and excluded
items, claim process, verification date and sources) and simple benefit rows.
Absence of a benefit is not evidence the card lacks it.

### `get_earning_rates`

Return each earning rate's category, rate in its native `rateUnit` (points or
miles per dollar, or percent cash back), conditions, cap period, effective
window (`effectiveFrom`/`effectiveTo`) and, when served, typed rate
components, thresholds, enrollment, promotional scope, minimum transaction,
linked-account tier, dynamic categories and merchant inclusions or exclusions,
with the card's reward currency and program. Rows are those Rewardopedia
records as current and not ended: a row whose `effectiveTo` is before today's
UTC date is not served (UTC can be ahead of the US local date). A missing
`effectiveTo` is an unknown end, not proof the rate continues. A cap amount
may be unknown even when a cap period is known. `sharedCaps` lists spending
caps that several earning rows share; a row belongs to a shared cap only when
the cap names it. Rates in different units or programs are not comparable as
money. `issuerTextLocale` is always `en-US`: each row's category and
conditions are the issuer's own wording at every `contentLocale`.
`reviewedEarningTerms`, when present, carries category and conditions wording
Rewardopedia reviewed for exactly this pair; prefer it.

### `get_card_fees`

Return each served fee's `type`, `amount` in its own unit (`$95`, `3%`),
notes and waiver conditions. Today Rewardopedia serves the annual fee and the
foreign transaction fee; `unreportedFeeTypes` lists every other fee type
(balance transfer, cash advance, late payment, over limit) as unknown, never
zero or waived. `waivedFirstYear` appears only when the source states it;
absent is not `false`.

## Recommendation tool

### `recommend_cards`

Return a qualitative shortlist for one pair with the `card-qualitative-v2`
method. Requires `cards:read` and `context:read`. Rewardopedia's API selects and
orders candidates; the tool never re-ranks them.

- **Arguments.** `contentLocale`, `market`, `goals` (goal tokens, highest
  priority first), `wallet` (cards the user owns now, each
  `{productName, cardSlug}`), `constraints` (`maxAnnualFeeUsd`,
  `noForeignTransactionFee`, `cardType` `personal` or `business`) and `limit`
  (default 3, at most 5).
- **Goals.** Vocabulary `card-goals-v1`: `cash_back`, `travel_rewards`,
  `dining`, `groceries`, `gas`, `hotel_loyalty`, `airline_loyalty` and
  `business_spending`. The recognized but unassessed goals (`credit_building`,
  `balance_transfer`, `intro_apr`, `approval_odds`, `dollar_savings`) sent
  next to a supported goal are listed in `unassessedGoals`, and the answer
  covers only the supported goals; tell the user those goals were not
  assessed. With no supported goal, or any other token, the outcome is
  `needs_input` with follow-up questions. Free-form prose is refused as
  invalid input.
- **Saved context.** Saved context is read on every call. Remembered goals
  apply only when `goals` is empty; remembered wallet cards are added (an
  empty `wallet` does not clear them); a constraint sent now replaces the
  remembered one. Omit `wallet` when it is unknown. `savedContextUsed` is
  `true` exactly when the saved entries in `contextRefs` determined the
  answer; `unappliedContextRefs` names saved preferences and excluded issuers
  this method does not apply.
- **Hard constraints** apply first. A card whose relevant fact is unknown does
  not pass the constraint. A known dollar annual fee with a stated first-year
  waiver (`waivedFirstYear: true`) passes `maxAnnualFeeUsd`. When that waiver
  is what let the card through, `annualFeeWaiverNote` names the ongoing fee
  and the limit; say the first year is free and give that ongoing fee.
- **Wallet.** Owned cards are excluded. Cards that cannot be resolved leave
  the result marked `wallet_baseline_incomplete`.
- **Ordering.** Goal matches first; then the higher always-on earning rate
  on the top matched goal, compared only within cash back or within the same
  rewards program and unit. A card with no comparable rate keeps its place,
  so an unknown rate never ranks below a known one, and no rate counts until
  typed rate data marks it always-on. Then complementary benefits; then the
  lower known ongoing annual fee, unknown last; then a stable identifier.
  Each candidate's `rank` (1 to 5) is this methodology order, not a quality
  score: never present `rank` 1 as "the best" or "#1".
- **Output.** `outcome` (`recommendations`, `needs_input` or
  `no_qualified_candidates`), candidates with matched and unmatched goals,
  facts, reasons, drawbacks, current offers (with any `composition`), unknowns
  and publication identity, `exclusions` as counts per reason, and
  `followUpQuestions` as objects with a `code` and, where relevant,
  `allowedValues`.
- **Issuer wording.** Earning category and conditions in reasons and
  drawbacks are the issuer's `en-US` wording at every pair; `issuerTextLocale`,
  when present, is always `en-US`. `reviewedCategory` and
  `reviewedConditions`, when present, are that earning row's wording reviewed
  for exactly this pair; prefer them.
- The result makes no eligibility, approval-odds, dollar-savings or
  cross-currency value claim.
- **History.** The call records only the top goal, the pair, the
  `contextRefs` and the outcome; never the wallet, constraints or results.

## Context tools

`update_my_context` and `forget_my_context` are destructive and idempotent.
Both require `requestId`, a new UUID you choose for each distinct change, and
`expectedVersion`, the `contextVersion` from `get_my_context`. To retry the
same change after an error or a lost answer, resend it with the same
`requestId` and `expectedVersion`: it is applied once and the retry reports
`duplicate: true`. If saved context changed in between, the call fails with
`version_conflict` and nothing changes: call `get_my_context` again and decide
what still applies. Never resend a conflicting change automatically.

### `get_my_context` (`context:read`)

Return the account's saved entries (wallet cards, spending, goals,
preferences, constraints and temporary plans), each with its entry `id`,
source request and time, plus one page of request history, newest first.
Expired entries have `active: false` and never influence recommendations.
`contextVersion` is the `expectedVersion` for the next change. Page older
history with `before` set to `nextBefore`. The inspection itself is recorded
in history.

### `update_my_context` (`context:write`)

Save facts the user stated explicitly, as structured entries only. There is no
free-text field and nothing is inferred.

- `updates`: entries identified by `kind` and `key`. Kinds are `wallet`
  (`{productName, cardSlug}`), `spending` (`{category, monthlyAmount}` in USD),
  `goal` (`{goal, priority}`), `preference` (`{feature, priority}`),
  `constraint` (`{maxAnnualFeeUsd, noForeignTransactionFee, excludedIssuers,
  cardType}`) and `plan` (`{needs, destinationCountry}`, which requires
  `expiresAt`). A new `key` adds an entry and leaves others unchanged; an
  existing `key` replaces that entry. Use `assertionType: "correction"` when
  the user corrects a fact.
- `removeIds`: entry IDs from `get_my_context` to remove. One call cannot both
  update and remove the same entry.
- Hypotheticals, searches and comparisons are never ownership. Values that
  look like card numbers, account numbers or credentials are refused.

### `forget_my_context` (`context:write`)

Permanently delete saved context and history. `all: true` deletes every saved
entry and every history entry. Otherwise `entryIds` deletes those entries, and
`requestIds` deletes those history entries plus the entries they created or
changed. Every history entry recorded while a deleted entry existed is deleted
too, so later unrelated calls can go with it. Selective forgetting also clears
free text and proposed updates from all remaining history. Deleted requests can
never be replayed. Confirm the scope with the user first. This does not delete
the Rewardopedia account. Deletion from Rewardopedia is immediate; provider
backup copies roll off automatically within about 8 days. Never tell the user
data is deleted "instantly" everywhere. For retention questions or full account
deletion, the user emails info@rewardopedia.com.
