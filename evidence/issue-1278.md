# Evidence — issue #1278

- Issue: https://github.com/waigore/footballsim/issues/1278
- PRs: [#1316](https://github.com/waigore/footballsim/pull/1316) — merged `20f69c03`
- Platform(s) exercised: macOS 27.2.1 (Apple M5), Godot 4.7.2 — the real game scene at 1600×900, real key events through the game's own input path.
- Playtest finding: F4 on [ux-playtest-20261206](ux-playtest-20261206).

## Expected

`ENTER` confirms and `ESC` cancels the quit/new-season confirm, with a visible focus state.

## Proof

### The card on open — the red QUIT carries the ring and the hint names both keys

![Quit confirm on open](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1278-confirm-default.png)

### After pressing RIGHT — the ring moves to CANCEL, so ENTER would cancel

![Quit confirm with CANCEL focused](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1278-confirm-cancel.png)

### Measured (in-engine)

```text
CONFIRM screen=confirm focus=confirm hint=ENTER QUIT · ESC CANCEL
AFTER RIGHT focus=cancel ok_ring=false no_ring=true
```

And end to end in the suites:

- `test_enter_presses_the_focused_door_and_the_arrows_move_the_ring`: RIGHT moves the ring, ENTER cancels the quit and returns to the menu.
- `test_enter_answers_the_new_season_confirm`: ENTER on `START A NEW SEASON?` confirms and lands on the wizard.
- Both were red before the fix (`ENTER was ignored on the confirm`).

## Notes

- `AppShellInput.confirm_key` routes `ENTER`/`KP_ENTER` to the focused door and `LEFT`/`RIGHT`/`TAB` to the focus toggle; `ESC` still cancels.
- `DoorButton.set_focused` paints a 2-unit gold border; `ConfirmSheet` starts with `QUIT`/`START` focused and clears the ring on close.
- Touch keeps `TAP CANCEL TO STAY`, which already named its door.
