# Evidence — issue #2358

- Issue: https://github.com/waigore/footballsim/issues/2358 (container https://github.com/waigore/footballsim/issues/2356)
- PRs (merged): [#2374](https://github.com/waigore/footballsim/pull/2374) Danish seed, ratings, market rows, windows and DEN UEFA entrants; [#2522](https://github.com/waigore/footballsim/pull/2522) accepts the `away_gf` and `name` custom-league tiebreak tokens so the Danish templates validate
- Rules: [DR-20261223-01](dr-20261223-01); wiki work on #2357
- Platform(s) exercised: Linux headless Python 3 and Godot 4.7 (CI), seed verification

## Expected

Seed Denmark: 12 Superliga (`DSL`) and 12 Betinia Liga (`DSL2`) clubs with squads and
ratings, the DBU Pokalen (`DBP`) competition and 34 lower-league cup stubs, Danish market
rules and transfer windows, and replace the four `DEN` UEFA stubs with the real Superliga
clubs.

## Proof

### Acceptance

| Acceptance item | Proof |
|-----------------|-------|
| Seed builds and verifies with Danish clubs, competitions, stubs, windows and market rows | `python tools/seed/seed.py pl-snapshot verify` → `verify: OK`; `tests/test_denmark_seed.gd` (10 tests) and `python tools/lint/lint_market_rows.py` → `market rows: OK (109 seeded competitions)` |
| UEFA entrant counts unchanged after stub replacement; no duplicated `DEN` entrants | `tests/test_denmark_seed.gd` asserts 4 real `DEN` entrants (1 UCL + 1 UEL + 2 UECL) all in `DSL`, no stubs, plus `DEN-DENR*` reserve stubs; `tests/test_uefa_live_access.gd` proves bound counts match the shipped access list |
| All 24 league clubs have full squads with ratings | Seed DB: `DSL` 12 clubs / 284 players (min OVR 48), `DSL2` 12 clubs / 232 players (min OVR 40); `tests/test_denmark_seed.gd::test_every_danish_league_club_ships_a_full_squad_with_ratings` passes |

### Seed and lints

```text
$ python tools/seed/seed.py pl-snapshot verify
seed: 109 competitions, 2387 clubs, 47178 players, starters 26257, metadata {... db_version '80', season_label '2026-27' ...}
verify: OK

$ python tools/lint/lint_market_rows.py
market rows: OK (109 seeded competitions)

$ python tools/lint/lint_data_ids.py
data ids: OK (1058 scripts)
```

Seed DB facts (2026-27):

```text
DEN rank prior: rank 16
DEN access rows: UCL Q2CH place 1; UEL Q2 cup DBP; UECL Q2MP place 2; UECL Q2MP playoff UECL (4 places)
DEN UEFA entrants: AGF (UCL Q2CH), Midtjylland (UEL Q2), Nordsjælland (UECL Q2MP), Copenhagen (UECL Q2MP) — all stub=0, all DSL
DEN competitions: DBP (DBU Pokalen), DSL (3F Superliga), DSL2 (Betinia Liga)
DBP members: R1 52, R2 6 (58 distinct clubs)
DEN reserve stubs (DEN-DENR*): 10
DSL/DSL2 clubs and squads: DSL 12 / 284 players, DSL2 12 / 232 players
```

### Tests

```text
$ gd-tools test --parallel 4 --timeout 240 tests/test_denmark_seed.gd tests/test_denmark_europe.gd \
    tests/test_uefa_live_access.gd tests/test_market_constraints.gd \
    tests/test_market_constraint_plants.gd tests/test_custom_competition_templates.gd
[OK] 86 passed

$ gd-tools test tests/test_custom_competition_schema.gd tests/test_custom_competition_templates.gd
[OK] 37 passed
```

`tests/test_custom_competition_templates.gd` now passes for every playable competition
template, including the Danish `DSL` / `DSL2` rules with
`["points", "gd", "gf", "away_gf", "name"]`.

### Formal verification

```text
$ python3 tools/constraints/check.py --domain uefa_access --check --plants \
    --oracle scripts/sim/league/uefa_access_constraints.gd --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 9 alloy maps

$ python3 tools/constraints/check.py --domain market --check --plants \
    --oracle scripts/sim/market/market_constraints.gd --print-summary
83 predicates, 83 with tiers, 0 deferred, 73 plants, 1 controls, 41 alloy maps

$ python3 tools/constraints/check.py --all --check
38 registries, 425 facts, 0 pending
```

- Registry and prose mirror list `C-UEFA-01` (places match the rank table, DEN rank 16),
  `C-UEFA-10` (projection reproduces the shipped UEFA mapping), `C-UEFA-08` (seeded stub
  reserve covers gained places) and `C-DATA-01` (every seeded domestic competition resolves
  an explicit market row: `DSL` / `DSL2` / `DBP`).
- Tier A checks run in the harness above: `data/uefa_access_constraints.json` /
  `data/market_constraints.json` registry lint with plants and oracles, plus
  `tools/seed/seed.py pl-snapshot verify` and `tests/test_denmark_seed.gd`.

## Notes

Re-verified on 2026-12-25 against `main` `a06ff457`: the earlier blocker (the custom
competition template validator rejecting `away_gf`) was fixed by #2522, so the Danish
leagues validate as custom competition templates and the remaining suites are green.
No code change was needed beyond the merged PRs; proof refreshed for review. Wiki rules
live on #2357 pages and the container roll-up is at [evidence/issue-2356](issue-2356).
