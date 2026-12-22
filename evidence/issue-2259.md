# Evidence — issue #2259

- Issue: https://github.com/waigore/footballsim/issues/2259 (container https://github.com/waigore/footballsim/issues/2257)
- PRs: https://github.com/waigore/footballsim/pull/2295 (seed, market rules, region, `docs/data.md`) · https://github.com/waigore/footballsim/pull/2298 (C-GEOM-16 / C-GEOM-17 geometry predicates)
- Platform(s) exercised: desktop (macOS headless Godot 4.7 + Python seed tools); the seed is shared by every platform

## Expected

Seed A-League Men (`ALM`, 12 clubs, real 2026/27 fixture), the 32-club Australia Cup (`AUC`) pool without New Zealand clubs or Western United, Australian market rules, the Asia-Oceania region, a `db_version` bump, and formal predicates for the closed league, its finals block and the cup pool.

## Proof

### Snapshot verify (main @ 70d1cc54)

```text
seed: 92 competitions, 2124 clubs, 41895 players, ... 'db_version': '72', ... 'competition_ids': '...,ALM,AUC'
verify: OK
```

### Seed facts (SQLite on main)

```text
ALM clubs            12
ALM squad size       24–26 players per club (bootstrap registers 18–23 with ≥2 GK)
ALM fixtures         156, first kickoff 2026-10-16
Western United       not seeded
```

### Tests (`tests/test_australia_seed.gd` on main)

```text
test_the_seed_ships_a_closed_twelve_club_a_league
test_the_finals_block_is_the_six_club_series
test_every_a_league_squad_is_registrable
test_the_australia_cup_seeds_thirty_two_without_new_zealand
test_the_australian_market_rows_ship
[OK] All 5 test(s) passed.
```

### Formal verification

```text
$ python3 tools/constraints/domain_season_geometry.py --check --print-summary
17 predicates, 17 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.
```

- **C-GEOM-16:** a closed league declares no promotion, relegation, play-off, play-out or floor places. It is the only tier in its country chain, and its `finals` block is the six-club series (EF 3v6 / 4v5, two-leg SF, single-leg GF).
- **C-GEOM-17:** where `AUC` is seeded, 32 clubs enter the round of 32 and no New Zealand club enters.
- The squad-registrability invariant (18–23 / ≥2 GK) is checked by `test_every_a_league_squad_is_registrable`. The market C-ELIG-19 visa/roster predicate on `#2260` enforces it live.

## Notes

- `docs/data.md` was restructured so the Australia line fits under the `docs-lint` 500-word gate (CI green on #2295).
- No test suite added a direct consumer to `LeagueRules` / `LeagueTiers`.
- The wiki rules came from `#2258` (DR-20261222-03).
