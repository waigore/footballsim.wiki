# Evidence — issue #672

- Issue: https://github.com/waigore/footballsim/issues/672
- PRs: https://github.com/waigore/footballsim/pull/695 (merged 2026-11-29)
- Platform(s) exercised: sim-side only (no new chrome); checker + GDScript suites on macOS arm64, and CI tier 1 (ubuntu) + tier 2 (ubuntu).

## Expected

- Behavior playable on desktop and mobile (sim-side, no new chrome)
- Registry lint passes; prose mirror matches
- Planted membership / access breaches trip named predicates
- Wiki updated (season-geometry constraints + Season / UEFA / cups cross-links)
- Formal verification: registry lists the predicates; named checks exist for the agreed tiers; the resolver proves the invariants in CI or a documented harness

## Proof

### Registry and checker

```text
$ python tools/check_season_geometry_constraints.py --self-test
self-test: the bad registry, plant, oracle and model shapes were caught

$ python tools/check_season_geometry_constraints.py --check --print-summary
5 predicates, 5 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_season_geometry_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 6 plants, 1 controls, 5 alloy maps

$ python tools/check_season_geometry_constraints.py --alloy tools/formal/season_geometry/model.als
alloy drift: ok
```

The plants cover each named predicate (membership count, second live European
entry, out-of-pyramid club, unbalanced pyramid, cup double entry) plus one
must-miss control, and each catch plant maps to a broken Alloy variant.

### GDScript tiers

```text
$ gd-tools test tests/test_season_geometry_constraints.gd tests/test_season_geometry_fuzz.gd
Total 16, Passed 16, Failed 0

  - clean registry: 5 predicates, 5 with tiers, 0 deferred
  - every scope (league, europe, pyramid, cup) green on a clean PL+CH season
  - each hand-written breach and each plant corpus entry reports its named id
  - the control plant is never mistaken for a catch
  - a settled multi-tier season keeps the membership invariants
  - the audit hook skips when idle and runs when enabled
  - the Tier B fuzz keeps the invariants across 30 seeded balanced swaps and
    catches a lopsided move
```

### Lints

`lint_docs_words`, `lint_no_comments`, `lint_arch`, `lint_tools_hygiene` and
`select_impacted_tests --check-complete` all pass.

## Notes

The Tier C Alloy model and its five broken variants run on CI tier 2 against the
pinned Alloy 6.2.0 jar (`tools/check_alloy.py --broken-from
data/season_geometry_plants.json`); the drift gate that the model declares every
tier-C id runs in tier 1. The settle/rollover dispatch hook and cross-domain
citation resolution stay with #676, as the issue's seam says.

## Re-verification (2026-11-29)

Re-ran the proof on `main` at `6472b1d`:

```text
$ python3 tools/check_season_geometry_constraints.py --self-test
self-test: the bad registry, plant, oracle and model shapes were caught
$ python3 tools/check_season_geometry_constraints.py --check --print-summary
5 predicates, 5 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_season_geometry_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 6 plants, 1 controls, 5 alloy maps
$ python3 tools/check_season_geometry_constraints.py --oracle scripts/sim/league/geometry_constraints.gd
$ python3 tools/check_season_geometry_constraints.py --alloy tools/formal/season_geometry/model.als
$ gd-tools test tests/test_season_geometry_constraints.gd tests/test_season_geometry_fuzz.gd
[OK] All 16 test(s) passed.
```
