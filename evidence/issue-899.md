# Evidence — issue #899

- Issue: https://github.com/waigore/footballsim/issues/899
- PRs: merged https://github.com/waigore/footballsim/pull/917 (main `e5ee5de`)
- Platform(s) exercised: desktop Linux (Godot 4.7.2 under xvfb), 1600x900 and
  2560x1440 windows; handset design space 913x411

## Expected

Every league is a button the player can press. The fixture choices and CREATE
SEASON stay in a bar that does not cover a league, and they are drawn once.

## Proof

### Before

At 1600x900 the pinned tail was painted twice: once by the pinned strip and
once by the layer that scrolls. Scrolling dragged the second copy up over the
list, so Italy's leagues sat under a duplicate chip row and the competitions
heading was clipped to a fragment:

![before, scrolled](images/ux-issue899-before-scrolled.png)

The scrolling board also held the whole tail; `tools/new_league_bar_shots.gd`
reported `board_choices=16 board_buttons=2` with 8 controls painted inside the
bar band, for a 156-unit bar.

### After

Unscrolled at 1600x900: the list ends on a whole row (2. BUNDESLIGA) with the
MORE BELOW cue, and the bar holds its chips and door once:

![after, unscrolled](images/ux-issue899-after-top.png)

Scrolled to the end: Italy's two leagues and the UEFA competitions choice are
whole and above the bar:

![after, scrolled](images/ux-issue899-after-scrolled.png)

Same split in the handset design space, where the door keeps the shallow bar
and the fixture chips scroll:

![after, phone](images/ux-issue899-after-phone.png)

The same tool now reports `board_choices=12 board_buttons=0` with no control
painted inside the band, a 216-unit bar, and every league reachable by scroll.

### Tests

`tests/test_ui_start_board.gd` pins the split at 1280x720, 960x540 and
913x411 — the scrolling board never draws a row the wizard pinned, and the
strip draws every pinned door. `tests/test_league_sheets.gd` checks no control
is cut by the scrolling window when the deep bar is used, and that every row
is still reachable by scrolling. Impacted suites: 341 passed, patch coverage
89%.

## Notes

New League now draws its tail once and the bar sits below the scrolling
window, so no league button is covered or clipped at rest. Nothing else on
the sheet moved: the name field, country groups, cups switch and Europe
choice keep their rects.
