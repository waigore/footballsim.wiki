# Evidence — issue #2081

- Issue: https://github.com/waigore/footballsim/issues/2081
- PRs: https://github.com/waigore/footballsim/pull/2123 (merged)
- Platform(s) exercised: headless Godot 4.7.2 CI on Ubuntu and a local Linux worktree; shared simulation code only, so desktop and mobile behaviour is unchanged.

## Expected

Pure keeper-control and duel/header/foul resolution formulas live in production narrow sheets (`MatchKeeperSheet`, `MatchDuelSheet`), `tests/test_attributes.gd` calls those sheets (plus the existing pricing/player/stats sheets) directly, and `tests/support/attr_envelope.gd` is deleted so editing either new sheet selects `test_attributes.gd` in tier 1.

## Proof

### Logs

```text
$ python3 tools/ci/select_impacted_tests.py --base origin/main \
    scripts/sim/match_engine/keeper_sheet/match_keeper_sheet.gd \
    scripts/sim/match_engine/duel_sheet/match_duel_sheet.gd
tests/test_attributes.gd

$ grep -nE "TestAttrEnvelope|TestMatchEnvelope|MatchEngine" tests/test_attributes.gd
(no matches)

$ test ! -e tests/support/attr_envelope.gd && echo deleted
deleted

$ wc -l scripts/sim/match_engine/keeper_sheet/match_keeper_sheet.gd \
        scripts/sim/match_engine/duel_sheet/match_duel_sheet.gd
  119 scripts/sim/match_engine/keeper_sheet/match_keeper_sheet.gd
  238 scripts/sim/match_engine/duel_sheet/match_duel_sheet.gd

$ python3 tools/lint/lint_no_comments.py
All 1026 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 11 files (max 64), 1632 churn (max 2880), 19 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

PR #2123 run 50629529980 checks (all green):

```text
static-lints      pass   55s
constraints-lint  pass    9s
build             pass   25s
tests             pass   6m0s   [OK] All 1051 test(s) passed.
e2e-smoke         pass   2m45s
ux-vlm            pass   11s
ai-bench-report   pass   14m11s
automerge         pass    5s
```

`tests/test_attributes.gd` was selected in the 1051-test impacted run, and
`match_engine.gd` remains within the 15 direct-suite cap with the big five
suites still separate (static-lints `--require-rules-tests` passed).

## Notes

- `tests/support/attr_envelope.gd` and its `.uid` file are deleted; `tests/test_attributes.gd` tests `MatchKeeperSheet`, `MatchDuelSheet`, `MatchPricingSheet`, `MatchAIShots`, `MatchPlayer` and `MatchBall` directly.
- Formal verification is N/A for this behaviour-neutral extraction, and the wiki rules were already specified ([DR-20261210-05](dr-20261210-05)).
- The PR was rebased onto main (bringing the `lineup: 12` conditions tally fix) and all required checks passed before squash merge.
