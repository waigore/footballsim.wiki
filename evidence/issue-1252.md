# Evidence — issue #1252

- Issue: https://github.com/waigore/footballsim/issues/1252
- PRs: https://github.com/waigore/footballsim/pull/1254 (merged)
- Platform(s) exercised: macOS desktop at 1600×900 and the compact (phone) HUD
  pose at `ui_scale` 2.2; the ux-vlm frame is the CI live capture of the same
  commit.

## Expected

A substitution or tactics announcement on the live-match card reads in full:
long lines wrap inside the card and the card grows with the wrapped rows. The
card still dismisses on tap and never covers the fixture panel or the control
bar.

## Proof

### Before and after

Before (main): the draw cut every body line past 44 characters. The card is
332 × 102 and the sentence ends at "Mason Mount r…".

![Before: the body line cut with an ellipsis](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1252-before-substitution.png)

After: the same announcement wraps to "…replaces Bruno" / "Fernandes." in a
332 × 118 card; the tally row and TAP TO DISMISS sit inside the panel.

![After: the full substitution line over two wrapped rows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1252-after-substitution.png)

Tactics after: each of the three changes keeps its whole line, and the
formation row closes the card at 332 × 134.

![After: a tactics card with three full changes](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1252-after-tactics.png)

Phone pose after: same wrap at `ui_scale` 2.2, clear of the bar at y = 343.

![After on the compact phone pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1252-after-phone.png)

### How it wraps

`HudManagers.wrapped_rows` measures each raw card line with the font the card
draws in (Barlow Condensed Medium, 12 px) and breaks it to the content width
(card width − 40 px), so the drawn rows and the measured rows are the same
text. The card height is `70 + 16 × rows`, and `fit` caps the rows to the room
above the control bar on short design spaces, keeping whole rows and marking
the overflow with one trailing ellipsis row rather than cutting a word. The hit
box is the drawn box, so tap-to-dismiss follows the new height.

`tools/manager_card_shots.gd` reproduces all three poses from the real scene
and prints the box, the bar rect and every wrapped row.

### Logs

```text
desktop substitution: design vp=(1600.0, 900.0) card=[P: (24.0, 140.0), S: (332.0, 118.0)] bar=[P: (347.0, 834.0), S: (906.0, 46.0)]
  clears bar=true clears fixture=true
  row 0: Rúben Amorim makes his move — Mason Mount replaces Bruno
  row 1: Fernandes.
  row 2: 0/5 changes · window 1/3
desktop tactics: design vp=(1600.0, 900.0) card=[P: (24.0, 140.0), S: (332.0, 134.0)] bar=[P: (347.0, 834.0), S: (906.0, 46.0)]
  clears bar=true clears fixture=true
  row 0: Mentality switched from balanced to very attacking
  row 1: Defensive line pushed up by six metres
  row 2: Width widened to the touchline
  row 3: now 4-3-3 · very attacking
phone substitution: design vp=(727.2727, 409.0909) card=[P: (24.0, 140.0), S: (332.0, 118.0)] bar=[P: (24.0, 343.0909), S: (679.2727, 46.0)]
  clears bar=true clears fixture=true
```

### UX VLM live capture

The CI `ux-vlm` capture for this PR (screen `match-hud`):

![match-hud live capture](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1254-548e160c-match-hud.png)

## Notes

Pinned by `test_the_manager_card_wraps_a_long_change_and_grows`,
`test_the_manager_card_wraps_each_tactics_change` and
`test_the_manager_card_stops_above_the_control_bar_on_a_short_screen` in
`tests/test_hud_chrome.gd`: no ellipsis in the wrapped rows, the rows rejoin to
the original copy, each row fits the content width, the box height matches the
row count, and the taller card clears the control bar and the fixture panel.