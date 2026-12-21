# Evidence — issue #2083

- Issue: https://github.com/waigore/footballsim/issues/2083
- PRs: https://github.com/waigore/footballsim/pull/2218 (merged), https://github.com/waigore/footballsim/pull/2220 (merged), https://github.com/waigore/footballsim/pull/2221 (merged), https://github.com/waigore/footballsim/pull/2222 (merged), https://github.com/waigore/footballsim/pull/2224 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on a local Linux worktree; shared match-engine and test-support code only, so desktop and mobile behaviour is unchanged.

## Expected

The six proxy suites (`dugout`, `marking`, `contact`, `pass_volume`, `stamina`, `clip_wait`) drive production narrow doors directly and no longer reference `TestMatchEnvelope` or `TestWatchEnvelope`. `tests/support/watch_envelope.gd` is deleted, and `tests/support/match_envelope.gd` keeps only the watched-match drive-once probe helpers for the three probe suites under 200 lines. Editing each new production sheet selects its test suite through the impact graph; `match_engine.gd` stays at no more than 15 direct suites; the big five stay separate; no hub entries are added; architecture, comment-free and tier-1 CI checks pass.

## Proof

### Logs

```text
$ grep -rln "TestMatchEnvelope\|TestWatchEnvelope" tests/ | sort
tests/support/match_envelope.gd
tests/test_friendlies_flows.gd
tests/test_league_cups.gd
tests/test_league_season.gd

$ ls tests/support/watch_envelope*
ls: cannot access 'tests/support/watch_envelope*': No such file or directory

$ wc -l tests/support/match_envelope.gd
139 tests/support/match_envelope.gd

$ for f in tests/test_dugout_constraints.gd tests/test_marking_constraints.gd \
    tests/test_match_contact_constraints.gd tests/test_pass_volume_constraints.gd \
    tests/test_stamina_law.gd tests/test_clip_wait.gd; do
    printf "%s: " "$f"; grep -c "TestMatchEnvelope\|TestWatchEnvelope" "$f"; done
tests/test_dugout_constraints.gd: 0
tests/test_marking_constraints.gd: 0
tests/test_match_contact_constraints.gd: 0
tests/test_pass_volume_constraints.gd: 0
tests/test_stamina_law.gd: 0
tests/test_clip_wait.gd: 0

$ python3 tools/ci/select_impacted_tests.py scripts/sim/match_engine/dugout_sheet/match_dugout_sheet.gd
tests/test_dugout_constraints.gd
tests/test_marking_constraints.gd

$ python3 tools/ci/select_impacted_tests.py scripts/sim/match_engine/contact_sheet/match_contact_sheet.gd
tests/test_match_contact_constraints.gd

$ python3 tools/ci/select_impacted_tests.py scripts/sim/match_engine/cadence_sheet/match_cadence_sheet.gd
tests/test_pass_volume_constraints.gd

$ python3 tools/ci/select_impacted_tests.py scripts/sim/match_engine/stamina_sheet/match_stamina_sheet.gd
tests/test_stamina_law.gd

$ python3 tools/ci/select_impacted_tests.py scripts/sim/match_engine/match_engine.gd | wc -l
15

$ gd-tools test tests/test_dugout_constraints.gd tests/test_marking_constraints.gd
Total 20  Passed 20  Failed 0

$ gd-tools test tests/test_clip_wait.gd
Total 6  Passed 6  Failed 0

$ gd-tools test tests/test_pass_volume_constraints.gd
Total 13  Passed 13  Failed 0

$ gd-tools test tests/test_stamina_law.gd
Total 31  Passed 31  Failed 0

$ gd-tools test tests/test_match_contact_constraints.gd
Total 26  Passed 26  Failed 0

$ gd-tools test --timeout 240 tests/test_league_cups.gd
Total 27  Passed 27  Failed 0  (97.25s)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1104 in-scope .gd files are comment-free.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (911 .gd files, 4 hubs)

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 9 files (max 64), 1562 churn (max 2880), 20 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes

All five pull requests merged with every required tier-1 check green (including the three-shard tests gate). The 20-suite impacted run was also exercised locally: 995 tests passed and `test_league_cups` passed alone in 97.25 s after hitting the local 240 s cap under parallel load. Formal verification is N/A (behaviour-neutral extraction and test folds; no constraint predicates changed).
