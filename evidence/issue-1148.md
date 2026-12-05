# Evidence — issue #1148

- Issue: https://github.com/waigore/footballsim/issues/1148
- PRs: https://github.com/waigore/footballsim/pull/1167 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim + registry tooling.

## Expected

One clean `MatchMovementParams` constant surface with no behavioural drift on
extraction, and a `match_movement` constraint domain (registry, prose mirror,
plant corpus, runtime oracle, seeded fuzz) registered and green, with zero
per-frame cost when the oracle is disabled.

## Proof

### Zero drift
48,000 shape-target rows (8 seeds × 6 formations × 2 teams × 5 lever combos × 5
ball latitudes × every outfielder) captured before and after the constant
extraction are **byte-identical** (`diff` empty).

### Domain green
```text
$ python3 tools/run_constraints_lint.py
All 23 domains and the cross-domain pass passed.
$ python3 tools/check_match_movement_constraints.py --check --print-summary
10 predicates, 4 with tiers, 6 deferred
$ python3 tools/check_match_movement_constraints.py --plants --print-summary
5 plants, 1 controls
```

### Tier A + Tier B
`tests/test_match_movement_constraints.gd` (registry shape, formation clustering
over all 12 formations, clean-shape reports nothing, every plant driven,
disabled-oracle costs nothing) and `tests/test_match_movement_fuzz.gd` (40 seeded
scenarios + plant corpus). A disabled oracle returns `skipped` with no work.

## Notes

The runtime oracle audits four hard structural facts (`C-MOVE-01..04`) and
defers the six windowed band facts (`C-MOVE-05..10`) to the hills evaluator.
The oracle is a test-only `enabled` switch dispatched beside the shape audit.
