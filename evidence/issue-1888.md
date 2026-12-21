# Evidence — issue #1888

- Issue: https://github.com/waigore/footballsim/issues/1888
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#1945](https://github.com/waigore/footballsim/pull/1945) (merged), [#2097](https://github.com/waigore/footballsim/pull/2097) (merged)
- Platform(s) exercised: headless seed verify + gd-tools + constraints (macOS)

## Expected

The seed ships Super League 1 (`GSL`), Super League 2 (`GSL2`), the Greek
Football Cup (`GFC`) and the Greek Super Cup (`GSC`), with market rules and
windows for Greece, real player identities for Super League 1 (Big 4 mapped
from `data/fc_sheet.csv`), a 26-round real regular-season calendar, and the
five old `GRE` UEFA stub clubs replaced by real Super League clubs. Shared
seed checks cover reserve sides and the 50-club Greek Cup field.

## Proof

### Seed verify (gap-fix pass)

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 65 competitions, 1768 clubs, 34664 players, starters 19448,
metadata {..., 'db_version': '66', ...,
'competition_ids': '...TSL,TL1,TK,TSK,GSL,GSL2,GFC,GSC', ...}
verify: OK
```

Gap fixes landed in [#2097](https://github.com/waigore/footballsim/pull/2097):

- Super League 1 rosters are seeded from ESPN `gre.1` (364 players), with the
  Big 4 matching `data/fc_sheet.csv` (194 matched cards) and real non-EU
  players present. Curated fallback remains when ESPN is unavailable.
- Real GSL fixtures are the 2026/27 `gre.1` calendar: 26 matchdays, matchday 26
  on 20 March 2027. The stored regular season end is `2027-03-20`, and
  `FixtureCalendar.real_rows` trusts stored matchdays, so the ten post-split
  rounds stay inside May. Generated calendars use the same March regular-season
  end.
- Registry prose and runtime checks for C-GEOM-04/05/10/12 cover Greek reserve
  sides, the 50-club GFC field and the 4/4/6 bands.

### Checks

```text
$ gd-tools test tests/test_greece_calendar.gd tests/test_greece_ux_labels.gd \
    tests/test_league_season.gd tests/test_season_geometry_constraints.gd
62 passed, 0 failed

$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps
```

### Merged PR

[#1945](https://github.com/waigore/footballsim/pull/1945) — seed Greek
GSL/GSL2, GFC/GSC and UEFA GRE access.

## Gap-fix PRs (all merged)

| PR | Content |
|----|---------|
| [#2097](https://github.com/waigore/footballsim/pull/2097) | seed calendar, ESPN identities and Big-4 ratings, band-locked H2H, Greek formal splits |
| [#2109](https://github.com/waigore/footballsim/pull/2109) | H2H stays inside post-split bands, RULES tiebreak captions, geometry registry scopes |
| [#2113](https://github.com/waigore/footballsim/pull/2113) | generated Super League 1 regular season ends in March |

## Re-verified on main (21 Dec 2026)

All gap-fix PRs are merged. Checks re-run on current `main` (after the
LeagueSeason layer refactors), macOS headless:

```text
$ gd-tools test tests/test_greece_calendar.gd tests/test_greece_europe.gd \
    tests/test_greece_non_eu.gd tests/test_greece_pyramid.gd \
    tests/test_greece_registration_ui.gd tests/test_greece_ux_labels.gd \
    tests/test_season_geometry_constraints.gd tests/test_league_cups.gd
[OK] All 82 test(s) passed.

$ gd-tools test tests/test_greece_non_eu.gd tests/test_greece_registration_ui.gd \
    tests/test_lineup_constraints.gd tests/test_turkey_registration.gd   # with #2187
[OK] All 71 test(s) passed.

$ python3 tools/constraints/domain_season_geometry.py --check --plants \
    --alloy tools/formal/season_geometry/model.als \
    --oracle scripts/sim/league/geometry_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 12 plants, 1 controls, 6 alloy maps

$ python3 tools/constraints/run_constraints_lint.py
All 35 domains and the cross-domain pass passed.

$ python3 tools/seed/pl_snapshot.py verify
seed: 68 competitions, 1813 clubs, 35474 players ... GSL,GSL2,GFC,GSC ...
verify: OK
```

### Seed spot checks (`data/pl_seed.sqlite`)

```text
GSL matchday 1   2026-08-22    GSL matchday 26  2027-03-20  (7 fixtures each)
GSL clubs 14, GSL2 clubs 16
GSL2 reserves: PAOK B -> GRE-PAOK1, Olympiacos B -> GRE-OLY2,
               Asteras Tripolis B -> GRE-AST1
fc_sheet-matched players: AEK 21, PAOK 20, Olympiacos 18, Panathinaikos 17
non-Greek players present at every Super League 1 club (8-21 per club)
GRE-AA1 / GRE-OLY1 / GRE-OFI1 / GRE-PAO1 / GRE-PAN1 UEFA stubs: none left
```

## Notes

All three review gaps are closed: the regular season ends 20 March 2027 so the
ten post-split rounds fit; Big-4 cards come from `data/fc_sheet.csv` and non-EU
players are seeded; reserve-side and 50-club Greek Cup field checks are in the
season-geometry registry (C-GEOM-04/05/10/12). Ready for review.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
