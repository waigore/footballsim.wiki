# Issue #2239 — Automated UI playtesting robot in tier-2 CI

- **Issue:** https://github.com/waigore/footballsim/issues/2239
- **PRs:** https://github.com/waigore/footballsim/pull/2262 (initial harness), https://github.com/waigore/footballsim/pull/2276 (full route, all detectors wired, viewport save isolation, baseline)
- **Design Record:** [DR-20261222-01](dr-20261222-01)

## Expected outcome

A deterministic headless UI playtesting robot drives `scenes/main.tscn` through the main gameplay loop via real `scene._input(event)` events across desktop (`1600x900`, seed `1400`), phone landscape (`913x411`, `1401`), and phone portrait (`411x914`, `1402`), audits interactive UI defects with screen-agnostic detectors, reconciles fail-closed against `tools/ux_vlm/screens.yaml` + `tools/e2e/ui_robot/coverage.yaml` and `known_findings.json`, proves every detector via Tier-1 self-tests, and runs as `ui-playtest-e2e` in `.github/workflows/tier2.yml` wired into the sticky `ci-tier2` issue.

## Verification

- **Tier-1 self-test (`gd-tools test tests/test_ui_playtest_robot.gd`):** 7/7 passed (0.04s), covering occlusion + opaque sibling blocker, dead control, scroll surface + cues, clipped controls/labels, sibling control/label overlaps, phone touch ergonomics + Match HUD toggle rule, flow stall, fail-closed coverage reconciliation, and shrink-only baseline reconciliation.
- **Passing live headless robot run (`godot --headless --path . --script res://tools/e2e/ui_playtest.gd`):**
  ```text
  UI_ROBOT viewport=desktop seed=1400 visited=26 findings=29 wall=7.8s
  UI_ROBOT viewport=phone_landscape seed=1401 visited=26 findings=161 wall=15.9s
  UI_ROBOT viewport=phone_portrait seed=1402 visited=26 findings=275 wall=23.6s
  UI_ROBOT OK visited=26/30 findings=0 wall=23.6s
  ```
  - All 3 viewports visit **26/30** catalogue screens (+ 4 `off_main_path` in `coverage.yaml` = **30/30** = 100% coverage), including `pre-match`, `match-hud`, and `match-hud-hidden`.
  - Pre-existing UI findings are baselined in `tools/e2e/ui_robot/known_findings.json` (27 normalized entries) with linked open bug issues: #2272, #2273, #2274, #2275.
- **Local linters:** `lint_tools_hygiene.py` and `lint_pr_size.py --estimate` passed.
- **Platforms exercised:** macOS headless Godot 4.7.2 + Linux CI (`ubuntu-latest`).
