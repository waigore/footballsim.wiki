# Evidence — issue #63

- Issue: https://github.com/waigore/footballsim/issues/63
- PRs: https://github.com/waigore/footballsim/pull/65
- Platform(s) exercised: Linux desktop; phone metrics checked in the sheet layout test

## Expected

The player-facing surfaces: New/Load League, the Continue hub and planner,
daily/monthly calendars, the table with zone bands, reports and the podium,
reachable by mouse, keyboard and touch.

## Proof

Screenshots (full set on [#58](evidence/issue-58)):

![League hub](images/issue-58-hub.png)

![League table](images/issue-58-table.png)

![Season podium](images/issue-58-podium.png)

- `test_league_ui` drives the real scene: the menu doors exist, the wizard takes
  its choices, the hub lists the matchday, a chip toggles AUTO/WATCH, a watched
  fixture goes to the viewer and back, Continue shows the roundup, the table
  bands the saved places, the calendar opens a day and a month, the podium reads
  a finished season, the load list opens and deletes saves, and every sheet
  draws headless.
- The same suite checks the hub layout at 1600×900 and 913×411: no row leaves the
  viewport and every door keeps a tap height.
- [UX — League season](ux/league-season) is the screen map; [ux/main-menu](ux/main-menu)
  and [ux](ux) are updated for the two new doors and the season flow.

## Notes

The hub drops the table column on a short viewport, so a phone keeps the fixture
list and the four bottom doors on one screen.
