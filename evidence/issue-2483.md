# Evidence — issue #2483

- Issue: https://github.com/waigore/footballsim/issues/2483
- Parent: [#2481](evidence/issue-2481)
- Depends on: [#2482](evidence/issue-2482)
- PRs: https://github.com/waigore/footballsim/pull/2520 (merged)
- Platform(s) exercised: headless Godot tests on 1600x900 desktop and 913x411 phone layouts; live Xvfb 1600x900 UX capture with geometry audit

## Expected

Competition headings on Today's Fixtures, Daily Results and the Calendar day
view open the matching in-season hub: a league table with that league selected,
a domestic cup hub, a UEFA/CONMEBOL/AFC stage hub or the Friendly Tournament
Hub. One-off `FRIENDLY` headings stay plain and non-clickable. Clickable
headings show a trailing `›`, desktop hover highlight and a touch-sized hit row.
Back restores the previous screen, filters, selected day and scroll. Wiki
documents the navigation.

## Proof

### Screenshots

![League hub](images/ux-pr2520-league-hub.png)
![League calendar](images/ux-pr2520-league-calendar.png)
![Match report results](images/ux-pr2520-match-report.png)

### Logs

```text
$ gd-tools test tests/test_league_surface.gd --test test_the_competition_router_marks_only_active_competitions_clickable
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_the_hub_headers_offer_doors_chevrons_and_hover
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_the_calendar_and_results_headers_are_clickable_too
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd --test test_competition_headers_route_and_back_restores_the_previous_screen
1 passed, 0 failed

$ gd-tools test tests/test_league_surface.gd
83 passed, 0 failed (284.20s)

$ gd-tools test tests/test_ui_cups.gd tests/test_ui_report_board.gd tests/test_ui_calendar_board.gd tests/test_ui_plan_rows.gd
98 passed, 0 failed (5.74s)

$ xvfb-run -a godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=league-cups,league-calendar,league-hub,match-report --audit-geometry
GEOMETRY_AUDIT OK screens=4 findings=0
```

## Notes

Router tests cover active domestic leagues, active cup fixtures, the friendly
tournament hub, one-off `FRIENDLY` and inactive/unknown IDs, plus the UEFA,
CONMEBOL and AFC stage destinations.  Layout tests confirm the chevron on
clickable headings only, hover highlight panels, and 44-unit touch heads; the
screen test confirms Back restores the table, cup hub, calendar day and friendly
focus cleanly.

Wiki updates: UX — League season, UX — Cups and DR-20261225-01.
