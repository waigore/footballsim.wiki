# Issue #2239 — Automated UI playtesting robot in tier-2 CI

- **Issue:** https://github.com/waigore/footballsim/issues/2239
- **PR:** https://github.com/waigore/footballsim/pull/2262
- **Design Record:** [DR-20261222-01](dr-20261222-01)

## Expected outcome

A deterministic headless UI playtesting robot drives `scenes/main.tscn` through the main gameplay loop via real `scene._input(event)` events across desktop (`1600x900`, seed `1400`), phone landscape (`913x411`, `1401`), and phone portrait (`411x914`, `1402`), audits interactive UI defects with screen-agnostic detectors, reconciles fail-closed against `tools/ux_vlm/screens.yaml` + `tools/e2e/ui_robot/coverage.yaml` and `known_findings.json`, proves every detector via Tier-1 self-tests, and runs as `ui-playtest-e2e` in `.github/workflows/tier2.yml` wired into the sticky `ci-tier2` issue.

## Verification

- **Tier-1 self-test (`gd-tools test tests/test_ui_playtest_robot.gd`):** 7/7 passed (0.03s), covering occlusion, dead control, scroll surface, clipped controls/labels, overlaps, phone touch ergonomics + Match HUD toggle rule, flow stall, fail-closed coverage reconciliation, and shrink-only baseline reconciliation.
- **Local linters:** `lint_docs_words.py` (`docs/testing.md` 474/500 words), `lint_tools_hygiene.py`, `lint_no_comments.py`, `select_impacted_tests.py --check-complete`, and `lint_pr_size.py --estimate` all passed.
- **Live headless robot:** exercised on desktop (`1600x900`), phone landscape (`913x411`), and phone portrait (`411x914`), visiting live screens and surfacing real layout/overflow findings in `.gd-tools/ui-playtest-failures.json`.
- **Platforms exercised:** macOS headless Godot 4.7.2 + Linux CI (`ubuntu-latest`).
