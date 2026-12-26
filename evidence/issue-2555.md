# Evidence — issue #2555

- Issue: https://github.com/waigore/footballsim/issues/2555
- Sub-issues: [#2556 Wiki](https://github.com/waigore/footballsim/issues/2556), [#2557 Data](https://github.com/waigore/footballsim/issues/2557), [#2558 Sim](https://github.com/waigore/footballsim/issues/2558), [#2559 UX](https://github.com/waigore/footballsim/issues/2559) — all resolved
- PRs: [#2659](https://github.com/waigore/footballsim/pull/2659) (data), [#2663](https://github.com/waigore/footballsim/pull/2663) (sim), [#2665](https://github.com/waigore/footballsim/pull/2665) (UX), [#2667](https://github.com/waigore/footballsim/pull/2667) (UX review fixes) — all merged; wiki commit `bcc4635` (DR-20261225-21)
- Platform(s) exercised: Linux headless Godot 4.7.2 tests; Linux Xvfb captures at 1600×900 desktop and 411×914 phone; shared seed and sim code for desktop and mobile

## Expected

Switzerland joins as the twenty-seventh licensed nation with the 12-club Swiss Super League (`SSL`, 33+5 full-points split), the 10-club Swiss Challenge League (`SCL`, closed floor), the two-leg `SSL` 11th vs `SCL` 2nd Barrage, the 64-club Swiss Cup (`SC`, no Super Cup, Stadion Wankdorf final), FC Vaduz's cross-border `LIE` rules and live UEFA rank-17 access replacing the `SUI`/`LIE` stubs — implemented across wiki, data, sim, UX and formal verification.

## Proof

### Sub-issue evidence

- Wiki and Design Record: [evidence/issue-2556](issue-2556), DR-20261225-21 on the wiki
- Data: [evidence/issue-2557](issue-2557) — PR #2659
- Sim and formal verification: [evidence/issue-2558](issue-2558) — PR #2663
- UX: [evidence/issue-2559](issue-2559) — PR #2665

### Merged PRs

| Workstream | PR | Key proof |
|---|---|---|
| Data | [#2659](https://github.com/waigore/footballsim/pull/2659) | `pl-snapshot verify` OK at `db_version` 81; `SSL` 12 clubs / 198 fixtures, `SCL` 10 clubs / 180 fixtures, `SC` 64 entrants (43 stubs, no Vaduz), real `SUI`/`LIE` UEFA entrants, 0 stale stubs |
| Sim | [#2663](https://github.com/waigore/footballsim/pull/2663) | Swiss split, schedule, Barrage, cup pool, UEFA pass-down; `C-GEOM-28` plus Swiss clauses on `C-GEOM-01/03/04/05/06/08/12` in registry, prose, oracle, plants and Alloy; `constraints/check.py` 29 predicates / 30 plants green |
| UX | [#2665](https://github.com/waigore/footballsim/pull/2665) | Swiss labels, MD 33 split divider, bands, Vaduz pass-down notice, rules sheet, cup and Europe surfaces at desktop and phone layouts; `ux-vlm` and screenshot captures |
| UX fixes | [#2667](https://github.com/waigore/footballsim/pull/2667) | `LIE · CUP ONLY` row marker, shifted-slot pass-down recipient named (4th when Vaduz is 2nd), reserved phone notice band; `test_switzerland_ux.gd` 7 passed, CI green |

### Verification log

```text
seed data/pl_seed.sqlite: 112 competitions, 2447 clubs, 48350 players, db_version 81
verify: OK
SSL: 12 clubs, 198 fixtures, max matchday 33
SCL: 10 clubs, 180 fixtures, max matchday 36
SC entrants by club competition: [('SC', 43), ('SCL', 9), ('SSL', 12)]
SC Vaduz entrants: 0
stale SUI/LIE UEFA stubs: 0

constraints/check.py --domain season_geometry --check --plants --alloy model.als --oracle geometry_constraints.gd
=> 29 predicates, 29 with tiers, 0 deferred, 30 plants, 20 alloy maps
constraints/check.py --all --check
=> 38 registries, 427 facts, 0 pending

tests/test_switzerland_split.gd tests/test_switzerland_europe.gd tests/test_denmark_europe.gd => 26 passed
tests/test_season_geometry_constraints.gd => 32 passed
tests/test_switzerland_ux.gd tests/test_ui_league_drawer.gd => 33 passed
```

### Screenshots

Desktop and phone Swiss surfaces (wizard, hub, tables, rules, cup, Europe, transfers, podium) are collected on [evidence/issue-2559](issue-2559).

## Notes

- Shipped totals match the container: 60 leagues / 27 nations / 1,132 league clubs / 44 cups and supercups at `db_version` 81. The earlier `DR-20261225-21` and `season.md` count text (62 leagues / 1,354 clubs) assumed Italy's Serie C/D seed had landed; corrected on the wiki to the actual shipped totals.
- All four sub-issues resolved, all four code PRs merged, and the UX review fixes verified; formal verification is registered and green.
