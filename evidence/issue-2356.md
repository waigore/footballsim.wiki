# Evidence — issue #2356 (container)

- Issue: https://github.com/waigore/footballsim/issues/2356 — Danish leagues through Betinia Liga + DBU Pokalen + UEFA.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2357 | Wiki: Danish Superliga / Betinia Liga splits, European play-off, DBU Pokalen and UEFA rank-16 | wiki (DR-20261223-01) | [evidence/issue-2357](evidence/issue-2357) |
| #2358 | Data: seed DSL/DSL2, DBP, market rules and windows, migrate DEN UEFA stubs | #2374 | [evidence/issue-2358](evidence/issue-2358) |
| #2359 | Sim: Danish pyramid, 6/6 splits, European play-off, DBU Pokalen, tiebreaks, UEFA DEN access | #2495, #2500, #2502, #2504, #2506, #2507, #2509, #2510 | [evidence/issue-2359](evidence/issue-2359) |
| #2360 | UX: Denmark on every nation, league, play-off, cup and Europe surface | #2511, #2513, #2514 | [evidence/issue-2360](evidence/issue-2360) |

- Platform(s) exercised: desktop 1600×900, phone 390×844/411×914, Linux headless and macOS Godot 4.7, Python seed and constraint tools.

## Expected

Add Denmark as the next licensed nation: 3F Superliga (`DSL`) and Betinia Liga (`DSL2`)
with 22 + 10 full-points 6/6 splits, the dynamic single-leg Superliga European play-off,
the trimmed staggered DBU Pokalen (two-legged QF/SF, Parken final, no Super Cup), Danish
tiebreaks (`away_gf`), live UEFA rank-16 access, and every desktop/mobile surface.

## Proof

### Acceptance

| Container acceptance item | Proof |
|---------------------------|-------|
| Design Record and Design Changelog | [DR-20261223-01](../dr-20261223-01), [Design Records](../design-records), [Design Changelog](../design-changelog) via #2357 |
| Wiki Simulation rules / AI pages updated | [evidence/issue-2357](evidence/issue-2357) — Season, Domestic cups, UEFA, Registration, Finances, Season geometry constraints |
| Playable on desktop and mobile | [evidence/issue-2359](evidence/issue-2359) (splits, play-off, cup, live refill), [evidence/issue-2360](evidence/issue-2360) (desktop + phone captures) |
| UI matches the accepted UX layouts | [evidence/issue-2360](evidence/issue-2360) — 18 Denmark shots, 3D `RULES` chips and host/guest outcomes, dynamic bands and dividers |
| Seed, sim, UX code and tests | #2358 [#2374], #2359 [#2495, #2500, #2502, #2504, #2506, #2507, #2509, #2510], #2360 [#2511, #2513, #2514] |
| Registry lists the predicates and prose mirror matches | [Season-geometry-constraints](../Season-geometry-constraints), `data/season_geometry_constraints.json` / `.md` |
| Named checks exist for the agreed tiers | `tests/test_denmark_split.gd`, `tests/test_denmark_europe.gd`, `tests/test_denmark_cups.gd`, `tests/test_denmark_ux.gd` (37 tests); 28 plants; Alloy split model |
| Resolver proves the invariants | oracle + plants + registry/Alloy lint in CI |

### Formal verification

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --print-summary
27 predicates, 27 with tiers, 0 deferred, 28 plants, 1 controls, 18 alloy maps
$ python3 tools/constraints/check.py --all --check
38 registries, 424 facts, 0 pending
```

`C-GEOM-08` (playoff slot hook for NED/AUT/DEN, dynamic Danish pairing, 7th→8th shift,
walkover, skips), `C-GEOM-12` (DSL and DSL2 6/6 splits; shared Tier C Alloy partition
model) and `C-GEOM-27` (DBU Pokalen round-two separation and two-legged aggregate
resolution) are in the registry with the prose mirror and oracle.

### Wiki rules pages

[Season](../season) §Danish place bands, [Domestic cups](../domestic-cups),
[UEFA](../uefa), [Registration](../registration), [Finances](../finances) and
[Season geometry constraints](../Season-geometry-constraints).
