# Evidence — issue #2425

- Issue: https://github.com/waigore/footballsim/issues/2425
- Parent container: https://github.com/waigore/footballsim/issues/2422
- PRs: https://github.com/waigore/footballsim/pull/2648 (merged), https://github.com/waigore/footballsim/pull/2653 (review follow-up, merged)
- Platform(s) exercised: Linux desktop headless simulation core (Godot 4.7.2); the shared sim core serves desktop and mobile

## Expected

The Scottish lower tiers run as a complete four-tier pyramid: League One
(`SL1`) and League Two (`SL2`) play 36-matchday quadruple round-robin seasons,
each adjacent pair runs the four-club `scottish_lower_playoff` bracket (upper
9th against lower 2nd–4th), conditional swaps keep every active tier at its
size, partial saves leave their active slice intact, projections describe the
lower play-off and inactive lower tiers, and `C-GEOM-30` proves the bracket
geometry alongside the extended Scottish `C-GEOM-01/03/04/05` predicates.

## Proof

### Sim behaviour

- `ScottishSchedule.handles` covers `SPL`, `SCH`, `SL1` and `SL2`; generated League One and League Two calendars hold 180 fixtures over 36 matchdays with every pair meeting four times.
- `ScottishLowerPlayoff` routes `scottish_lower_playoff` brackets: upper 9th is #1, lower 2nd–4th are #2–#4, semi-finals pair #1 v #4 and #2 v #3 with the lower seed hosting leg one, the final is two legs hosted second by the higher seed, ties settle on aggregate then extra time then penalties (no away goals), and only a lower-tier final win swaps one club each way.
- `LeaguePyramid` builds three conditional links for the full four-tier save, keeps `12/10/10/10` active sizes after `SeasonSettle.apply`, and skips inactive lower pairs on partial slices.
- `CompetitionProjectionDomestic` names the `SEMI-FINALS` entry round and the SPFL lower play-off notes, and marks bands provisional when the lower tier is off.
- Formal coverage: `C-GEOM-30` is in the registry and prose mirror, the Python registry/oracle/plant checks pass, the seeded GDScript fuzz checks the bracket law across 30 seeds, and the Alloy model proves the clean invariant plus catches the broken `scottish_lower_swap` variant.
- Review follow-up (#2653): `LeaguePyramid.apply` now keeps cup memberships when a club changes tier, matching the direct swap path, so a settled full or partial save keeps `SCUP` (52) and `SLC` (27) intact until the rollover rebuilds the pools. Partial saves `SPL`-only and `SPL+SCH+SL1` hold 52/27 entrants with no duplicate club both on creation and after rollover, and their `SCH`/`SL1`/`SL2` tier mixes stay at the agreed 10/10/10 + 10 stubs for the Scottish Cup and 5 League One + 10 Championship + 7 non-UEFA Premiership for the League Cup.
- Review follow-up (#2653): the Scottish lower tiers also run real calendars: `FixtureCalendar.real_rows("SL1" | "SL2")` and a real-mode save install 180 seeded fixtures over 36 matchdays, every pair meeting four times with 18 home games per club. The full four-tier save rolls from season one through season three with `12/10/10/10` league sizes, 180 `SL1`/`SL2` fixtures per season, and both Scottish cup fields refilled without duplicates.
- Review follow-up (#2653): `C-GEOM-04` in `data/season_geometry_constraints.json` and `data/season_geometry_constraints.md` now carries the Scotland four-tier cascade wording (`SPL`↔`SCH` direct plus `scottish_playoff`, and `SCH`↔`SL1` and `SL1`↔`SL2` direct plus `scottish_lower_playoff`, one club each way or none), matching the wiki prose.

### Logs

```text
$ gd-tools test --timeout 240 --parallel 2 tests/test_scotland_pyramid.gd tests/test_season_geometry_constraints.gd
Total 50, Passed 50, Failed 0, Duration 152.12s
[OK] All 50 test(s) passed.

$ gd-tools test --timeout 240 --parallel 4 tests/test_scotland_pyramid.gd tests/test_scotland_seed.gd tests/test_scotland_cup_refill.gd tests/test_scotland_cup_map.gd tests/test_season_geometry_constraints.gd tests/test_competition_projection.gd tests/test_pyramid_links.gd tests/test_italian_pyramid.gd tests/test_spanish_pyramid.gd tests/test_cup_entrant_sources.gd
Total 147, Passed 147, Failed 0, Duration 305.65s
[OK] All 147 test(s) passed.

$ python3 tools/constraints/check.py --domain season_geometry --check --print-summary
28 predicates, 28 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --domain season_geometry --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 29 plants, 1 controls, 19 alloy maps

$ python3 tools/constraints/check.py --domain season_geometry --alloy tools/formal/season_geometry/model.als
$ python3 tools/formal/alloy_check.py --model tools/formal/season_geometry/model.als --broken-from data/season_geometry_plants.json
alloy: model.als clean and satisfiable; 19 broken variant(s) caught

$ python3 tools/constraints/check.py --all --check
38 registries, 426 facts, 0 pending

$ python3 tools/lint/lint_no_comments.py
All 1405 in-scope .gd files are comment-free.

$ ARCH_LINT_RULES_DIFF=1 python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1118 .gd files, 4 hubs)

$ gd-tools test --parallel 3 --timeout 240 tests/test_fixture_calendar.gd tests/test_scotland_cup_map.gd tests/test_youth_intake.gd tests/test_friendlies_flows.gd
Total 50, Passed 50, Failed 0, Duration 415.55s
[OK] All 50 test(s) passed.

$ gd-tools test --parallel 4 --timeout 240 <remaining 15 impacted pyramid suites>
Total 208, Passed 208, Failed 0
[OK] All 208 test(s) passed.

$ python3 tools/constraints/check.py --domain season_geometry --check --print-summary
28 predicates, 28 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --domain season_geometry --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 29 plants, 1 controls, 19 alloy maps

$ python3 tools/constraints/check.py --all --check
38 registries, 426 facts, 0 pending

$ python3 tools/lint/lint_no_comments.py
All 1406 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1118 .gd files, 4 hubs)
```

## Notes

- Acute tasks covered: four-tier schedules, lower play-off bracket, conditional swaps, partial saves, projections, cup-pool wiring (seed and cup refill suites), and `C-GEOM-30` formal verification.
- Wiki follow-up is already covered by the Wiki sub-issue #2423 (`DR-20261225-20`, [Season](season), [Domestic cups and supercups](domestic-cups), [Season geometry constraints](season-geometry-constraints)); this Sim work matches that prose.
- Evidence index: [Evidence](Evidence).
- Follow-up revision #2653 addresses the review gaps: C-GEOM-04 registry/mirror wording, real-calendar and multi-season `SL1`/`SL2` coverage, partial-save cup fields, and the pyramid-swap cup-membership fix.
