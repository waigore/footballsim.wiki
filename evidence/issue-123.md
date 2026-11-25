# Evidence — issue #123

- Issue: https://github.com/waigore/footballsim/issues/123
- PR: [#136](https://github.com/waigore/footballsim/pull/136) (merged into
  `main` as `2b35491`)
- Platform(s) exercised: Linux desktop, real windowed run at 1600×900 (OpenGL 3
  compatibility renderer under Xvfb). The report came from macOS on Retina; that
  platform was not re-run in this pass, and no handset run was made.
- Playtest finding: F1 on
  [ux-playtest-20261125](https://github.com/waigore/footballsim/wiki/ux-playtest-20261125) — `QUIT` in the
  season's System sheet left `shell_screen=confirm shell_visible=true
  shell_layer=30 league_layer=32 league_mode=system`: the dialog was drawn under
  the sheet that raised it.

## Expected

`QUIT` from the season System sheet shows a visible "Quit Football Sim?"
confirmation on top of the sheet; `CANCEL` or `Esc` dismisses it and returns to
the sheet with the season intact; `QUIT` closes the game.

## Proof

A real windowed run (not headless) on merged `main`:

```
SHEET mode=system hub_open=true
AFTER_QUIT shell_screen=confirm shell_visible=true shell_layer=40 league_layer=32 league_visible=true league_mode=system season_active=true
AFTER_ESC shell_screen= shell_visible=false shell_layer=30 league_layer=32 league_visible=true league_mode=system season_active=true
AFTER_CANCEL shell_screen= shell_visible=false shell_layer=30 league_layer=32 league_visible=true league_mode=system season_active=true
CONFIRM_UP shell_screen=confirm shell_layer=40
CONFIRM_CLICK_SENT
exit=0
```

The probe booted `scenes/main.tscn`, built a generated season, advanced three
matchdays, opened the hub's `SYSTEM` door and pressed `QUIT` through the
scene's own pointer path (`scene._input`), then pressed `Esc`, then the
`CANCEL` button, then the red `QUIT` button.

- `shell_layer=40` against `league_layer=32`: the confirmation is stacked above
  the season sheet (it used to stay on 30).
- After `Esc` and after `CANCEL`: the shell closes and drops back to 30, the
  system sheet is on screen again (`league_mode=system`) and the season is still
  loaded (`season_active=true`).
- The final `QUIT` press closed the process with exit code 0; the probe would
  have exited 42 and printed `STILL_RUNNING` had the button not reached the
  dialog.

### Screenshots

![The System sheet before QUIT: QUICK SAVE, SAVE AS, LOAD, MAIN MENU, QUIT](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-123-system-sheet.jpg)

![The confirmation now draws over the sheet: red QUIT and grey CANCEL are fully visible](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-123-quit-confirm.jpg)

![After Esc: the dialog is gone and the System sheet is back with the season intact](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-123-after-esc.jpg)

## Notes

- Acceptance: visible/answerable confirmation (screenshot + `shell_layer=40`);
  `Esc`/`CANCEL` returns to the sheet with the season (log lines above);
  `QUIT` closes the game (exit 0); UX fix merged in `2b35491`.
- Regression cover: `tests/test_league_system.gd`
  `test_quit_from_the_system_sheet_raises_an_answerable_confirm` (stack order,
  Esc, CANCEL) and `tests/test_menu_nav.gd` (layer returns to 30 after a
  match-side cancel). `test_league_system.gd` + `test_menu_nav.gd`: 34/34 pass on
  this tree.
- The capture probe was a temporary `extends SceneTree` script and is not
  committed; it repeated the merged PR's own walk (hub → SYSTEM → QUIT).
