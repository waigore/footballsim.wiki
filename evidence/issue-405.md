# Evidence — issue #405

- Issue: https://github.com/waigore/footballsim/issues/405
- PRs: https://github.com/waigore/footballsim/pull/409 (merged)
- Platform(s) exercised: Godot 4.7.2 windowed render on macOS arm64 at
  1600x900 (design space 1280x720) and in the 411 dp handset design space
  (730.7x411).

## Expected

On the day RESULTS roundup, each result card puts its score on the horizontal
midline between the home and away columns, FT stays on the left, and the
played rows on Today's Fixtures and the calendar keep their right-aligned
score.

## What changed

`LeagueBlock.columns` already split a card into the two club columns; it now
also returns the card's midline (`mid_x`). `LeagueBlock.score_x(rect, centered)`
is the one place the scoreline's anchor is decided: the right edge inset
(`rect.end.x - 12`) as before, or that midline. `LeagueBlock.paint` takes a
`centered_score` flag (default off) and branches between `UiChrome.text_r` and
`UiChrome.text_c`; `LeagueReportSheet` sets the flag on its roundup cards
only. `LeaguePlanRows` (Today's Fixtures) and `LeagueCalendarView` still call
paint without the flag, so their scores stay where they were.

## Measured

`tools/results_score_shots.gd` boots the real game, settles a fixture day,
shoots the RESULTS sheet, then watches the next day's fixture to full time and
shoots the hub and the calendar. It prints each card's rect and both anchors:

```text
RESULTS mode=report rows=10
CARDS results-desktop vp=(1280.0, 720.0) | continue=[P: (1116.0, 12.0), S: (140.0, 32.0)] | result [P: (24.0, 128.0), S: (1232.0, 136.0)] w=25.0 right_band=1219.0..1244.0 mid=640.0 center=640.0
CARDS results-phone vp=(730.6667, 411.0) | continue=[P: (566.6667, 6.0), S: (140.0, 44.0)] | result [P: (24.0, 128.0), S: (682.6667, 136.0)] w=25.0 right_band=669.7..694.7 mid=365.3 center=365.3
CARDS hub-played-desktop vp=(1280.0, 720.0) | row [P: (24.0, 166.0), S: (1232.0, 111.0)] w=27.0 right_band=1217.0..1244.0 mid=640.0 center=640.0
CARDS calendar-desktop vp=(1280.0, 720.0) | fixture [P: (24.0, 412.0), S: (1232.0, 32.0)] w=27.0 right_band=1217.0..1244.0 mid=640.0 center=640.0
```

The card's midline and its geometric centre agree on both poses, and the
played rows on the hub and the calendar still end 12 units inside the row's
right edge.

## Screenshots

![RESULTS at 1600x900: every card's score sits on the midline, FT on the left](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-405-results-desktop.png)
![The same sheet in the 411 dp handset design space](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-405-results-phone.png)
![Today's Fixtures after the whistle: played rows keep their right-aligned score](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-405-hub-played-desktop.png)
![The calendar's played day: rows keep their right-aligned score](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-405-calendar-desktop.png)

## Test

`tests/test_league_sheets.gd` → `test_a_roundup_card_centers_its_score_between_the_columns`:
at 1280x720 and 730.7x411, a roundup card's item asks for the centred score,
the column midline is the card's centre, the centred anchor lies between the
home column's foot and the away column's head, and a plan row still anchors 12
units inside its right edge.

Removing `"centered_score": true` from the roundup layout fails it:

```text
✗ test_league_sheets.test_a_roundup_card_centers_its_score_between_the_columns:
a RESULTS card pinned its score to the right edge at (1280.0, 720.0)
1 failed, 68 passed, 0 skipped
```

## Notes

| Acceptance | Where |
|---|---|
| RESULTS cards put the score on the midline | `mid=640.0 center=640.0` at 1280x720, `mid=365.3 center=365.3` at 730.7x411; pinned by the new test |
| Today's Fixtures and calendar played rows stay right-aligned | the same print shows both ending at `1244.0`; the test asserts the plan row's anchor |
| Readable on desktop and mobile | the two screenshot poses, read back at full size |
