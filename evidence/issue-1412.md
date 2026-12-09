# Evidence — issue #1412

- Issue: https://github.com/waigore/footballsim/issues/1412
- PR: https://github.com/waigore/footballsim/pull/1465
- Platform(s) exercised: macOS headless (Godot 4.7.2), GitHub Actions (Linux)

## Expected

On the Europe draw ceremony the `SKIP` action (and a settled draw's `OPEN`) sits
in the sheet's header primary slot, never over the pairing list, and the ties
stay readable while the ceremony reveals. The action still settles or opens the
draw exactly as before.

## Proof

`LeagueEuropeDraw.layout` now puts the action at
`LeagueExtra.primary_rect(vp, ACTION_W, touch)` and settles the board before
adding the door, so the chrome paints it in the same corner every other sheet
uses. The pairing lane keeps the full body height and scrolls clear of the fold.

Test: `test_the_draw_action_keeps_the_header_and_never_covers_a_tie` builds the
draw at 1600×900 and 913×411 for both the open and settled poses, asserts the
action rect equals the header primary slot, sits above `LeagueChrome.HEADER`,
and intersects no `draw_row` rect. Tier-1: 4-suite draw domain, 180 passed,
patch coverage 100%.

Live capture from the PR:
[league Europe](images/ux-pr1465-league-europe.png).

## Status

Merged in #1465. Tier-1 checks on the squash merge: `static-lints`,
`constraints-lint`, `build`, `tests`, `e2e-smoke` and `ux-vlm` all pass.
