# Evidence — issue #158

- Issue: https://github.com/waigore/footballsim/issues/158
- PR: [#160](https://github.com/waigore/footballsim/pull/160) (`fix/match-hud-toggle-158`)
- Platform(s) exercised: Linux desktop, real windowed run at 1600×900 (OpenGL
  compatibility renderer under Xvfb), and the same scene forced into the phone
  overlay (design space 727×409, `ui_scale = 2.2`, touch copy). No handset run
  was made; the phone shot is the design space a handset presents, not a device
  capture.
- Record: [DR-20261125-13](https://github.com/waigore/footballsim/wiki/dr-20261125-13)

## Expected

From the issue's acceptance:

- Desktop and mobile: the control and `U` slide the chrome on/off; the
  scoreboard and the HT/FT banners stay; the discreet toggle is always visible.
- The choice persists across a restart and is editable on the Settings sheet.
- A phone match starts in follow; the desktop still starts wide.
- The animation is smooth and non-blocking; the sim keeps running.

## Proof

### The chrome slides away, the score and the cards stay

![Chrome up: every band, with the HIDE HUD pill above the ticker](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-desktop-shown.jpg)

![Half way through the glide: the top row lifting and the bottom strip dropping](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-desktop-midslide.jpg)

![Chrome hidden: scoreboard, paused banner and the SHOW HUD pill only](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-desktop-hidden.jpg)

The captured run printed the pill and the state at every pose:

```text
desktop shown: design vp=(1600.0, 900.0) pill=[P: (24.0, 736.0), S: (132.0, 30.0)] shown=true slide=1.00
desktop hidden: design vp=(1600.0, 900.0) pill=[P: (24.0, 736.0), S: (132.0, 30.0)] shown=false slide=0.00
phone shown: design vp=(727.2727, 409.0909) pill=[P: (24.0, 231.0909), S: (132.0, 44.0)] shown=true slide=1.00
phone hidden: design vp=(727.2727, 409.0909) pill=[P: (24.0, 231.0909), S: (132.0, 44.0)] shown=false slide=0.00
```

The pill is the same rect in both states, clears the commentary ticker and the
control bar at every size the layout suite checks, and is 44 design units tall
on touch.

![The pill, zoomed: HIDE HUD with the U hint](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-pill-zoom.jpg)

### The whistle card outlives the chrome

![Half time with the chrome hidden: the whistle card still reads over the pitch](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-desktop-hidden-halftime.jpg)

![The whistle card, zoomed](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-whistle-kept.jpg)

### The phone opens in follow

The opening camera is `MatchView.default_follow()` — `OS.has_feature("mobile")` —
read once into the scene's `camera_follow`. The headless desktop run reports
`follow=false`; a phone build initialises true and `C` still switches either
way. `tests/test_hud_toggle.gd` pins the rule against the platform feature so a
desktop build can never silently open tracking the ball.

### Settings reads and writes the same preference

![Settings, MATCH HUD ON](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-settings-on.jpg)

![Settings, MATCH HUD OFF](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-settings-off.jpg)

![The two rows, zoomed](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-settings-rows.jpg)

Clicking the switch writes `ui/hud_visible` and hands the choice to the match
at once. The volume row keeps its shipped geometry; the switch is 44 units tall
and inside the card at 1600×900 and at the phone design space (411 units tall).

### The phone layout

![Phone design space, chrome up](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-phone-shown.jpg)

![Phone design space, chrome hidden](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-158-phone-hidden.jpg)

### Tests

`tests/test_hud_toggle.gd` (11 tests) covers the prefs round trip and the
`ui/hud_visible` key beside `bgm_volume`, the wrong-type fallback, the pill's
geometry at three desktop and three phone design sizes, the glide (half way
after half the time, finished after it) and the doors a hidden band no longer
answers, the sim ticking while the chrome is hidden, `U` and the pill agreeing,
the Settings switch reading/writing the same pref and applying it without an
animation, and the opening camera rule. `tests/test_hud_chrome.gd` now counts
the pill among the overlay's doors.

```text
[OK] All 11 test(s) passed.      (tests/test_hud_toggle.gd)
[OK] All 97 test(s) passed.      (hud toggle, chrome, layout, prefs, menu nav, touch flow, match input)
```

## Notes

The wiki follow-up the issue asks for is done: [UX — Match
screen](https://github.com/waigore/footballsim/wiki/match-screen) documents what
leaves, what stays, the pill, `U`, the saved pref and the mobile camera default;
[UX — Settings](https://github.com/waigore/footballsim/wiki/settings) gains the
MATCH HUD row and both pref keys; the decision is
[DR-20261125-13](https://github.com/waigore/footballsim/wiki/dr-20261125-13).
