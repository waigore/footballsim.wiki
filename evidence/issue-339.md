# Evidence — issue #339

- Issue: https://github.com/waigore/footballsim/issues/339
  (sub-issues #340 behaviour, #341 wiki, #342 CI gate)
- PRs: [#347](https://github.com/waigore/footballsim/pull/347) (merged)
- Platform(s) exercised: Linux xvfb, Godot 4.7.2, the real `scenes/main.tscn`
  at 1600x900 and at a phone's design space (727x409 units, `ui_scale` 2.2);
  headless suites `test_hud_toggle.gd` / `test_hud_chrome.gd` /
  `test_hud_layout.gd`

## Expected

Hide HUD clears overlay chrome only. With the chrome fully gone the live
on-pitch action — kit tokens, shirt numbers, near-ball surnames, ball, trails,
focus ring, named official — stays painted, and only the chrome bands leave.

## Proof

### Screenshots

The chrome up, for comparison (the `match-hud` catalogue screen):

![Desktop, HUD shown, 1600x900](images/ux-20261127-l-hud-shown-1600.png)

The pose the issue is about — HUD fully hidden, `slide == 0.0`: kits, shirt
numbers and near-ball surnames still on the pitch, no bands, only the
scoreboard, the match cards and the never-hiding pill. This is the
`match-hud-hidden` catalogue baseline the UX VLM gate grades:

![Desktop, HUD hidden, 1600x900](images/ux-20261127-l-hud-hidden-1600.png)

A phone's design space (`ui_scale` 2.2, follow camera) with the chrome hidden —
the same rule at handset scale:

![Phone, HUD hidden](images/ux-20261127-p-hud-hidden.png)

### Logs

`xvfb-run -a godot --path . --resolution 1600x900 --script res://tools/issue339_shots.gd`

```text
SHOT shots/issue339_desktop_shown.png (1600, 900)
desktop shown: design vp=(1600.0, 900.0) compact=false hidden=false shown=true slide=1.00 names=true numbers=22
SHOT shots/issue339_desktop_hidden.png (1600, 900)
desktop hidden: design vp=(1600.0, 900.0) compact=false hidden=true shown=false slide=0.00 names=true numbers=22
SHOT shots/issue339_desktop_midslide.png (1600, 900)
desktop midslide: design vp=(1600.0, 900.0) compact=false hidden=false shown=false slide=0.50 names=true numbers=22
SHOT shots/issue339_phone_hidden.png (1600, 900)
phone hidden: design vp=(727.2727, 409.0909) compact=true hidden=true shown=false slide=0.00 names=true numbers=22
EXIT touch=true scale=2.2
```

`numbers=22` is the count of shirt numbers the roster band paints through its
own gates (phone size rule and viewport cull): all 22 players are labelled at
slide 1.0, at slide 0.5 and at slide 0.0.

The CI gate (`tests/test_hud_toggle.gd`, 15 tests) read against the paint path
instead of a framebuffer:

```text
RED (paint path reverted to the fade):
test_a_hidden_hud_keeps_the_shirt_numbers_and_surnames | failed |
  HUD hidden: the #31 shirt number left the pitch; … (every token) …
  a near-ball surname left the pitch with the HUD
1 failed, 14 passed, 0 skipped

GREEN (this branch):
│    55 │     55 │      0 │       0 │    1.81s │   # hud_toggle + hud_chrome + hud_layout
│   113 │    113 │      0 │       0 │    3.37s │   # the eight impacted suites
```

`python tools/ux_vlm/test_catalogue.py` → `test_catalogue: OK`;
`python tools/lint_arch.py` → `arch-lint OK`;
`python tools/lint_docs_words.py` → all 12 docs ≤ 500 words.

## Notes

- Behaviour (#340): `world_labels` is no longer gated on the chrome slide and
  the overlay surface's string-alpha multiplier is gone, so numbers and
  surnames paint at full strength in every pose. Chrome, the match-event cards
  and the pill are unchanged; `test_the_chrome_slides_away_and_leaves_the_score_and_the_toggle`
  and `test_a_hidden_hud_plays_again_from_the_full_time_card` still pass.
- Wiki (#341): [UX — Match screen](../ux/match-screen) now splits "what leaves"
  (chrome) from "what stays — the pitch's own action"; the token-fade clause of
  [DR-20261125-13](../dr-20261125-13) is marked superseded and
  [DR-20261127-04](../dr-20261127-04) + the changelog carry the rule;
  [UX — Visual rubrics](../ux-visual-rubrics) lists the new screen and rubric.
- CI (#342): `match-hud-hidden` is in `tools/ux_vlm/screens.yaml` (overlay) with
  the shot above as its desktop baseline, `pitch-action` is a new rubric in
  `rubrics.yaml`, and `test_catalogue.py` asserts both — so a PR touching
  `scripts/ui/hud*.gd` grades the hidden pose, and tier 2 grades it every run.
- The phone's wide framing still waits for a zoomed-in view before drawing
  numbers (the size rule is unchanged); the phone shot is the follow camera a
  handset opens in, which is where the labels are drawn.
