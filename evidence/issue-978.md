# Evidence — issue #978

- Issue: https://github.com/waigore/footballsim/issues/978
- Sub-issues: https://github.com/waigore/footballsim/issues/979, https://github.com/waigore/footballsim/issues/980
- PRs: https://github.com/waigore/footballsim/pull/984 (merged)
- Platform(s) exercised: Linux desktop 1600 × 900 capture (Godot 4 `opengl3`), plus headless layout suites at 1600 × 900, 913 × 411 and 730 × 411.

## Expected

- Today's Fixtures and a Calendar day's fixture list fill two columns on a wide
  window and stay one column on a narrow one.
- Pending hub rows keep kick-off, the club names and the AUTO/WATCH control
  inside their own cell, including on a phone.
- Played hub rows read as one compact home–score–away line.
- Competition heads stay full width and restart the grid under each head.
- Both sub-issues are covered and the wiki notes the shared column rule.

## Proof

### Screenshots

Today's Fixtures on a settled 2026-27 opening day, 1600 × 900. The played
fixtures fill two columns as compact home–score–away lines; each competition
heading spans both columns and the grid restarts under it.

![Today's Fixtures two-column grid with compact scorelines](images/issue-978-hub-played.png)

The same day on the Calendar, 1600 × 900. The day list under the month grid
fills left to right in two columns, and each league head spans the sheet and
restarts the grid.

![Calendar day list on the same two-column grid](images/issue-978-calendar-played.png)

The CI `ux-vlm-shots` landing poses for `league-hub` and `league-calendar` are
`issue-978-league-hub-ci.png` and `issue-978-league-calendar-ci.png` beside
these images.

### Logs

```text
gd-tools test tests/test_ui_plan_rows.gd tests/test_league_sheets.gd tests/test_ui_calendar_board.gd
134 passed, 0 failed

gd-tools test tests/test_league_europe_ui.gd tests/test_league_ui.gd tests/test_multi_ui.gd \
  tests/test_league_doors.gd tests/test_ux_parity.gd tests/test_interest_constraints.gd \
  tests/test_impact_map.gd
113 passed, 0 failed
```

The suites pin:

- a wide hub cell at the RESULTS grid margin, a second cell in the right column,
  equal column widths, and a wrap back to the left column on the next line;
- one column at 913 × 411 and 730 × 411, every cell at the same left margin,
  each line below the one before;
- a played hub row at `LeagueReportCompact.COMPACT_H`, its home name, score and
  away name drawn by the compact card, no event marks in the row and its
  `fixture:<id>` report door intact;
- each AUTO/WATCH rect enclosed by its own hub cell, and a phone row and toggle
  at the 44-unit tap floor;
- a competition head at the sheet margin, `viewport − 48` wide, with the next
  league restarting at the left column under it;
- the calendar day list on the same grid, its full-width heads restarting it,
  and a phone day row at the tap floor.

## Notes

- The hub's compact card is a pooled `PlanCompactCard`: a played fixture draws
  `home · score · away` with the same bands as the RESULTS roundup, while a
  pending fixture keeps the existing planner row and its AUTO/WATCH door.
- The Calendar keeps its result cards and event columns; only their placement
  moved onto the shared grid.
- Wiki: [UX — League season §Results grid](ux/league-season) now says the hub
  and a Calendar day's list read the same column rule.