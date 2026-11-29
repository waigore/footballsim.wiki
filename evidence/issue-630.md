# Evidence — issue #630 (CI tier 2 gate failed on main)

- Issue: https://github.com/waigore/footballsim/issues/630
- Failed run: https://github.com/waigore/footballsim/actions/runs/46229409439
  (`tests-full`: 1 failed, 1548 passed)
- PR: https://github.com/waigore/footballsim/pull/633 (merged)
- Platform(s) exercised: headless desktop (Godot 4.7.2). The skip path is
  shared code; no mobile-only branch changed.

## Expected

The tier 2 gate passes on `main`. The one failing case was
`tests/test_match_mode.gd:193` — "the skip stayed armed past the whistle".

## Cause

`MatchPlayback.advance_skip()` re-checked the break phase only at the top of its
tick loop. When the tick that crossed the half-time whistle was also the tick
that spent `SKIP_BUDGET_USEC`, the budget return fired first: the match stopped
at half time, but `skip_armed` stayed true. The next SKIP press was then eaten
disarming a skip that no longer existed.

That is why it only failed under CI load and passed in isolation locally — it
needs the whistle tick to land exactly on the budget edge.

## Proof

The failure reproduces on `main` without the fix. The new case sets the skip
budget to zero so the crossing tick is always the budget tick:

```
$ gd-tools test tests/test_match_mode.gd      # before the fix
: a spent budget left the skip armed past the whistle
"expected": "false", "line": 211,
1 failed, 26 passed, 0 skipped
```

With the fix:

```
$ gd-tools test tests/test_match_mode.gd
27 passed
```

Neighbouring suites from the impacted set:

```
$ gd-tools test tests/test_match_mode.gd tests/test_match_input.gd \
    tests/test_back_request.gd tests/test_menu_nav.gd
78 passed

$ gd-tools test tests/test_pre_match.gd tests/test_touch_flow.gd
passed

$ gd-tools test --timeout 420 tests/test_league_ui.gd
37 passed
```

`test_league_ui` only hit the 240 s per-suite budget when four suites ran in
parallel on a loaded machine; it passes well inside the budget alone.

Coverage and lints:

```
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/view/match_playback.gd   4 changed / 4 covered   100%
Patch coverage gate: PASS (100% vs 80% required)

$ python3 tools/lint_arch.py            # arch-lint OK
$ python3 tools/lint_no_comments.py     # 436 in-scope .gd files comment-free
$ gdlint scripts/view/match_playback.gd tests/test_match_mode.gd
                                        # no new problems vs main
```

PR #633 checks: `tests`, `build`, `e2e-smoke`, `ux-vlm`, `arch-lint`,
`docs-lint`, `no-comments-lint`, `tools-hygiene`, `data-ids`,
`skills-isolation`, `ai-bench-report`, `market-constraints-lint` — all pass.

### The gate itself, re-run on main

Tier 2 was dispatched against the merge commit `2a0466a` and came back green:

```
https://github.com/waigore/footballsim/actions/runs/46233590149   success
  tests-full        success   [OK] All 1574 test(s) passed
                              90.2% line coverage (threshold: 90%)
  census/*          success   (all 8 shards + the Poisson assertion)
  ux-vlm-catalogue  success
```

The previous run of the same gate was the failure quoted at the top
(1 failed, 1548 passed).

## Notes

- Behaviour is unchanged where it was already right: a skip that spends its
  budget mid-half still stays armed and continues next frame, and pressing SKIP
  mid-skip still toggles it off.
- `SKIP_BUDGET_USEC` now has a `static var skip_budget_usec` mirror so the test
  can force the race instead of depending on machine speed.
