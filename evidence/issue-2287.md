# Evidence — issue #2287

- Issue: https://github.com/waigore/footballsim/issues/2287 (container https://github.com/waigore/footballsim/issues/2285)
- PRs: https://github.com/waigore/footballsim/pull/2335 (KL1/KL2 rules templates, South Korea name pool) · https://github.com/waigore/footballsim/pull/2341 (seed, Korea Cup, market rules, tier chain, region, `docs/data.md`)
- Rules: [DR-20261222-08](dr-20261222-08) (wiki step #2286)
- Platform(s) exercised: desktop (Linux headless Godot 4.7 + Python seed tools); the seed is shared by every platform

## Expected

Seed K League 1 (12 clubs, 33 + 5 split) and K League 2 (14 clubs, 39 matchdays, closed floor) for a February–November 2026 season, the 62-club Korea Cup over K3/K4 stubs, Korean youth names, KFA windows, K1 5 / K2 4 matchday foreign caps, prize pools, South Korea in Asia-Oceania, and one `db_version` bump (73 → 74).

## Proof

### Snapshot verify

```text
seed data/pl_seed.sqlite: 99 competitions, 2274 clubs, 44851 players, db_version 74
verify: OK
```

### Seed facts (SQLite)

```text
KL1 clubs 12, fixtures 198 (33 pre-split rounds), 2026-02-28..2026-11-22, home 16/17 each
KL2 clubs 14, fixtures 273 (39 rounds), 2026-02-28..2026-11-22, home 19/20 each
KORC R1 36 stubs / R2 14 KL2 / R3 8 KL1 (2025 5th-12th) / R16 4 (Jeonbuk, Daejeon, Gimcheon, Pohang)
prize.pool KL1 8000000 · KL2 1500000 · prize.cup KORC 800000
registration.matchday_non_eu_cap KL1 5 · KL2 4; windows KOR (KFA) 06-20..07-20, 01-01..03-26
sheet squads: 10 KL1 + 2 KL2 clubs from fc_sheet.csv, 312/312 cards matched
```

### Tests

```text
tests/test_korea_seed.gd (4 tests) + test_market_windows: [OK] 18 passed
pl_seed, ui_league_drawer, league_sheets, pl_stats: passed locally
test_jobs (Korean manager name pool) green in CI on #2335 (19 suites)
```

### Formal verification

```text
$ python3 tools/constraints/run_constraints_lint.py
All 36 domains and the cross-domain pass passed.
```

## Notes for Sim (#2288)

- `korea` is not in `SeasonHemisphere.CYCLES` yet; KL1/KL2 fall back to the Asia-Oceania region cycle until Sim registers it.
- `korea_playoff` has no runner and no `GeometryPyramidScopes` balance entry (KL2 reads 2 up vs KL1 1 down). The ladder and cross-tier ties (foreign cap 4) live in KL2 `rules.playoff`.
- The runtime calendar builds a double round robin; Sim must add the KL1 triple round robin + split and the KL2 39-round schedule.
- `LadderTiebreak` has no `h2h_gf` key; lots seed is `<comp>_LOTS`.
- KORC entry roles R1/R2/R3/R16 are not yet in the cup runners or `CountryCupPools`.
- Incheon United, Bucheon FC 1995 and twelve KL2 clubs are synthesized (the sheet carries the 2025 K League 1 only).
- Short names `K1 LEAGUE`/`K2 LEAGUE` keep chips distinct; KORC/KL narrow labels are left to UX #2289.
