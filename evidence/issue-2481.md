# Evidence — issue #2481

- Issue: https://github.com/waigore/footballsim/issues/2481
- Sub-issues: [#2482](evidence/issue-2482), [#2483](evidence/issue-2483)
- PRs: https://github.com/waigore/footballsim/pull/2520 (merged), https://github.com/waigore/footballsim/pull/2543 (merged), https://github.com/waigore/footballsim/pull/2563 (merged)
- Platform(s) exercised: headless Godot tests on 1600x900 desktop and 913x411 phone layouts; live Xvfb 1600x900 UX capture with geometry audit

## Expected

The container asks for a Friendly Tournament Hub and Pre-season section on the
Cups screen (#2482), plus clickable competition headings on Today's Fixtures,
Daily Results and the Calendar day view that open each competition's in-season
hub (#2483), with no schema changes and full desktop/mobile parity.

## Proof

### Screenshots

![League hub](images/ux-pr2520-league-hub.png)
![League calendar](images/ux-pr2520-league-calendar.png)
![Match report results](images/ux-pr2520-match-report.png)
![League cups](images/ux-pr2543-live-league-cups.png)
![Friendly knockout hub](images/ux-pr2563-friendlies-knockout.png)
![Friendly table hub](images/ux-pr2543-friendlies-table.png)

### Logs

```text
$ gd-tools test tests/test_league_surface.gd
83 passed, 0 failed (284.20s)

$ gd-tools test tests/test_friendlies_ui.gd
4 passed, 0 failed (5.33s)

$ gd-tools test tests/test_league_friendly_cups.gd
2 passed, 0 failed (2.35s)

$ gd-tools test tests/test_ui_cups.gd tests/test_ui_report_board.gd tests/test_ui_calendar_board.gd tests/test_ui_plan_rows.gd
98 passed, 0 failed (5.74s)

$ gd-tools test tests/test_friendlies_constraints.gd tests/test_friendlies_mint.gd tests/test_friendlies_flows.gd
19 passed, 0 failed (154.26s)

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1085 .gd files, 4 hubs)

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

$ xvfb-run -a godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=league-cups,league-calendar,league-hub,match-report --audit-geometry
GEOMETRY_AUDIT OK screens=4 findings=0
```

## Notes

Wiki updates: Friendlies (pre-season), UX — Cups, UX — League season, and
DR-20261225-01. The two sub-issues cover the friendly tournament hub (#2482) and
the header router (#2483); their evidence pages hold the detailed acceptance
lines. PR #2543 fixed the Pre-season spacing on the Cups screen and the
table-hub standings header; PR #2563 fixed the knockout hub winner and reused
round headings.
