# Evidence — issue #617

- Issue: https://github.com/waigore/footballsim/issues/617
- PRs: https://github.com/waigore/footballsim/pull/642 (fixes this level);
  https://github.com/waigore/footballsim/pull/626 (the war feed kinds and doors
  that landed first); https://github.com/waigore/footballsim/pull/640 (live war
  and live deal exclusion, whose headline test this pass extends)
- Parent: #613 (transfer bidding wars)
- Platform(s) exercised: headless desktop (Godot 4.7) suites and the market
  sandbox. Mobile shares the same sim and feed code; no mobile-only file changed.

## Expected

From the issue:

- Opening, raising, withdrawing, resolving, collapsing, force and block each
  write feed items.
- A resolved war writes one headline, not a war line and a deal line.
- Every war feed row opens its war sheet.
- The roundup shows a transfer-interest digest on Continue days.
- The feed respects the existing cap and dedupe rules.

## Proof

### Every war step writes one feed item

`tests/test_market_wars.gd::test_every_war_step_writes_one_feed_item` walks one
season: open, join, raise, withdraw, resolve, a sole withdrawal (collapse), a
block and a forced winner. It asserts one `interest_open`, two `bid_raised`
(join and raise), one `bid_withdrawn`, one `war_resolved`, one `war_collapsed`,
one `war_blocked` and one `forced` row.

### One headline, and war rows are doors

- `test_a_war_winner_keeps_one_headline` (landed with #640, extended here) — the
  winning deal writes **zero** `signed`/`forced` rows of its own, the war writes
  exactly one `war_resolved` row, and replaying `MarketNews.on_state(deal,
  SIGNED)` on the winner adds nothing.
- `test_every_war_feed_row_opens_the_war_sheet` — every feed row drawn by
  `LeagueNewsSheet` is either `war:<war_id>` (war rows) or `deal:<deal_id>`
  (plain deal rows), with at least one war row present.

### The Continue digest keeps live wars

`test_the_continue_digest_lists_live_and_newly_resolved_wars` — the digest on the
opening day carries the war's own `interest_open` headline; on a later day
(2026-08-21) it carries one `war_live` row for the same war with a headline; once
the war settles, the resolve day carries `war_resolved` and no `war_live` row.
The digest never exceeds `MarketNews.DIGEST_ROWS`; `test_the_digest_caps_live_wars_and_orders_them`
opens 14 live wars and checks the cap, the newest-first order on the same day and
across days, and that a war already present in the day's feed is not repeated as
a live row.

### Suites

```
$ gd-tools test tests/test_market_wars.gd
21 passed
  every war step writes one feed item
  a war winner keeps one headline (the #640 test, extended with the on_state replay)
  every war feed row opens the war sheet
  the Continue digest lists live and newly resolved wars
  the digest caps live wars and orders them
  (plus the 16 lifecycle, records and settle tests)

$ gd-tools test tests/test_market_news.gd tests/test_market_ui.gd
25 passed

$ gd-tools test tests/test_league_save.gd tests/test_market_contracts.gd \
    tests/test_market_deals.gd tests/test_market_wars.gd
76 passed
```

### Lints and impact map

```
$ python3 tools/lint_arch.py            # arch-lint OK
$ python3 tools/lint_no_comments.py     # All 445 in-scope .gd files comment-free
$ python3 tools/lint_tools_hygiene.py   # All 90 tools/**/*.gd filenames clean
$ python3 tools/lint_docs_words.py      # All 14 docs ≤ 500 words
$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (455 paths)
```

## Notes

- The six war kinds and the `war:<id>` doors shipped with #626; this pass added
  the digest row per still-open war and the tests that pin each acceptance line.
- `war_live` is a digest-only display kind: it is never written to
  `market_news`, so the stored kind set stays at the six named kinds.
- Wiki follow-ups done: [Transfers](transfers) (a "War news" table, the
  one-headline rule and the digest rule), [UX — Transfer hub](transfer-hub)
  (the LIVE INTEREST band reads as shipped, with its war doors and the digest
  row) and [Market AI](market-ai) (the real kind names replace the stale
  `war_open`/`war_settle` set).
