# Evidence — issue #312

- Issue: https://github.com/waigore/footballsim/issues/312
- PR: https://github.com/waigore/footballsim/pull/338 (merged, `f36da40`)
- Platform(s) exercised: Linux xvfb, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 and 3024x1648, plus the headless suite (`test_league_sheets.gd`)

## Expected

An unplayed season says no matchday has been played yet instead of blaming the
filters, and an empty `LEADERS` section does not print a bare heading.

## Proof

### Screenshots

The hub surface the UX catalogue grades, with its `CONTINUE` door, on the new
season's first day.

![Hub, first day, 1600x900](images/issue-312-hub-1600.png)

A brand-new season, drawer → STATS, 1600x900: `PLAYED MATCHDAYS` says
`No matchday has been played yet.` and the sheet ends there — no dangling
`LEADERS · GOALS` heading.

![Stats, unplayed season, 1600x900](images/issue-312-stats-unplayed-1600.png)

The same sheet at 3024x1648.

![Stats, unplayed season, 3024x1648](images/issue-312-stats-unplayed-3024.png)

A season with a matchday behind it and a team filter that matches nothing still
says what emptied the list, and still prints no empty chart.

![Stats, played season, filtered to nothing](images/issue-312-stats-filtered-1600.png)

### Read back from the live game

`tools/issue312_shots.gd`, real scene, real drawer doors:

    STATS 1600x900 note=No matchday has been played yet. leaders=(no LEADERS caption) played=0
    STATS 3024x1648 note=No matchday has been played yet. leaders=(no LEADERS caption) played=0
    STATS filtered note=No matchdays match these filters. leaders=(no LEADERS caption) played=10

### Suite

`gd-tools test tests/test_league_sheets.gd` — 48 passed.
`test_the_stats_empty_state_names_the_season_not_the_filters` pins the unplayed
note, the filtered note and the absent heading, and that a chart with rows keeps
its caption.

## Notes

The stats view carries the season's own played tally now, so the sheet can tell
"nothing has been played" from "the filters emptied this". The `LEADERS`
caption is laid only when the chart has rows; when it has none the section is
left off entirely rather than printed over empty space.
