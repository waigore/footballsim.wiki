# Evidence — issue #985

- Issue: https://github.com/waigore/footballsim/issues/985
- PRs: https://github.com/waigore/footballsim/pull/994 (open, auto-merge armed)
- Platform(s) exercised: Linux headless (Godot 4.7.2); shared sim and data layer, no UI-only path.

## Expected

No club has two scheduled fixtures on one date, in any save, on any date. Cup,
UEFA and one-off dates stay fixed. A colliding unplayed league fixture is
postponed to the first free midweek in its league window, then to any free date,
forward only, before the final matchday and keeping its matchday label. One-off
dates are reserved. A fixed-vs-fixed collision is surfaced as a calendar error,
never moved. No free date shows a schedule conflict and the clock never plays
two fixtures for one club. Existing saves repair unplayed collisions and leave
played results alone. `C-FIX-02` covers scheduled fixtures only.

## Proof

### Screenshots

Today's Fixtures hub, live capture at 1600x900 (clean calendar, no conflict chip):

![league hub](images/issue-985-league-hub.png)

`sha256 aeff88d789f184572e6fd7025cb219d45b4ad383ad5fdceaac87ad27a4709780`


### Seeded regression

`tests/test_fixture_scheduler.gd`, real and generated saves from the shipped
seed:

```text
$ gd-tools test tests/test_fixture_scheduler.gd
All 12 test(s) passed.
```

Covers, by name:

- `test_the_real_calendar_boots_without_a_double_booking`
- `test_the_generated_calendar_boots_without_a_double_booking`
- `test_a_supercup_date_is_reserved_and_the_league_game_yields` — the Supercoppa
  final stays on 2027-01-06 and the participants' Serie A game yields.
- `test_a_cup_draw_postpones_the_league_game_not_the_cup_tie` — the Carabao R2
  tie installs on 2026-08-24, Fulham v Chelsea moves to a midweek, matchday
  kept, the tie keeps its round date.
- `test_the_clock_never_plays_a_club_twice`,
  `test_the_clock_crosses_a_supercup_date_without_a_double_booking`
- `test_every_install_after_a_draw_leaves_no_collision`
- `test_the_scheduler_is_deterministic_for_one_save`
- `test_played_results_are_left_alone_by_the_repair`
- `test_a_conflict_shows_on_the_hub_caption`
- `test_an_exhausted_window_reports_a_conflict_and_moves_nothing`

### Fixtures registry

```text
$ python tools/check_fixtures_constraints.py --check --print-summary
2 predicates, 2 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_fixtures_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 5 plants, 3 controls, 2 alloy maps
$ python tools/check_constraints_all.py --check
15 registries, 177 facts, 0 pending
```

The two new must-miss plants (`played_pair_ignored`, `tie_row_ignored`) pin that
played rows and post-season `TIE` report rows are outside `C-FIX-02`.

### Oracle and suite

```text
$ gd-tools test tests/test_fixtures_constraints.gd tests/test_fixture_scheduler.gd
All 19 test(s) passed.
```

### Impacted suites (tier 1)

The cup, UEFA, season, rollover, pyramid and UI suites that read the calendar
all pass:

```text
$ gd-tools test tests/test_cup_season.gd tests/test_league_cups.gd ...   78 passed
$ gd-tools test tests/test_league_season.gd ... tests/test_season_rollover.gd  129 passed
$ gd-tools test <UI + sheet suites>                                    142 passed
$ gd-tools test <pyramid + sheet suites>                               217 passed
$ gd-tools test <constraint + engine suites>                          447 passed
```

E2E smoke (all leagues, every seed competition):

```text
SMOKE2 OK leagues=11 start=2026-08-08 end=2026-09-01 days=24 steps=4 played=361 wall=74.8s
```

## Notes

- `FixtureScheduler.apply` runs after every league, cup and UEFA install and on
  open; `FixtureScheduleIndex` holds the schedule the collision pass reads.
- Fixed dates never move; the one-off reservation comes from the competition
  rules at season start, not from a global "no league plays" rule.
- Wiki: [Season](season), [Domestic cups and supercups](domestic-cups),
  [UEFA club competitions](uefa), [Fixtures constraints](Fixtures-constraints),
  [DR-20261203-03](dr-20261203-03).
