# Evidence — issue #2080

- Issue: https://github.com/waigore/footballsim/issues/2080
- PRs: https://github.com/waigore/footballsim/pull/2140 (open)
- Platform(s) exercised: headless Godot 4.7.2 on a local Linux worktree; shared match-engine geometry only, so desktop and mobile behaviour is unchanged.

## Expected

`tests/test_pitch_geometry.gd` drives pitch geometry through production sheets with no `TestMatchEnvelope` or `MatchEngine` reference; the seeded-match reproducibility check moves to `tests/test_engine_rules.gd`; and the dead `settle_watch` / `stats_*` helpers plus the migrated `pitch_*` helpers leave `tests/support/match_envelope.gd`.

## Proof

### Logs

```text
$ gd-tools test --timeout 120 tests/test_pitch_geometry.gd tests/test_engine_rules.gd
Total 80  Passed 80  Failed 0

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1030 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 695 churn (max 2880), 16 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/select_impacted_tests.py --base origin/main \
    scripts/sim/match_engine/pitch_sheet/match_pitch_sheet.gd \
    tests/test_pitch_geometry.gd
... tests/test_pitch_geometry.gd

$ grep -nE "TestMatchEnvelope|MatchEngine" tests/test_pitch_geometry.gd
(no matches)
```

## Notes

- This pass covers the pitch-geometry narrow door and dead-code sweep in #2080: `MatchPitchSheet` now owns the in-flight ball reach/intercept and defensive-line queries with explicit inputs, and `tests/test_pitch_geometry.gd` tests them directly alongside `PitchQueries`.
- Remaining parts of #2080 (restart kicks, knockout decider, bench/injury narrow doors) are still open; the issue stays `todo` until they land and PR #2140 merges.
- Formal verification is N/A for this behaviour-neutral extraction.
