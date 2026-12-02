# Evidence — issue #901

- Issue: https://github.com/waigore/footballsim/issues/901
- PRs: https://github.com/waigore/footballsim/pull/929 (merged),
  https://github.com/waigore/footballsim/pull/938 (merged)
- Platform(s) exercised: desktop Linux (xvfb live capture, 1600x900 and
  2560x1440 windows on the 1280x720 desktop canvas), plus the live catalogue
  pose for the league calendar

## Expected

Each day sits in its own cell under the right weekday, its played/total counter
and league mark inside that cell, and the selected day's fixtures in their own
list below the grid — never painted on the day numbers. Layout:
[UX — League season](https://github.com/waigore/footballsim/wiki/ux/league-season).

## Proof

### Before: the numbers had wandered into the fixture list

The 1 December playtest frame (July 2026 at 1600x900): the month grid is empty
boxes, with `13`, `14`, `CUP 2` and `0/2` painted down in the fixture list.

![calendar before the fix](images/ux-20261201-linux-cal-1600.png)

### After: a date and its counter sit in one cell

The live catalogue pose on the fix, August 2026 at 1600x900: every day number is
in its own cell's top-left, `0/10` counters sit in the bottom-right of the days
that have fixtures, the gold selected day reads `15`, and the ten fixtures of the
selected day start below the last week row.

![calendar after the fix](images/issue-901-league-calendar.png)

### The weekday row clears the competition chips

That frame was shot on a season without European football. On a season that runs
UCL/UEL/UECL the four chips (ALL, UCL, UEL, UECL) end at y 118 and the weekday
row's ink began at y 112, so `S` and `M` were covered — the report's "only
T W T F S" reading. On the fix, July 2026 at 1600x900: chips end at 118, the
weekday letters start at 124 and the first day cell at 142.

![weekday row clear of chips at 1600x900](images/issue-901-weekday-chips-1600.png)

The same rows hold at 2560x1440.

![weekday row clear of chips at 2560x1440](images/issue-901-weekday-chips-2560.png)

```text
POSE vp=(1280.0, 720.0) touch=false month=2026-07 filters=4 first_cell=[P: (552.0, 142.0), S: (174.0, 32.0)]
CHIP ALL [P: (24.0, 96.0), S: (96.0, 22.0)]
CHIP UCL [P: (126.0, 96.0), S: (96.0, 22.0)]
CHIP UEL [P: (228.0, 96.0), S: (96.0, 22.0)]
CHIP UECL [P: (330.0, 96.0), S: (96.0, 22.0)]
WEEKDAY S ink=[P: (24.0, 124.0), S: (176.0, 23.0)] baseline=135.5
WEEKDAY M ink=[P: (200.0, 124.0), S: (176.0, 23.0)] baseline=135.5
```

The regression case fails on the old `grid_top` with "the ALL chip covers the
weekday S at (1600.0, 900.0)" and "the UECL chip covers the weekday W at
(913.0, 411.0)".

### Root cause

`LeagueCalendarBoard._cell_at` and `_marks_at` placed the day number, the
played/total count and the league marks with the day panel's **page** position,
but those labels are children of that panel — so each one was offset a second
time and landed one cell-size down and one cell-size right of where it belonged.
On a 31-day month that is the fixture list. The same labels are now placed in
their panel's own space.

The fixture list also began under a fixed six week rows. A month that fills five
rows (July 2026, September 2026) left a blank week row between the grid and its
fixtures; it now starts under the month's real last row.

The weekday row sits 8 px above the grid, and the grid began only 10 px under
the chips, so the letters' ink ran 6 px into them. The grid now starts a
weekday band below the chips (24 px).

### Logs

The geometry probe on the old code at a 1280x720 desktop canvas, July 2026 —
panel position versus the day number's global position:

```text
cell0  panel=(552.0, 108.0)  day_global=(1108.0, 218.0)
cell12 panel=(200.0, 176.0)  day_global=(404.0, 354.0)   (day 13, first fixture day)
fixture rect=[P: (24.0, 322.0), S: (1232.0, 22.0)]
```

Every number is `panel + panel` away from its cell, and the fixture day's number
lands at y 354 — inside the fixture rows that start at 322. On the fix:

```text
cell12 panel=(200.0, 176.0)  day_global=(204.0, 188.0)
fixture rect=[P: (24.0, 288.0), S: (1232.0, 22.0)]
```

### Tests

`tests/test_ui_calendar_board.gd` gains three checks that fail on the old code
and pass on the fix: every day number, count and mark paints inside its own
cell's rect at both a desktop and a phone canvas; league and cup marks stay in
their cell; and the fixture list starts under the month's last week row with no
cell overlapped, for a five-row month (July, September 2026) and a six-row one
(August 2026). A fourth check places four competition chips on a desktop and a
phone canvas and asserts no chip rect intersects any weekday letter; it fails on
the old `grid_top`. Patch coverage is 1/1 (100%) on the changed view lines.

## Notes

Pure UX change: no sim rule, no registry entry, no formal verification. The
grid, its counters, its league marks and the selected day's fixture list keep
the shape the wiki's calendar row describes; only where the labels paint
changed.
