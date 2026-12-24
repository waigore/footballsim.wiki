# Evidence — issue #2455

- Issue: https://github.com/waigore/footballsim/issues/2455
- PR: https://github.com/waigore/footballsim/pull/2461 (merged `79c01971`)
- Platform(s) exercised: CI Linux (GitHub Actions tier 2, Godot 4.7.2) and local Linux

## Expected

Scheduled tier-2 gate green on `main`: full suite shards, merged 90% coverage,
census, movement-final, UX VLM catalogue, fuzz, SQL loops, query ceilings /
ratchet, tier-2 e2e and Alloy checks all pass.

## Failure and cause

Failed run: https://github.com/waigore/footballsim/actions/runs/51512291586 on `main` (`5ce63129`).
Only `tests-full shard 6/6` failed, with one test:

```text
✗ test_custom_competition_schema.test_each_league_rule_names_its_field:
belongs to Scotland not reported: link.parent: SCH is not the bottom tier of a
shipped pyramid | participants[1].claim: SCO-STE1 still plays in SCH, which
stays active in this pyramid | ...
```

The schema test's wrong-country fixture attached an English league below `SCH`.
Scotland now runs four tiers (`SPL`, `SCH`, `SL1`, `SL2`), so `SCH` is no
longer the bottom tier and validation failed at the bottom-tier check before
reaching the country check.

## Fix and proof

- PR #2461 (merged `79c01971`) points the fixture at `SL2`, Scotland's current
  bottom tier, so the country mismatch is reported as the test expects.
- Local suite after the fix:

```text
tests/test_custom_competition_schema.gd: 17 total, 17 passed, 0 failed, 0 skipped
[OK] All 17 test(s) passed.
```

- PR checks on #2461 all passed: `static-lints`, `constraints-lint`, `build`,
  `tests shard 1/1`, `tests-plan`, `e2e-smoke`, `ux-vlm`, `ai-bench-report`,
  `automerge`.
- Tier-2 run on merged `main` (`79c01971`):
  https://github.com/waigore/footballsim/actions/runs/51528204317 — all jobs
  succeeded, including `tests-full shard 1-6/6` (926 tests passed), merged
  coverage gate, census, movement-final, ux-vlm-catalogue, fuzz shards,
  SQL loops, query ceilings / ratchet, tier-2 e2e and every Alloy domain.

## Notes

The only tier-2 failure from the scheduled run is fixed and merged, and the
full tier-2 gate is green on `main`. No other issue tasks were listed on #2455.
