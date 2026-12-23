# Evidence — issue #2260

- Issue: https://github.com/waigore/footballsim/issues/2260 (container https://github.com/waigore/footballsim/issues/2257)
- PRs: https://github.com/waigore/footballsim/pull/2351 (formal follow-up, merged 2026-12-23, squash `64c1668f`) · merged sim slices: #2295, #2300, #2304, #2307, #2309, #2311, #2313, #2314, #2328, #2334, #2347
- Platform(s) exercised: Linux headless Godot 4.7.2; CI tier-1 constraints/tests and tier-2 gates

## Expected

A-League Men runs as a closed league on its own July–June Australian cycle, with the A-League ladder order, a top-six Finals Series that records Premiers and Champions, a 32-club Australia Cup hosted by the lower-league club before a neutral final, display-only Asian places that skip New Zealand, and visa (5 / under-20 2), roster (18–23, ≥2 GK) and A$3.0m salary-cap rules with one marquee and auto-repair. Formal verification must list the predicates with matching prose, named tier checks, and a resolver proof.

## Proof

### Tests (local on `666c0b96`)

```text
$ gd-tools test --parallel 4 --timeout 500 tests/test_afc_band_geometry.gd \
    tests/test_australia_season.gd tests/test_australia_visa.gd \
    tests/test_conditions_constraints.gd tests/test_season_geometry_constraints.gd
77 passed, 0 failed, 0 skipped (256.18s)
```

### Constraint checks (local on `666c0b96`)

```text
$ python3 tools/constraints/check.py --domain season_geometry --check --plants --alloy tools/formal/season_geometry/model.als --oracle scripts/sim/league/geometry_constraints.gd --print-summary
19 predicates, 19 with tiers, 0 deferred, 17 plants, 1 controls, 9 alloy maps
$ python3 tools/constraints/check.py --domain market --check --plants --alloy tools/formal/market/model.als --oracle scripts/sim/market/market_constraints.gd --print-summary
81 predicates, 81 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps
$ python3 tools/constraints/check.py --all --check
36 registries, 394 facts, 0 pending
```

### Formal predicate map

- `C-GEOM-16` (Tier A): closed league has no promotion/relegation places and never joins a promotion pair.
- `C-GEOM-17` (Tiers A, C): the Australia Cup pool holds 32 clubs and no New Zealand club.
- `C-GEOM-18` (Tiers A, B, C): the live Finals Series bracket, seeding, hosting and single Premiers/Champions record.
- `C-ROLL-01` (Tiers A, C): the Australian cycle rolls over independently of Europe and South America.
- `C-ELIG-19` (Tiers A, B): A-League visa, under-20 visa and roster rules; Tier B seeded repair fuzz.
- `C-ELIG-20` (Tiers A, B): A$3.0m salary cap net of one marquee, repair and settle penalty; Tier B seeded repair fuzz.
- `C-GEOM-21` (Tiers A, B, C): projected Asian places name Australian clubs only, at most two ACLE and one ACL2, with no New Zealand band. The oracle is `GeometryAsiaScopes`, the plant is `new_zealand_asian_band`, the Alloy fact/assert is `ge21` / `C_GEOM_21` with broken variant `nz_asian_band.als`, and the seeded fuzz tail is `tests/test_afc_band_geometry.gd`.

### Wiki and docs

The wiki pages `Season geometry constraints` and `Market constraints` now match the registry rows for `C-GEOM-21`, `C-ELIG-19` and `C-ELIG-20`; `docs/season-geometry-constraints.md` is within the 500-word budget.

## Notes

The A-League simulation slices were merged through the PRs above. The formal follow-up PR #2351 adds `C-GEOM-21` (renumbered clear of Japan's `C-GEOM-19`/`C-GEOM-20`) and the Tier B fuzz tails and refreshes the family counts. All issue tasks finished (code and wiki follow-ups); ready for verification.
