# Evidence — issue #1439

- Issue: https://github.com/waigore/footballsim/issues/1439
- PRs: https://github.com/waigore/footballsim/pull/1447, https://github.com/waigore/footballsim/pull/1448
- Platform(s) exercised: Linux headless (Godot 4.7.2), GitHub Actions

## Expected

The scheduled tier-2 gate is green on `main`: four full-suite shards, the merged
90% coverage gate, census, movement-final, ux-vlm-catalogue, the Tier B fuzzers
and the Tier C Alloy checks.

## Proof

The failing run (48206552805) named four asserts. Two merges after that run
explained them:

| Cause | Fix |
|-------|-----|
| Portugal (#1404) grew the seed to 49 competitions / nine associations; `test_pl_stats` (21) and `test_market_sandbox` (8) kept the old counts | #1447 updates both counts; the drawer count was already fixed on main by #1442 |
| Academies (#1418) seed youth who outrank seniors; market fixtures and the fuzz pool picked players by OVR alone, grabbed contract-less academy players and got `ACADEMY_PLAYER` refusals | #1448 filters the fixtures and the fuzz pool to `roster = 'senior'` |

Full local gate on the merged tree:

```text
Coverage: 90.4% lines, 89.6% branches
3425 total  |  3423 passed  |  2 failed (suite-process timeouts)
```

The two misses are 600 s suite-process timeouts on a 4-core box shared with other
suite runs (`test_market_sandbox`, `test_season_rollover_cups`). Both suites pass
when run alone; `test_market_sandbox` only misses its CPU-budget asserts (season
verb 29 s against a 10 s budget on this hardware), which the tier-2 runner passes.

PR checks (tier 1) were green on both PRs:

```text
static-lints pass | constraints-lint pass | tests pass | build pass
e2e-smoke pass | ai-bench-report pass | ux-vlm pass
```

## Notes

No production code changed. The scheduled tier-2 run after the squash merges is
the final confirmation; this page records the local gate and the PR checks.
