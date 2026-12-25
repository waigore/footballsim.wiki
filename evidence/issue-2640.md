# Evidence — issue #2640

- Issue: https://github.com/waigore/footballsim/issues/2640
- PR: https://github.com/waigore/footballsim/pull/2642 (merged 2026-12-25)
- Platform(s) exercised: headless Godot 4.7.2; Tier-2 UI playtest robot on desktop 1600×900 (seed 1400), phone landscape 913×411 (seed 1401), phone portrait 411×914 (seed 1402)

## Expected

The Tier-2 UI playtest robot reports no `overlapping_controls` finding on `league-table` at `phone_landscape` (seed 1401), and the full `tools/e2e/ui_playtest.gd` replay passes on all three viewports.

## Proof

### Before

```text
$ godot --headless --path . --script res://tools/e2e/ui_playtest.gd -- --viewport=phone_landscape --seed=1401
UI_ROBOT viewport=phone_landscape seed=1401 visited=31 findings=3 wall=58.0s
UI_ROBOT FAIL count=3 visited=31/37 wall=58.0s
  [phone_landscape] league-table (overlapping_controls) club:ENG-HUL1+tbl:mode:compact: doors intersect by (104.0, 7.0)
  [phone_landscape] league-table (overlapping_controls) club:ENG-HUL1+tbl:mode:full: doors intersect by (78.0, 7.0)
  [phone_landscape] league-table (overlapping_controls) club:ENG-HUL1+tbl:mode:form: doors intersect by (62.0, 7.0)
```

The row is inside the clipped scroll body; only its unclipped door rectangle extended into the fixed mode bar.

### After

```text
$ godot --headless --path . --script res://tools/e2e/ui_playtest.gd
UI_ROBOT viewport=desktop seed=1400 visited=31 findings=0 wall=55.3s
UI_ROBOT viewport=phone_landscape seed=1401 visited=31 findings=0 wall=118.9s
UI_ROBOT viewport=phone_portrait seed=1402 visited=31 findings=0 wall=187.5s
UI_ROBOT OK visited=31/37 findings=0 wall=187.5s
```

### Robot unit tests

```text
$ gd-tools test tests/test_ui_playtest_robot.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    13 │     13 │      0 │       0 │    0.12s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 13 test(s) passed.
```

## Notes

- `tools/e2e/ui_robot/route.gd`: `_visible_league_doors` attaches the scroll-body clip to scrolling-body doors (pinned chrome and overlay/search doors unchanged).
- `tools/e2e/ui_robot/audit.gd`: `check_overlaps` intersects each door with its optional clip before testing overlap.
- `tests/test_ui_playtest_robot.gd`: regression tests for clipped/unclipped overlaps and league row clipping.
- PR #2642 checks: build, static-lints, constraints-lint, tests-plan, tests (shard 1/1 + gate), e2e-smoke, ux-vlm, ai-bench-report and automerge all pass.
