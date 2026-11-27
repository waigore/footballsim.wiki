# Evidence — issue #320

- Issue: https://github.com/waigore/footballsim/issues/320
- PR: https://github.com/waigore/footballsim/pull/346 (merged, `2616488`)
- Platform(s) exercised: Linux xvfb, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 and 3024x1648, plus the headless suite (`test_league_sheets.gd`)

## Expected

Each column shows the club name as a caption above its event list, with clear
space so the first event does not share that line, and a booking that carries
both a yellow and a red mark does not stack its icons on one row.

## Proof

### Screenshots

The hub surface the UX catalogue grades, with its `CONTINUE` door, on the same
played day.

![Hub, desktop](images/issue-320-hub-1600.png)

Arsenal 4-1 AFC Bournemouth, the fixture of the played day with the most
events, at 1600x900. `Arsenal` and `AFC Bournemouth` each caption their own
column, and every event starts on its own line under it.

![Match report, 1600x900](images/issue-320-report-1600.png)

The same report at 3024x1648.

![Match report, 3024x1648](images/issue-320-report-3024.png)

### Read back from the live game

`tools/issue320_shots.gd`, real scene, a played matchday, the report opened
through the sheet's own door. The caption's baseline and every event row's top,
in design units:

    REPORT caption=130.0 first_home=142.0 first_away=142.0
           home=[142, 163, 204, 245, 286, 307] away=[142, 163, 184, 205]

The caption sits at 130 and the first row of each column at 142 — twelve
design units below it, the caption's own line — so no row shares the name's
band. The 204/245/286 steps are the taller goal rows that carry a clip.

### Suite

`gd-tools test tests/test_league_sheets.gd` — 48 passed.
`test_the_report_columns_start_below_their_club_captions` pins the band at a
desktop and a phone sheet, that both columns start on `EVENTS_TOP`, and that
two cards at the same minute take a row each.

## Notes

The caption line and the first row's top are now named constants
(`LeagueReportSheet.CAPTION_Y` / `EVENTS_TOP`) a caption band apart, so the
painted caption and the laid rows cannot drift back together.
