# Evidence — issue #2656

- Issue: https://github.com/waigore/footballsim/issues/2656
- PRs: https://github.com/waigore/footballsim/pull/2657 (merged `50e2dbe7`)
- Platform(s) exercised: headless Godot 4.7.2 (local); GitHub Actions tier-2 `tests-full shard 5/8` artifact

## Expected

The scheduled tier-2 gate on `main` is green again: the full suite shards, coverage gate, census, formal checks, fuzz, and e2e jobs pass after the stale season-geometry predicate count is synced.

## Proof

### Source failure

Run: https://github.com/waigore/footballsim/actions/runs/51897071399 — only `tests-full shard 5/8` failed (`coverage-gate` skipped); all other tier-2 jobs passed.

```text
✗ test_conditions_constraints.test_every_family_shares_one_count:
season_geometry counted 28 predicates, not 27; season_geometry left a predicate unchecked

✗ test_conditions_constraints.test_one_domain_base_reports_under_its_slug:
the hyphenated domain read another registry (expected 27, actual 28)
```

The `season_geometry` registry gained `C-GEOM-30` (the SPFL lower play-off geometry) in PR #2648, taking the predicate total from 27 to 28. Both assertions in `tests/test_conditions_constraints.gd` still read 27.

### Local verification after the fix

```text
$ gd-tools test --suite test_conditions_constraints --timeout 240
Test Results: Total 21 | Passed 21 | Failed 0 | Skipped 0
[OK] All 21 test(s) passed.
```

### Merge gate

PR #2657 updated the two count assertions, passed all required checks, and merged as `50e2dbe7`. The next scheduled tier-2 run on `main` confirms the gate green.
