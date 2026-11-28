# Evidence — issue #443

- Issue: https://github.com/waigore/footballsim/issues/443
- PRs: https://github.com/waigore/footballsim/pull/495 (merged, the rules);
  the windows board on the hub is the second PR below.
- Platform(s) exercised: headless Linux (suites, isolated verb) and the desktop
  and phone poses of the hub (Windows on the season surface).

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
- the hub shows each association's status and dates, and whether a deal can be
  made today.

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

The windows board runs this same verb in a fresh Godot process, so the isolated
run is asserted by a test rather than read by hand.

### Suites

```text
gd-tools test tests/test_market_windows.gd
10 tests, 10 passed, 4.5s

gd-tools test tests/test_league_windows_ui.gd
8 tests, 8 passed, 0.6s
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
| The hub lays one chip per association | `test_the_hub_lays_one_chip_per_association` |
| An open association says a deal can be made today | `test_an_open_association_says_a_deal_can_be_made_today` |
| A closed association names the day it opens | `test_a_closed_association_names_the_day_it_opens` |
| The band sits above the plan and hides no row | `test_the_band_sits_above_the_plan_and_never_holds_a_fixture_row` |
| The band wraps to two lines on a narrow sheet | `test_the_band_wraps_to_two_lines_on_a_narrow_sheet` |
| Every chip fits its rect at every viewport | `test_every_chip_fits_its_rect_at_every_viewport` |
| No date draws no band | `test_a_surface_with_no_date_draws_no_band` |
| The isolated verb reports open and closed | `test_the_isolated_run_reports_open_and_closed_without_the_deal_modules` |

### The hub

Open, closed and a generated season, desktop:

![Windows open](images/market-20261128-windows-hub-open-1600.png)
![Windows closed](images/market-20261128-windows-hub-closed-1600.png)
![Generated dates](images/market-20261128-windows-hub-generated-1600.png)

Closed on a phone pose:

![Windows closed, phone](images/market-20261128-windows-hub-closed-phone.png)

Each chip reads the association's code and the deal verdict: `FA DEAL TODAY`
when open, `FA NO DEAL · OPENS 1/JAN/2027` when closed. The window dates stay
derived from the date; the hub stores nothing.

## Notes

- The wiki follow-up is done: [Registration and associations](registration)
  carries the four real 2026/27 windows, the generated default, the buying-club
  rule and the hub's status line.
- The richer Transfer Hub with its feed, free agents, inspector and god doors
  stays [#453](https://github.com/waigore/footballsim/issues/453) (L15–L16).
  This issue's player-visible gate is the per-association status on the hub,
  which now reads on desktop and phone.
