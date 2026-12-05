# Evidence — #1193 Formal verification: live-attrs domain

Landed in [#1201](https://github.com/waigore/footballsim/pull/1201) (merged).

## Predicates

| ID | Meaning | Tiers |
|----|---------|-------|
| C-ATTR-01 | The live face bar is the locked blend of the sheet, with a stored-bar fallback. | A, B |
| C-ATTR-02 | Every live bar stays inside its sub-stat envelope and the 1–99 card range. | A, B |
| C-ATTR-03 | The specialist multiplier stays in 0.88–1.12 and prices a team-average shooter at par. | A, B |
| C-ATTR-04 | The AI shot gate splits at 16 m (finishing vs long-shot blend). | A, B |

## Files

- Registry: `data/live_attrs_constraints.json`; mirror: `data/live_attrs_constraints.md`.
- Plants: `data/live_attrs_plants.json`.
- Runtime oracle: `scripts/sim/match_engine/attr_live_constraints.gd` (rides the
  squad build and the shot behind a test-only switch).
- CLI: `tools/check_live_attrs_constraints.py`, joined to `constraints-lint`.

## Proof

```
python tools/check_live_attrs_constraints.py --check --plants --oracle \
  scripts/sim/match_engine/attr_live_constraints.gd
python tools/run_constraints_lint.py     # 25 domains pass
python tools/check_constraints_all.py --check   # 25 registries, 259 facts, 0 pending
gd-tools test tests/test_live_attrs_constraints.gd tests/test_constraint_registry.gd   # 16 passed
```

Includes six must-catch plants and one must-miss control, plus a 64-sheet seeded
fuzz across all four scopes.
