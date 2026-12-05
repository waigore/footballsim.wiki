# Evidence — issue #1100

- Issue: https://github.com/waigore/footballsim/issues/1100
- Sub-issues: #1101 (retire fixture_days), #1102 (calendar Advance to date)
- PRs: https://github.com/waigore/footballsim/pull/1168 (merged as a770bd1f)
- Platform(s) exercised: Linux desktop (headless test harness); the shared UI
  layout is exercised at 1600×900 and 913×411 design units, so the same control
  covers mouse and touch. No rendered screenshot is attached: this run was
  verified through the headless suite, not a windowed playtest.

## Expected

League time always steps one calendar day, with the retired fixture-days mode
gone from rules, saves, the New League wizard, System and the market tools. A
save written before the change refuses to open with a new-save message.

On the calendar, a future day shows `ADVANCE TO DATE`. Pressing it holds the
busy door (`◌ ADVANCING` with a day count), ticks and settles every day before
the target, lands the clock on the target, leaves that day's fixtures unplayed
and keeps the calendar on the target with a result line. Watched and
followed-club games on the way are force-Auto, every unplayed fixture keeps its
Watch flag and the interest shortlist is unchanged. A run that drains the
season opens the podium and runs no rollover.

## Proof

### Commands

```text
python tools/check_season_advance_constraints.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python tools/check_season_advance_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 4 plants, 1 controls, 3 alloy maps

python tools/check_season_advance_constraints.py --oracle scripts/sim/league/season_advance_constraints.gd
python tools/check_season_advance_constraints.py --alloy tools/formal/season_advance/model.als
python tools/check_constraints_all.py --check
23 registries, 239 facts, 0 pending
```

```text
gd-tools test tests/test_league_advance_date.gd
[OK] All 7 test(s) passed.

gd-tools test tests/test_season_advance_constraints.gd tests/test_season_advance_fuzz.gd
[OK] All 9 test(s) passed.

gd-tools test tests/test_league_season.gd
[OK] All 20 test(s) passed.
```

The wider impacted run covered the league surface, saves, rules, calendar
board, season, cups, UEFA, pyramids, jobs and market suites; the day-by-day
switch needed only the seed/clock assumptions in those suites updated.

### Formal verification

- Registry: `data/season_advance_constraints.json` (C-ADV-01…07) with the prose
  mirror `data/season_advance_constraints.md`.
- Tier A oracle: `scripts/sim/league/season_advance_constraints.gd`.
- Tier B fuzz: `tests/test_season_advance_fuzz.gd` (seeded targets, with and
  without a Watch).
- Tier C model: `tools/formal/season_advance/model.als` plus three broken
  variants; the plant corpus maps each to its predicate and keeps one must-miss
  control.

### Live captures

- [calendar](https://github.com/waigore/footballsim/wiki/evidence/images/ux-pr1168-f0e7c868-league-calendar.png)
- [hub](https://github.com/waigore/footballsim/wiki/evidence/images/ux-pr1168-f0e7c868-league-hub.png)
- [new league](https://github.com/waigore/footballsim/wiki/evidence/images/ux-pr1168-f0e7c868-new-league.png)
- [load league](https://github.com/waigore/footballsim/wiki/evidence/images/ux-pr1168-f0e7c868-load-league.png)
- [system](https://github.com/waigore/footballsim/wiki/evidence/images/ux-pr1168-f0e7c868-league-system.png)

## Manual checks still owed

- A windowed desktop and Android pass of the calendar door, the `◌ ADVANCING`
  busy line and the podium landing should be attached once a playtest host is
  available.
