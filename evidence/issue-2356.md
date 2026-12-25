# Evidence — issue #2356 (container)

- Issue: https://github.com/waigore/footballsim/issues/2356 — Danish leagues through Betinia Liga + DBU Pokalen + UEFA.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2357 | Wiki: Danish Superliga / Betinia Liga splits, European play-off, DBU Pokalen and UEFA rank-16 | wiki (DR-20261223-01) | [evidence/issue-2357](evidence/issue-2357) |
| #2358 | Data: seed DSL/DSL2, DBP, market rules and windows, migrate DEN UEFA stubs | [#2374](https://github.com/waigore/footballsim/pull/2374), [#2522](https://github.com/waigore/footballsim/pull/2522) | [evidence/issue-2358](evidence/issue-2358) |
| #2359 | Sim: Danish pyramid, 6/6 splits, European play-off, DBU Pokalen, tiebreaks, UEFA DEN access | [#2495](https://github.com/waigore/footballsim/pull/2495), [#2500](https://github.com/waigore/footballsim/pull/2500), [#2502](https://github.com/waigore/footballsim/pull/2502), [#2504](https://github.com/waigore/footballsim/pull/2504), [#2506](https://github.com/waigore/footballsim/pull/2506), [#2507](https://github.com/waigore/footballsim/pull/2507), [#2509](https://github.com/waigore/footballsim/pull/2509), [#2510](https://github.com/waigore/footballsim/pull/2510), [#2516](https://github.com/waigore/footballsim/pull/2516) | [evidence/issue-2359](evidence/issue-2359) |
| #2360 | UX: Denmark on every nation, league, play-off, cup and Europe surface | [#2511](https://github.com/waigore/footballsim/pull/2511), [#2513](https://github.com/waigore/footballsim/pull/2513), [#2514](https://github.com/waigore/footballsim/pull/2514) | [evidence/issue-2360](evidence/issue-2360) |

- Platform(s) exercised: desktop 1600×900, phone 390×844/411×914, Linux headless Godot 4.7, Python seed and constraint tools.

## Expected

Add Denmark as the next licensed nation: 3F Superliga (`DSL`) and Betinia Liga (`DSL2`)
with 22 + 10 full-points 6/6 splits, the dynamic single-leg Superliga European play-off,
the trimmed staggered DBU Pokalen (two-legged QF/SF, Parken final, no Super Cup), Danish
tiebreaks (`away_gf`), live UEFA rank-16 access, and every desktop/mobile surface.

## Proof

All four sub-issues are closed after review. The earlier container return was for two
later-fixed gaps: custom-league templates rejecting `away_gf` (#2522) and Danish cup
geometry SQL inside loops (#2516). Both now pass on current `main`.

### Acceptance

| Container acceptance item | Proof |
|---------------------------|-------|
| Design Record and Design Changelog | [DR-20261223-01](../dr-20261223-01), [Design Records](../design-records), [Design Changelog](../design-changelog) via #2357 |
| Wiki Simulation rules / AI pages updated | [evidence/issue-2357](evidence/issue-2357) — Season, Domestic cups, UEFA, Registration, Finances, Season geometry constraints |
| Playable on desktop and mobile | [evidence/issue-2359](evidence/issue-2359) (splits, play-off, cup, live refill), [evidence/issue-2360](evidence/issue-2360) (desktop + phone captures) |
| UI matches the accepted UX layouts | [evidence/issue-2360](evidence/issue-2360) — 18 Denmark shots, `RULES` chips and host/guest outcomes, dynamic bands and dividers |
| Seed, sim, UX code and tests | #2358 [#2374, #2522], #2359 [#2495, #2500, #2502, #2504, #2506, #2507, #2509, #2510, #2516], #2360 [#2511, #2513, #2514] |
| Registry lists the predicates and prose mirror matches | [Season-geometry-constraints](../Season-geometry-constraints), `data/season_geometry_constraints.json` / `.md` |
| Named checks exist for the agreed tiers | Danish seed/split/europe/cup/UX suites plus custom-league template tests; 28 plants; Alloy split model |
| Resolver proves the invariants | oracle + plants + registry/Alloy lint in CI |

### Re-check on main `14cbde53` (2026-12-25)

```text
$ python3 tools/seed/seed.py pl-snapshot verify
seed: 109 competitions, 2387 clubs, 47178 players, ... db_version '80' ...
verify: OK

$ python3 tools/lint/lint_sql_loops.py
lint_sql_loops OK (no sim/data loops query SQLite).

$ python3 tools/lint/lint_query_ceilings.py
Query ceiling guard OK.

$ python3 tools/lint/lint_market_rows.py
market rows: OK (109 seeded competitions)

$ gd-tools test tests/test_denmark_seed.gd tests/test_denmark_split.gd \
    tests/test_denmark_europe.gd tests/test_denmark_cups.gd \
    tests/test_denmark_ux.gd tests/test_custom_competition_templates.gd
[OK] All 53 test(s) passed.
```

`docs/data.md` lists Denmark (`DSL`/`DSL2` plus 58-club `DBP`). `docs/requirements.md`
still names twenty-six shipped pyramids, which includes Denmark.

### Formal verification

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
27 predicates, 27 with tiers, 0 deferred, 28 plants, 1 controls, 18 alloy maps
$ python3 tools/constraints/check.py --domain uefa_access --check --plants --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 9 alloy maps
$ python3 tools/constraints/check.py --domain market --check --plants --print-summary
83 predicates, 83 with tiers, 0 deferred, 73 plants, 1 controls, 41 alloy maps
$ python3 tools/constraints/check.py --all --check
38 registries, 425 facts, 0 pending
```

`C-GEOM-08` (playoff slot hook for NED/AUT/DEN, dynamic Danish pairing, 7th→8th shift,
walkover, skips), `C-GEOM-12` (DSL and DSL2 6/6 splits; shared Tier C Alloy partition
model) and `C-GEOM-27` (DBU Pokalen round-two separation and two-legged aggregate
resolution) are in the registry with the prose mirror and oracle. UEFA access and
market (`C-DATA-01`) checks also pass.

### Wiki rules pages

[Season](../season) §Danish place bands, [Domestic cups](../domestic-cups),
[UEFA](../uefa), [Registration](../registration), [Finances](../finances) and
[Season geometry constraints](../Season-geometry-constraints).

## Notes

Ready for container verification. Every sub-issue is closed, the wiki follow-ups are
live, and the two review blockers are gone on current main.
