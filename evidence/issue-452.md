# Evidence — issue #452

- Issue: https://github.com/waigore/footballsim/issues/452
- PR: https://github.com/waigore/footballsim/pull/553 (merged; the stacked #452
  branch was folded into the #453 PR because #453 builds on the feed)
- Platforms exercised: desktop 1600×900 and phone pose (touch), captured in-engine
- Wiki SoT: [UX — Transfer hub](ux/transfer-hub) · [Transfers](transfers)
- Code: `scripts/sim/market/market_news.gd`, `market_deal_records.gd` (state
  hook), the roundup digest, `scripts/ui/league_news_sheet.gd`;
  `tools/market_sim/news.gd`

## Expected

A rumour is written when a deal reaches `negotiating` and is worth at least 5m or
involves a top-six reputation club. One news item is written on `signed`,
`blocked`, `failed` and `forced`. A season never holds more than 500 items and
the oldest are pruned, deduplicated by deal and kind. Every item deep-links to
its inspector, player and club. The day's deals ride the Continue roundup as a
digest and never block Continue. The isolated run
`market_sim news --deals 20 --inject blocked` builds the feed with no AI module.

## Proof

### The feed beside the window bands (desktop)

![Transfer hub with the news and rumour feed](images/issue-452-transfer-hub.png)

### The news sheet

![News sheet, tappable done deals and rumours](images/issue-452-news.png)

### The roundup digest keeps CONTINUE

![League hub with the day's market digest](images/issue-452-league-hub.png)

### A closed window still shows the feed

![Closed-window transfer hub with its reason and opening date](images/issue-452-closed-window.png)

### The same hub on a phone

![Transfer hub on the phone pose](images/issue-452-transfer-hub-phone.png)

### Logs

```text
$ gd-tools test tests/test_market_news.gd
Test Results
 Total  Passed  Failed  Skipped  Duration
     9       9       0        0     1.03s
[OK] All 9 test(s) passed.
  test_a_negotiating_deal_at_five_million_writes_one_rumour
  test_a_quiet_low_fee_deal_writes_no_rumour
  test_a_top_six_club_raises_a_rumour_at_any_fee
  test_signed_blocked_failed_and_forced_each_write_one_item
  test_the_same_deal_and_kind_never_appears_twice
  test_a_season_never_exceeds_the_cap_and_the_oldest_are_pruned
  test_every_item_links_to_its_deal_player_and_clubs
  test_the_roundup_digest_never_blocks_continue
  test_the_isolated_news_run_builds_every_kind_and_repeats
```

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- news --deals 20 --inject blocked
news: 20 deals, feed 20, kinds {"blocked":4,"failed":1,"forced":4,"rumour":20,"signed":12}
market_sim news: {"deals":20,"failures":[],"feed":20,
  "kinds":{"blocked":4,"failed":1,"forced":4,"rumour":20,"signed":12},
  "ok":true, "sample":[ ... ]}
```

The isolated run loads the deal engine and its state rows only: no AI, no market
tick and no UI.

## Notes

All nine acceptance behaviours are asserted by `tests/test_market_news.gd`, and
the roundup digest assertion checks `continue` and a `news` row in the same
layout. The wiki follow-up is in place: [UX — Transfer hub](ux/transfer-hub)
names the rumour threshold, the four news kinds and the 500-item cap, and
[Transfers](transfers) covers the lifecycle and the feed. The #553 evidence
image link is kept in the issue comment; this page is the home for the proof.
