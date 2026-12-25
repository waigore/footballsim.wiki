# Evidence — issue #2534

- Issue: https://github.com/waigore/footballsim/issues/2534
- Platform(s) exercised: desktop 1600×900 and 960×900, phone portrait 411×914, phone landscape 913×411, plus headless Godot UI/sim suites and UI robot routes
- Status: all eight sub-issues implemented, merged, evidence-backed and closed

## Expected

A coordinated set of custom club editor fixes and polish covering form band spacing and UX CI enforcement, trackpad pan scrolling and scrollbars, Squad step ordering and stature-tied squads, the Squad master–detail roster editor, league-neutral Stature descriptors with placement-scoped finance overrides, readable Nation labels, the manager date picker, and colour pickers with up to three away kits — all working on desktop and mobile with 44-unit touch targets, 12-unit band rhythm, preserved save compatibility, formal verification for `C-SETUP-07`, and updated wiki/Design Records.

## Proof

### Sub-issues

| Sub-issue | Implementation | Evidence |
|-----------|----------------|----------|
| #2525 | Form sheet band clearance and UX VLM / geometry enforcement — PRs [#2545](https://github.com/waigore/footballsim/pull/2545) | [issue-2525](issue-2525) |
| #2539 | Trackpad pan scrolling, scrollbars and scroll-to-added-player — PRs [#2583](https://github.com/waigore/footballsim/pull/2583), [#2625](https://github.com/waigore/footballsim/pull/2625) | [issue-2539](issue-2539) |
| #2529 | Squad as Step 5 after Stature with stature-tied regeneration and wrapped-note height fix — PRs [#2547](https://github.com/waigore/footballsim/pull/2547), [#2620](https://github.com/waigore/footballsim/pull/2620) | [issue-2529](issue-2529) |
| #2540 | Squad master–detail roster editor, filters, sorting, Squad Overview and Player Inspector — PR [#2590](https://github.com/waigore/footballsim/pull/2590) | [issue-2540](issue-2540) |
| #2530 | League-neutral Stature descriptors, placement-scoped finance overrides, finance panel labels and phone keyboard — PRs [#2582](https://github.com/waigore/footballsim/pull/2582), [#2616](https://github.com/waigore/footballsim/pull/2616), [#2623](https://github.com/waigore/footballsim/pull/2623) | [issue-2530](issue-2530) |
| #2527 | Nation fields show `Full Name (CODE)` sorted alphabetically — PR [#2561](https://github.com/waigore/footballsim/pull/2561) | [issue-2527](issue-2527) |
| #2531 | Manager Date of birth inline Gregorian calendar picker and control-column layout — PRs [#2606](https://github.com/waigore/footballsim/pull/2606), [#2617](https://github.com/waigore/footballsim/pull/2617) | [issue-2531](issue-2531) |
| #2532 | Shared inline colour picker and up to three away kits — PRs [#2608](https://github.com/waigore/footballsim/pull/2608), [#2621](https://github.com/waigore/footballsim/pull/2621) | [issue-2532](issue-2532) |

### Checks

```text
$ gd-tools test tests/test_ui_custom_club_wizard.gd
Total 47 | Passed 47 | Failed 0 | Skipped 0

$ gd-tools test tests/test_league_place.gd
Total 10 | Passed 10 | Failed 0 | Skipped 0

$ gd-tools test tests/test_custom_club_stature.gd
Total 16 | Passed 16 | Failed 0 | Skipped 0

$ python3 tools/constraints/domain_league_setup.py --check --plants --prove --oracle scripts/sim/league/league_setup_constraints.gd
14 predicates, 14 with tiers, 0 deferred, 79 plants, 19 controls, 0 alloy maps

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
```

- Each sub-issue evidence page lists its dedicated desktop/phone screenshots and regression tests; live UX captures and geometry audits passed on the affected catalogue screens for every UI PR.
- Design Records and Design Changelog entries: `DR-20261225-02` (#2525), `DR-20261225-03` (#2529), `DR-20261225-04` (#2530), `DR-20261225-07` (#2527), `DR-20261225-10` (#2531), `DR-20261225-11` (#2540), `DR-20261225-13` (#2532); wiki pages [Custom clubs](custom-clubs), [Custom competitions](Custom-Competitions), [Finances](finances), [League setup constraints](League-setup-constraints), [UX](ux), [UX — Visual rubrics](ux-visual-rubrics) updated across the sub-issues.

## Notes

- Formal verification: `league_setup` domain (`C-SETUP-06`, `C-SETUP-07`, `C-SETUP-08`, `C-SETUP-11`) registry, prose mirror, Python proof, plants and oracle cover the combined schema and placement rules.
- Evidence index: [Evidence](Evidence).
