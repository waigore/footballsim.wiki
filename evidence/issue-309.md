# Evidence — issue #309

- Issue: https://github.com/waigore/footballsim/issues/309
- PRs: https://github.com/waigore/footballsim/pull/327
- Platform(s) exercised: Linux x86-64 (Xvfb, Mesa llvmpipe), Godot 4.7.2, the real
  `scenes/main.tscn` at 1600x900 and 3024x1648; headless suite
  (`test_league_sheets.gd`)

## Expected

A pending fixture row with no kick-off time starts its clubs at the row's own
inset, and the result block that replaces it at full time sits on the same
column, so the day does not jump sideways at the whistle.

## Proof

### Before

A real-fixture season stores no kick-off time, and the pending row advanced its
clubs 60 design units past the row's edge whatever it had to print. Every
pending fixture of the season carried a blank slot, and the played block that
replaced it started 50 units further left. Cropped row, 1600x900:

![before, 1600x900](images/issue-309-hub-pending-before-1600.png)

The same row at 3024x1648:

![before, 3024x1648](images/issue-309-hub-pending-before-3024.png)

### After

The clubs start at the row's inset, the column the result block prints its home
name in. Pending row at 1600x900:

![after, 1600x900](images/issue-309-hub-pending-1600.png)

The same row at 3024x1648:

![after, 3024x1648](images/issue-309-hub-pending-3024.png)

A generated season does carry times: the row prints `12:30` and the clubs follow
its measured glyphs, with no overlap and no blank gutter:

![row with a time, 1600x900](images/issue-309-hub-time-1600.png)

The result block that replaces the same fixture at full time — `FT` and the home
name on the column the pending row now uses:

![played row, 1600x900](images/issue-309-hub-played-1600.png)

### Read back from the live game

`tools/issue309_shots.gd` boots the real scene, creates a real-fixture save,
shoots the hub at both window sizes, plays the day, and shoots the same row as a
result block. It scans the frame's pixels for the first column carrying `C_TEXT`
— the club names are the row's only bright ink. Run on the same build before and
after the change:

    pending  1600x900   ink design 85.6  -> 35.2      (played block 35.2)
    pending  3024x1648  ink design 84.6  -> 34.5      (played block 34.5)
    timed    1600x900   ink design 59.2   (after `12:30`, unchanged shape)
    timed    3024x1648  ink design 58.7

Design space: `row.x=24`, `LeagueBlock.INSET=10`, so the pending row and its
result block both start at 34 — a jump of 0.0 at both sizes.

### Suite

`gd-tools test tests/test_league_sheets.gd tests/test_league_ui.gd` — 83 passed.
The new case, `test_a_pending_row_without_a_kickoff_starts_its_clubs_at_the_inset`,
asserts a row with no time starts at `LeagueBlock.INSET` and at the block's own
`columns().home_x`, and that a `12:30` / `15:00` / `17:30` row starts its clubs
after the measured glyphs at a desktop and a phone row width.

Full impacted set with coverage: 394 passed, patch coverage 4/4 (100%).

### Screen gallery (UX VLM)

The calendar screen shares `LeaguePlanRows`, so it is shot from the same run —
the played day selected, its result block below the month:

![league calendar, 1600x900](images/issue-309-league-calendar-1600.png)

## Notes

Wiki rules are silent on this (it is layout), so `ux/league-season` gains one
bullet naming where a plan row's left edge falls.
