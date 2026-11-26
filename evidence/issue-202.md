# Evidence — issue #202

- Issue: https://github.com/waigore/footballsim/issues/202
- Playtest finding: F4 on [ux-playtest-20261126](ux-playtest-20261126)
- PR: [#236](https://github.com/waigore/footballsim/pull/236), merged `d68b147`
- Change: [DR-20261126-11](dr-20261126-11) — a hidden HUD's card is the door it
  names, and the Settings row says what `ON` shows
- Platform(s) exercised: Linux desktop, a real windowed run at 1600×900 (OpenGL
  compatibility renderer under Xvfb), and the same scene forced into the phone
  overlay (design space 727×409, `ui_scale = 2.2`, touch copy). No handset run
  was made this time; the finding itself came from the Android 16 emulator at
  2400×1080, 420 dpi.
- Reproduce the shots: `xvfb-run -a godot --path . --script res://tools/issue202_shots.gd`

## Expected

From the issue's acceptance:

- With the match HUD hidden, the full-time card either restarts on tap or names
  a control that is visible.
- The `MATCH HUD` setting label and its description agree on what `ON` means.

## Proof

### The full-time card names a door that is on screen

| Pose | Card hint | Doors the overlay answered with |
|------|-----------|---------------------------------|
| Desktop, chrome up | `PRESS R TO PLAY AGAIN` | pill, bar (incl. `RESTART`), two club doors |
| Desktop, chrome hidden | `PRESS R TO PLAY AGAIN` — a key never leaves with the chrome | pill, two club doors |
| Phone, chrome up | `TAP RESTART TO PLAY AGAIN` — the bar's own door | pill, bar (incl. `RESTART`), two club doors |
| Phone, chrome hidden | `TAP THE CARD TO PLAY AGAIN` | pill, two club doors, **`restart` = the card itself** |

The phone's hidden pose read back the card as a door and a press on it started a
new match:

```text
phone hidden: vp=(727.2727, 409.0909) card=[P: (24.0, 128.0909), S: (429.2727, 145.0)]
  door hud    [P: (24.0, 231.0909), S: (132.0, 44.0)]
  door team_0 [P: (38.0, 26.0), S: (190.0, 58.0)]
  door team_1 [P: (249.2727, 26.0), S: (190.0, 58.0)]
  door restart [P: (24.0, 128.0909), S: (429.2727, 145.0)]
TAP card=[P: (24.0, 128.0909), S: (429.2727, 145.0)] restarts=true phase=restart
```

The pill is registered before every band, so the card that grows into its corner
still cannot take the way back: it is the first door in both drawn lists.

![Phone, MATCH HUD off: the card reads TAP THE CARD TO PLAY AGAIN, with the SHOW HUD pill bottom left](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-phone-hidden.jpg)

![Phone, MATCH HUD on: the card names the bar's RESTART, unchanged](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-phone-shown.jpg)

A league watch keeps its card (its tap goes to the season), and a squeezed card
that prints no hint takes no press; both are pinned in `test_hud_chrome.gd`.

### Desktop keeps the key grammar it shipped

![Desktop at full time, chrome hidden: PRESS R TO PLAY AGAIN, no card door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-desktop-hidden.jpg)

![Desktop at full time, chrome up: the bar carries the RESTART door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-desktop-shown.jpg)

### The paused banner carries the RESUME its bar lost

![Phone, chrome hidden and paused: the banner reads TAP RESUME TO CARRY ON and answers the tap](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-phone-hidden-paused.jpg)

### The Settings row agrees with its switch

`MATCH HUD` now reads `ON SHOWS THE BARS · SCORE AND MATCH CARDS STAY` beside an
`ON` switch, instead of `HIDES THE BARS …` beside a switch that was showing.

![Settings, MATCH HUD on: the caption says what ON shows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-settings-on.jpg)

![Settings, MATCH HUD off: the same caption, the switch now OFF](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-202-settings-off.jpg)

```text
settings vp=(1280.0, 720.0) caption=ON SHOWS THE BARS · SCORE AND MATCH CARDS STAY
```

The caption is only drawn on a roomy card, so this pose is desktop metrics; a
short card drops the caption and keeps `MATCH HUD` beside the switch.

### Headless

- `tests/test_hud_chrome.gd` — every whistle hint by state (half time, keyboard,
  phone with the bar up, phone with the chrome hidden, held league result on
  both platforms), the card as a door only in the hidden state, the pill keeping
  its press, and the paused banner's `RESUME` door.
- `tests/test_hud_toggle.gd` — the real scene: with the chrome hidden a tap on
  the full-time card starts a new match; the Settings caption names `ON` and not
  the hidden state.
- Suite run: 10 impacted suites, 135 tests, all passed; `hud.gd`,
  `hud_banners_band.gd` and `settings_screen.gd` covered by the patch.
