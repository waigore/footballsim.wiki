# Evidence — issue #443

- Issue: https://github.com/waigore/footballsim/issues/443
- PRs: https://github.com/waigore/footballsim/pull/495 (merged)
- Platform(s) exercised: headless (Linux), which is every platform this slice
  touches — the windows are rules and a clock walk, with no screen yet.

## Expected

Transfer market L4 — windows and association calendars:

- four associations, each owning its own windows;
- the real 2026/27 dates, and generated dates for later seasons, labelled;
- window state derived from the date alone, with no state table;
- the market ticks every calendar date in `(from, to]`, guarded by `market_day`;
- a free agent signs in June; a fee deal is refused with `window_closed`;
- the buying club's association governs a cross-association deal;
- stub cup entrants are not market participants;
- `market_sim windows --date …` answers from the date alone.

## Proof

### Isolated run

```text
godot --headless --path . --script res://tools/market_sim.gd -- windows --date 2026-09-02

ENG FA CLOSED 2027-01-01..2027-02-02  (real)
ESP RFEF CLOSED 2027-01-02..2027-02-02  (real)
GER DFB CLOSED 2027-01-01..2027-02-02  (real)
ITA FIGC CLOSED 2027-01-02..2027-02-02  (real)
market_sim windows: {"date": "2026-09-02", "season_label": "2026-27", "open": 0,
  "fee": {"ok": false, "reason": "window_closed", "opens_on": "2027-01-01"},
  "free_agent": {"ok": true, "reason": "free_agent"}, "associations": [...]}
```

### Suites

```text
gd-tools test tests/test_market_windows.gd
10 tests, 10 passed, 4.5s

gd-tools test --parallel 2 tests/test_season_rollover.gd tests/test_league_season.gd \
    tests/test_multi_league.gd tests/test_market_windows.gd
62 tests, 62 passed, 133s
```

| Gate | Test |
|------|------|
| Four associations and their codes | `test_the_four_associations_ship_with_their_codes` |
| State from the date; a closed window names its opening | `test_the_state_comes_from_the_date_alone` |
| A jump from 30 August to 3 September still ticks every day, and the window's two days are among them | `test_a_jump_across_the_window_still_ticks_each_day` |
| A reload mid-date does no second tick | `test_a_reload_mid_date_does_no_second_tick` |
| June: a fee deal is `window_closed`, a free agent signs | `test_a_fee_deal_in_june_is_closed_but_a_free_agent_signs` |
| The buying association governs | `test_the_buying_association_governs_a_cross_association_deal` |
| 2027-28 is generated and labelled | `test_a_later_season_is_generated_and_labelled` |
| No window state table exists | `test_no_window_state_table_exists` |
| A cup stub is not a participant | `test_stub_entrants_are_not_market_participants` |
| The per-date market draw is keyed `(save, date, key)` | `test_the_market_roll_is_keyed_by_the_save_and_the_date` |

## Notes

- The wiki follow-up is done: [Registration and associations](registration)
  carries the four real 2026/27 windows, the generated default and the buying-club
  rule.
- **Still open on this issue:** the Player-visible check needs the Transfer Hub,
  which is [#453](https://github.com/waigore/footballsim/issues/453) (L15–L16).
  Until it exists the read model `MarketWindows.board(date)` is what the hub will
  paint: each association's open/closed state, its window id and the day it opens.
  The issue therefore stays `todo` after this PR.
