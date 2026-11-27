# Evidence — issue #357

- Issue: https://github.com/waigore/footballsim/issues/357
- PRs: [#365](https://github.com/waigore/footballsim/pull/365)
- Platform(s) exercised: macOS arm64 desktop at 1600x900 (non-compact HUD);
  phone layout covered by the existing compact-HUD tests.

## Expected

- The fixture card's wide control under the referee row shows a **CHANGE
  TEAMS** label on desktop, with its **T** shortcut named beside it.
- Clicking the strip, or pressing **T**, still opens the team / fixture picker.
- The phone control bar keeps its own labelled **TEAMS** door, unchanged.

## Proof

### Screenshots

Desktop match HUD, 1600x900. The fixture card now reads `CHANGE TEAMS` on the
left of the strip and `T` on the right, under `REFEREE · M. OLIVER`:

![Match HUD, Change Teams label](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-357-match-hud-desktop-1600.png)

The same strip with the pointer over it: the plate lifts and the caption takes
the brighter ink, so the control still reads as live:

![Match HUD, Change Teams hovered](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-357-match-hud-door-hover-1600.png)

The hidden-chrome pose is unchanged: the fixture card travels away with the
bands, leaving the scoreboard, the pause card and the SHOW HUD pill over the
pitch.

![Match HUD hidden](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-357-match-hud-hidden-desktop-1600.png)

### Logs

```text
DOOR [P: (36.0, 92.0), S: (262.0, 20.0)] caption=CHANGE TEAMS / T
SHOT shots/issue357_match_hud_desktop.png (1600, 900)
SHOT shots/issue357_match_hud_hidden_desktop.png (1600, 900)
```

Door registry from the same frame (the press still answers `teams` at the
strip's centre; `T` opens the picker through the action map):

```text
ids = [hud, ..., teams, team_0, team_1]
button_at(centre of teams door) = "teams"
```

## Notes

- The paint lives in `HudTopBand.meta()`: the strip now draws its own caption
  and key hint before registering the `teams` door, matching the caption style
  of the control bar.
- Tests: `test_the_fixture_card_labels_its_change_teams_door` records every
  text draw through a `HudChrome` surface and fails when the strip paints no
  caption or no `T`, and when the caption would run under the hint. It fails
  on the previous paint and passes on this one.
- `test_phone_bar_carries_one_tappable_teams_door` now also asserts the phone
  door's stored caption is `TEAMS`.