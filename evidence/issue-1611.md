# Evidence — issue #1611

- Issue: https://github.com/waigore/footballsim/issues/1611
- PRs: https://github.com/waigore/footballsim/pull/1619 (open; auto-merge armed)
- Platform(s) exercised: macOS (local Alloy 6.2.0), GitHub Actions (failing run)

## Expected

The scheduled tier-2 gate is green on `main`, including the Tier C Alloy job for
`season_geometry`.

## Failing run

[Run 48910777642](https://github.com/waigore/footballsim/actions/runs/48910777642)
failed only `alloy (season_geometry)`.

```text
FAIL alloy: split_cross_half: did not run: Error
  [ScopeComputer.derive_overall_scope] command C_GEOM_12 could not be solved:
  Syntax error in tools/formal/season_geometry/broken/split_cross_half.als
  at line 35 column 1:
  You must specify a scope for sig "this/League"
```

## Cause and fix

`SplitLeague` extends `League`. The plant's check scoped only `SplitLeague`, so
Alloy could not derive a scope for the parent. The check now includes both:

```text
check C_GEOM_12 for 12 Club, 2 League, 2 SplitLeague
```

## Proof

Local Alloy replay (same command as the CI job):

```text
python3 tools/formal/alloy_check.py --jar .gd-tools/alloy.jar \
  --model tools/formal/season_geometry/model.als \
  --broken-from data/season_geometry_plants.json

alloy: model.als clean and satisfiable; 6 broken variant(s) caught
```

Registry check:

```text
python3 tools/constraints/check.py --domain season_geometry --check \
  --alloy tools/formal/season_geometry/model.als

12 predicates, 12 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
```

## Notes

No wiki rules change. The plant was added with Scotland half-table work (#1601)
and never ran cleanly under Alloy until the parent scope was named.
