# Evidence — issue #277

- Issue: https://github.com/waigore/footballsim/issues/277
- PRs: https://github.com/waigore/footballsim/pull/285 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, real `scenes/main.tscn` at
  1600x900 and at the phone design space (913x411 units)

## Expected

With a match waiting behind the menu, the obvious confirm key returns to that
match, or `RESUME MATCH` is the primary door and carries a shortcut.

## Proof

### Screenshots

Cold start — `START SIM` keeps the gold, the footer prints `ENTER  START SIM`
(unchanged behaviour):

![cold-start menu](images/issue-277-desktop-cold.png)

A paused match behind the menu — `RESUME MATCH` leads the column in gold with
`ENTER`, `START SIM` follows with `T`, and the footer prints
`ENTER  RESUME MATCH     ESC  QUIT`:

![waiting-match menu](images/issue-277-desktop-waiting.png)

The advertised key pressed for real (`Enter`), which lands back in the match:

![after Enter](images/issue-277-desktop-after-enter.png)

The phone design space (913x411 units), where the six-door column still fits
with `RESUME MATCH` leading:

![phone waiting menu](images/issue-277-phone-waiting.png)

### Logs

```
POSE desktop cold vp=(1280.0, 720.0) has_match=false primary=start footer=ENTER  START SIM     ESC  QUIT
  door start        rect=[P: (89.6, 360.0), S: (340.0, 50.4)] hint=ENTER gold=true
  door new_league   rect=[P: (89.6, 422.4), S: (340.0, 50.4)] hint=N gold=false
  door load_league  rect=[P: (89.6, 484.8), S: (340.0, 50.4)] hint=L gold=false
  door settings     rect=[P: (89.6, 547.2), S: (340.0, 50.4)] hint=S gold=false
  door quit         rect=[P: (89.6, 609.6), S: (340.0, 50.4)] hint=ESC gold=false
POSE desktop waiting vp=(1280.0, 720.0) has_match=true primary=resume footer=ENTER  RESUME MATCH     ESC  QUIT
  door resume       rect=[P: (89.6, 360.0), S: (340.0, 44.0)] hint=ENTER gold=true
  door start        rect=[P: (89.6, 411.2), S: (340.0, 44.0)] hint=T gold=false
  door new_league   rect=[P: (89.6, 462.4), S: (340.0, 44.0)] hint=N gold=false
  door load_league  rect=[P: (89.6, 513.6), S: (340.0, 44.0)] hint=L gold=false
  door settings     rect=[P: (89.6, 564.8), S: (340.0, 44.0)] hint=S gold=false
  door quit         rect=[P: (89.6, 616.0), S: (340.0, 44.0)] hint=ESC gold=false
ENTER resumed=true select_open=false paused=false shell_active=false hud=true
POSE phone waiting vp=(730.6667, 411.0) has_match=true primary=resume footer=TAP A DOOR TO BEGIN
  door resume       rect=[P: (51.14667, 129.0), S: (340.0, 44.0)] hint=ENTER gold=true
  ... every door 44 units tall, all inside the viewport
```

The old behaviour (reproduced on the shipped build): `Enter` at this menu set
`select_open=true` — the fixture picker — and nothing resumed the match.

### Tests

```
gd-tools test tests/test_menu_nav.gd                                  30 passed
gd-tools test <shell/UX impacted suites, 9 files>                    119 passed
python tools/lint_arch.py                                            arch-lint OK
```

New cases: `test_a_waiting_match_makes_resume_the_gold_door`,
`test_enter_returns_to_the_waiting_match`,
`test_start_sim_keeps_a_key_beside_resume` (cold start still answers `Enter`).

### Wiki

- [UX — Main menu](ux/main-menu): doors, actions, states and platform notes now
  read Resume-first while a match waits.
- [UX](ux): cold-start flow says `RESUME MATCH` is the gold door under `Enter`.
- [DR-20261126-19](dr-20261126-19) and Design Changelog.

## Notes

The fix keeps the confirm key honest by construction: `Enter` resolves to
`MenuScreen.primary_id(has_match)` and then takes the same click path a pointer
takes, and the footer/hints/paint pass all read that one function. A cold start
is byte-for-byte the old menu.
