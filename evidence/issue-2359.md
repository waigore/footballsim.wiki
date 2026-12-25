# Evidence — issue #2359

- Issue: https://github.com/waigore/footballsim/issues/2359 (container https://github.com/waigore/footballsim/issues/2356)
- PRs (all merged): [#2495](https://github.com/waigore/footballsim/pull/2495) splits, [#2500](https://github.com/waigore/footballsim/pull/2500) DBU Pokalen pool/draw/legs, [#2502](https://github.com/waigore/footballsim/pull/2502) `C-GEOM-27`, [#2504](https://github.com/waigore/footballsim/pull/2504) entries map, [#2506](https://github.com/waigore/footballsim/pull/2506) play-off/picks, [#2507](https://github.com/waigore/footballsim/pull/2507) settle hook, [#2509](https://github.com/waigore/footballsim/pull/2509) jobs/academy, [#2510](https://github.com/waigore/footballsim/pull/2510) pool top league, [#2516](https://github.com/waigore/footballsim/pull/2516) batched Danish cup geometry SQL
- Rules: [DR-20261223-01](dr-20261223-01); wiki work on #2357
- Platform(s) exercised: Linux headless Godot 4.7 (CI), macOS Godot 4.7 local, Python constraint tools

## Expected

Simulate Danish football: 3F Superliga (`DSL`) and Betinia Liga (`DSL2`) with 22 + 10
full-points 6/6 splits, the dynamic European play-off, the trimmed 58-club DBU Pokalen
with two-legged quarter- and semi-finals, Danish tiebreaks, promotion/relegation and live
UEFA rank-16 places from season two.

## Proof

### Tests

```text
$ gd-tools test tests/test_denmark_split.gd tests/test_denmark_europe.gd tests/test_denmark_cups.gd
[OK] 30 passed (11 split, 9 Europe, 10 cup)

$ gd-tools test --parallel 4 tests/test_season_geometry_constraints.gd tests/test_austria_europe.gd \
    tests/test_austria_split.gd tests/test_uefa_live_access.gd tests/test_competition_projection.gd \
    tests/test_competition_projection_rollover.gd tests/test_league_cups.gd tests/test_league_rules.gd
[OK] 199 passed

$ python tools/lint/lint_sql_loops.py --self-test && python tools/lint/lint_sql_loops.py
lint_sql_loops self-test OK.
lint_sql_loops OK (no sim/data loops query SQLite).

$ python tools/lint/lint_query_ceilings.py
Query ceiling guard OK.
```

Covered behaviour:

- `DSL` and `DSL2` MD 22 6/6 splits install 60 post-split fixtures over 10 matchdays, keep
  every point, pin bands on points crossing, and use `split_lock_dsl` / `split_lock_dsl2`;
  reopen recovers from the lock, archive clear drops both, and the split oracle catches a
  missing lock and a cross-band fixture.
- `DanishEuropePlayoff` pairing across every cup-winner finish at frozen rank 16 (1st–3rd
  → 4th hosts 7th, 4th–6th → 3rd hosts 7th, 7th → 3rd hosts 8th, 8th–12th/DSL2/stub →
  3rd hosts 7th, cup off → 4th hosts 7th), walkover when 1st–6th are all taken (7th, or 8th
  when 7th is taken), single leg at the host, and skipped reasons `UEFA OFF` and
  `NO CONTINENTAL SLOT AT THIS RANK`.
- DBU Pokalen pool stays `R1 = 52` and `R2 = 6` across the cup-holder swap (DSL2, DSL
  bottom-six or stub holder) with zero duplicate entries; round two draws no current
  Superliga pair; two-legged QF/SF resolve on aggregate with a level aggregate going to a
  shoot-out; the oracle names broken round-two, single-leg and wrong aggregate ties.
- Live refill: `LeagueEuropeEntries.regenerate` puts the DSL champion in `UCL Q2CH`, the
  DBU Pokalen winner in `UEL Q2`, and the runner-up plus play-off winner in `UECL Q2MP`
  with the agreed sources (`DSL 1ST`, `DBU POKALEN WINNER`, `ECL PLAY-OFF WINNER`).

### Formal verification

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
27 predicates, 27 with tiers, 0 deferred, 28 plants, 1 controls, 18 alloy maps
$ python3 tools/constraints/check.py --all --check
38 registries, 425 facts, 0 pending
```

- `C-GEOM-08`: the `playoff` slot now names the Netherlands, Austria and Denmark; the
  Danish dynamic pairing, cup-winner 7th→8th shift, walkover and skip rules are checked by
  `GeometryEuropeScopes.danish_faults` and named cases in `tests/test_denmark_europe.gd`.
- `C-GEOM-12`: `GeometrySplitScopes._denmark` proves both six-and-six splits after
  matchday 22 (disjoint bands, 10 rounds, two meetings per pair, band-locked order).
- `C-GEOM-27`: the new predicate proves DBU Pokalen round-two separation (no current-season
  Superliga tie) and two-legged aggregate resolution without an away-goals tiebreak; Tier A
  oracle plus two planted defects in `data/season_geometry_plants.json`.
- Tier C Alloy for `C-GEOM-12` stays the shared split-partition model
  (`tools/formal/season_geometry/model.als` and broken `split_cross_half`).

## Notes

Re-verified on 2026-12-25 against `main` `9e3d3d07`: the SQL-in-loop failure in
`GeometryDanishCup` was fixed by #2516 (batched leg counts); the SQL-loop and query-ceiling
lints pass and the Danish sim, geometry and UEFA suites above are green.

The 5 fixture split, play-off, cup-bracket and Europe UI surfaces are proven on UX
(#2360) with screenshots under [evidence/issue-2360](issue-2360). Wiki rules and the new
`C-GEOM-27` wording live under [Season-geometry-constraints](../Season-geometry-constraints).
