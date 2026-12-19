# Evidence — issue #1888

- Issue: https://github.com/waigore/footballsim/issues/1888
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#1945](https://github.com/waigore/footballsim/pull/1945) (merged), [#2097](https://github.com/waigore/footballsim/pull/2097) (gap-fix PR)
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

## Notes

Gap-fix PR #2097 is open; this page will be marked ready once it merges.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
