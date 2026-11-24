# Evidence — issue #98

- Issue: https://github.com/waigore/footballsim/issues/98
- PR: [#113](https://github.com/waigore/footballsim/pull/113) (squash auto-merge)
- Design record: [DR-20261124-05](dr-20261124-05) (extends [DR-20261123-01](dr-20261123-01))
- Rules: [Season](season) · [Data](../blob/main/docs/data.md) · [poisson-model](poisson-model)
- Platform(s) exercised: macOS desktop (windowed capture 1600×900) and headless
  reads of the same shared seed — the data is platform-blind, so Android/iOS
  read the same `data/pl_seed.sqlite`.

## Expected

The shipped seed is the 2026-27 season: `season_label` 2026-27, a bumped
`db_version`, rebuilt and verified seed, ratings unchanged for every retained
player, a Real league that opens on 2026-27 dates, tests updated, and the wiki
following.

## Proof

### The seed itself

`python tools/pl_snapshot.py fetch --source espn --season 2026 --bump-version`
then `build` and `verify`:

```
snapshot 2026-27: 20 table rows, 380 fixtures, 248 season stat lines, db_version 2
seed data/pl_seed.sqlite: 20 clubs, 366 players, 233472 bytes, db_version 2
verify: OK
```

Ratings are the game's own dataset: 312 retained players, **0** rating rows
changed; 54 rows left with the three relegated clubs, 54 added for the three
promoted ones (Coventry, Hull, Ipswich), estimated on the same scale
(`ratings_source` now says 2026-27 squads).

### What a player sees (headless read of the shipped seed)

```
META season_label=2026-27 db_version=2 snapshot_date=2026-11-24 source=ESPN
TABLE rows=20
   1 ARS P11 PTS28 GD+10      11 HUL P11 PTS14 GD+2
   2 BHA P11 PTS22 GD+17      12 AVL P11 PTS14 GD-3
   3 MCI P11 PTS22 GD+8       13 NEW P11 PTS13 GD-3
   …                          14 COV P11 PTS12 GD-8
  10 TOT P11 PTS15 GD+1       16 IPS P11 PTS11 GD-7
                              20 CRY P11 PTS7 GD-15
FIXTURES total=380 played=110 first=2026-08-21 last=2027-05-30
TEAM-COV SEASON  ·  2026-27 SNAPSHOT
TEAM-COV ["POSITION", "14", true]  ["POINTS", "12", true]  ["PLAYED", "11", false]
TEAM-COV ["CAPACITY", "32,609", false]  ["FORMATION", "4-2-3-1", false]
```

`FixtureCalendar.real_rows()` returns 380 rows from 2026-08-21 to 2027-05-30,
and a new Real save imports 380 unplayed fixtures (results cleared).

### Screenshots

![Real season hub: ARS v COV on 21 Aug 2026, empty live table](images/issue-98-hub.jpg)

![Calendar opens on August 2026](images/issue-98-calendar.jpg)

![Coventry's club page from the refreshed snapshot](images/issue-98-cov.jpg)

![The snapshot-date table inside a save is the save's own; the encyclopedia's copy reads 24 Nov 2026](images/issue-98-table.jpg)

### Tests

`gd-tools test` (full suite) and the impacted selection:
`tests/test_pl_seed.gd`, `tests/test_poisson_model.gd`, `tests/test_pl_stats.gd`,
`tests/test_fixture_calendar.gd`, `tests/test_managers.gd`, `tests/test_census_stats.gd`,
`tests/test_league_ui.gd` all pass. Seed tests now pin the 2026-27 label, the
snapshot-date table (every club on the same number of games) and the calendar
window (August 2026 → May 2027).

`docs-lint` (12 docs ≤ 500 words) and `arch-lint` (RUB-P3-01…05) pass.

## Notes

- Acceptance "ratings unchanged" holds for every retained player; the three
  promoted squads are new rows, which is the only way the seed can ship the real
  2026-27 league. Method and consequences: [DR-20261124-05](dr-20261124-05).
- The snapshot is a mid-season reading: the encyclopedia's table and "latest
  results" are 24 Nov 2026's, and a save still starts at gameweek one with the
  results cleared.
- Old saves are untouched: they keep their copied seed (the `db_version` bump
  only replaces the cache and clears the in-sim ledger, as accepted in
  [DR-20261123-01](dr-20261123-01)).
- The physics↔Poisson rating-gap anchor moved from MCI v BUR to MCI v IPS
  (Burnley left the seed); the gate is relative to the model λ over the same
  squads, and the next tier-2 census publishes the refreshed numbers.
