# Evidence — issue #2272

- Issue: https://github.com/waigore/footballsim/issues/2272
- PRs: https://github.com/waigore/footballsim/pull/2317 (merged)
- Platform(s) exercised: Linux desktop 1600x900 (CI capture + UI robot), phone portrait 411x914 touch (UI robot), unit layouts at 1600x900, 914x411, 640x360 and 411x914

## Expected
Competition chips stay within viewport bounds or scroll cleanly inside a clipped horizontal strip.

## What changed
- When the active competitions do not fit one row, the Fixture Picker's competition strip now pages inside its band instead of running off the right edge.
- ‹ / › step doors sit at the two ends of the strip. Each one is hidden when there is nothing further that way.
- The page follows the selected competition, so picking a league with the number keys brings its chip into view.
- Short strips keep the old centred layout.
- The `fixture-picker` / `clipped_control` / `league:*` entry was removed from `tools/e2e/ui_robot/known_findings.json`.

## Proof
### Screenshots
Fixture Picker at 1600x900 (CI `ux-vlm-shots` capture for PR #2317): the strip ends in a › step door inside the sheet.

![Fixture Picker competition strip paged inside the sheet](images/ux-pr2317-60ca6a6e-fixture-picker.png)

### Logs
UI robot (`tools/e2e/ui_playtest.gd`) on the PR branch, with the known-finding entry removed:

```text
UI_ROBOT viewport=desktop seed=1400 visited=29 findings=13 wall=562.9s
  fixture-picker findings: none
  (other failures: stale known_findings entries for touch-only screens; not reproducible on desktop)

UI_ROBOT viewport=phone_portrait seed=1402 visited=29 findings=270 wall=216.9s
  fixture-picker findings: none
  (other failures: encyclopedia, league-jobs, league-cups label overlaps; outside this issue)
```

Unit suites:

```text
gd-tools test tests/test_pre_match.gd tests/test_ui_theme.gd   # new paging tests included
[OK] All 43 test(s) passed. (test_ui_theme)
PR #2317 CI: static-lints, constraints-lint, tests, build, e2e-smoke, ai-bench-report, ux-vlm all green
```

## Notes
The new tests cover a crowded strip (70 chips) at desktop, phone-landscape, phone-portrait and small-landscape sizes. They check that every chip stays inside the sheet and clear of the step doors, that step doors meet the 44px touch floor on touch, that paging reaches every competition, and that the page follows the picked competition. On the real sheet (where the unit-test world loads every league), the step doors page forward and back.

### Merged
- https://github.com/waigore/footballsim/pull/2317 (squash-merged 2026-12-22, `14c97731`)
