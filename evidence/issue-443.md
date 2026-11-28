# Evidence — issue #443

- Issue: https://github.com/waigore/footballsim/issues/443
- PRs: https://github.com/waigore/footballsim/pull/495 (the window rules),
  https://github.com/waigore/footballsim/pull/553 (the Transfer Hub that paints
  the board) and https://github.com/waigore/footballsim/pull/568 (the isolated
  verb's automated gate).
- Platform(s) exercised: headless Linux (suites, isolated verb), plus the desktop
  and phone poses of the Transfer Hub.

## Expected

Transfer market L4 — windows and association calendars:

- four associations, each owning its own windows;
- the real 2026/27 dates, and generated dates for later seasons, labelled;
- window state derived from the date alone, with no state table;
- the market ticks every calendar date in `(from, to]`, guarded by `market_day`;
- a free agent signs in June; a fee deal is refused with `window_closed`;
- the buying club's association governs a cross-association deal;
- stub cup entrants are not market participants;
- `market_sim windows --date …` answers from the date alone;
- the hub shows each association's open/closed status and its dates.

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

gd-tools test tests/test_market_ui.gd tests/test_market_windows.gd
25 tests, 25 passed, 1.7s

gd-tools test tests/test_market_windows.gd
13 tests, 13 passed, 2.0s
```

| Gate | Test |
|------|------|
| Four associations and their codes | `test_the_four_associations_ship_with_their_codes` |
| State from the date; a closed window names its opening | `test_the_state_comes_from_the_date_alone` |
| A jump from 30 August to 3 September still ticks every day | `test_a_jump_across_the_window_still_ticks_each_day` |
| A reload mid-date does no second tick | `test_a_reload_mid_date_does_no_second_tick` |
| June: a fee deal is `window_closed`, a free agent signs | `test_a_fee_deal_in_june_is_closed_but_a_free_agent_signs` |
| The buying association governs | `test_the_buying_association_governs_a_cross_association_deal` |
| 2027-28 is generated and labelled | `test_a_later_season_is_generated_and_labelled` |
| No window state table exists | `test_no_window_state_table_exists` |
| A cup stub is not a participant | `test_stub_entrants_are_not_market_participants` |
| The per-date market draw is keyed `(save, date, key)` | `test_the_market_roll_is_keyed_by_the_save_and_the_date` |
| The isolated verb answers open/closed and names no deal or ledger module | `test_the_isolated_verb_reports_open_and_closed_and_names_no_deal_or_ledger` |
| The hub shows a band per association, with news, free agents and movers | `test_the_hub_surfaces_windows_news_free_agents_and_movers` |
| A closed window disables the god panel and names the opening date | `test_a_closed_window_disables_the_panel_with_its_reason_and_opening_date` |
| A phone market sheet keeps every door finger-sized and scrolls | `test_a_phone_market_sheet_keeps_every_door_finger_sized_and_scrolls` |

### The hub

The season's TRANSFERS row opens the hub. Its WINDOWS band is one row per
association: `OPEN · CLOSES 2026-09-01` in gold while the window is open, and
`CLOSED · OPENS <day>` in dim ink when it is shut, with a "the window is closed ·
opens …" note under the band. The band reads `MarketWindows.board(date)`; nothing
is stored.

Desktop, window open:

![Transfer Hub, desktop](images/market-20261129-transfer-hub-windows-1600.png)

Desktop on 2 September, every association shut, each naming its opening day:

![Transfer Hub, closed](images/market-20261129-transfer-hub-closed-1600.png)

Phone pose:

![Transfer Hub, phone](images/market-20261129-transfer-hub-windows-phone.png)

## Notes

- The wiki follow-up is done: [Registration and associations](registration)
  carries the four real 2026/27 windows, the generated default and the buying-club
  rule; [Transfers](transfers) carries the lifecycle.
- The Transfer Hub, exactly as scoped in this issue, landed with
  [#453](https://github.com/waigore/footballsim/issues/453) (PR #553). A parallel
  attempt that duplicated the band on Today's Fixtures was closed unmerged once
  the real hub shipped.
