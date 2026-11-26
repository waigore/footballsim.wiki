# Evidence — issue #249

- Issue: https://github.com/waigore/footballsim/issues/249
- PRs: https://github.com/waigore/footballsim/pull/254 (merged, the control and
  the engine hand-off), https://github.com/waigore/footballsim/pull/256 (merged,
  the short-sheet placement)
- Platform(s) exercised: desktop 1600x900; handset design spaces 411 and 360 dp
  in landscape, and 375 and 411 dp in portrait, through the handheld chrome
  scale; headless picker, briefing and parity suites

## Expected

The fixture picker offers Allow draw (default) or Extra time & pens, on desktop
and on a phone, and a match level after 90 plays extra time and a shootout when
the second is chosen.

## Proof

### Screenshots

After — desktop 1600x900, the default Allow draw:

![Desktop picker with the finish chips](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-249-after-desktop.png)

After — 411 dp handset (913x411 design units):

![411 dp handset](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-249-after-phone-913x411.png)

After — 360 dp handset (640x360 design units), the pose the first fix got wrong:
the chips now sit clear of KICK OFF and RANDOM:

![360 dp handset](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-249-after-phone-640x360.png)

### Logs

`xvfb-run -a godot --path . --resolution 1600x900 --script res://tools/check249_shots.gd`:

```text
=== desktop_1600x900 vp=(1280.0, 720.0) touch=false mode=draw
  chip draw [P: (486.0, 431.6), S: (150.0, 24.0)] h=24.0
  chip extra [P: (644.0, 431.6), S: (150.0, 24.0)] h=24.0
  door confirm [P: (442.0, 471.6), S: (190.0, 50.0)]
  door random [P: (648.0, 471.6), S: (190.0, 50.0)]
=== phone_913x411 vp=(730.6667, 411.0) touch=false mode=draw
  chip draw [P: (211.3333, 252.38), S: (150.0, 24.0)] h=24.0
  chip extra [P: (369.3333, 252.38), S: (150.0, 24.0)] h=24.0
  door confirm [P: (167.3333, 292.38), S: (190.0, 50.0)]
  door random [P: (373.3333, 292.38), S: (190.0, 50.0)]
=== phone_640x360 vp=(640.0, 360.0) touch=false mode=draw
  chip draw [P: (166.0, 222.8), S: (150.0, 24.0)] h=24.0
  chip extra [P: (324.0, 222.8), S: (150.0, 24.0)] h=24.0
  door confirm [P: (122.0, 262.8), S: (190.0, 50.0)]
  door random [P: (328.0, 262.8), S: (190.0, 50.0)]
```

Nine design spaces, chip row against the fixed doors (PR #256):

```text
vp=(1600.0, 900.0) chip=517.0..541.0 doors=557.0..607.0 ok
vp=(1280.0, 800.0) chip=475.0..499.0 doors=515.0..565.0 ok
vp=(1024.0, 600.0) chip=362.0..386.0 doors=402.0..452.0 ok
vp=(913.0, 411.0)  chip=252.4..276.4 doors=292.4..342.4 ok
vp=(800.0, 480.0)  chip=292.4..316.4 doors=332.4..382.4 ok
vp=(640.0, 360.0)  chip=222.8..246.8 doors=262.8..312.8 ok
vp=(640.0, 300.0)  chip=188.0..212.0 doors=228.0..278.0 ok
vp=(411.0, 914.0)  chip=522.9..546.9 doors=562.9..612.9 ok
vp=(375.0, 812.0)  chip=480.0..504.0 doors=520.0..570.0 ok
overlapping poses: 0
```

`gd-tools test tests/test_pre_match.gd` — 32 pass, including
`test_the_picker_doors_never_cover_the_winner_control`.

`gd-tools coverage diff --patch --base origin/main --patch-fail-under 80` —
100% of the #256 patch.

## Notes

- A fresh picker reads `winner_mode == "draw"`. `click("win:extra")` and
  `click("win:draw")` switch the choice, and `FixtureSheet.start` hands
  `requires_winner = true` to the engine for `extra` and leaves it false for
  `draw`, so a friendly still ends level by default.
- `SKIP` fast-forwards the same engine, so it honours the choice; every
  competition fixture leaves the flag false.
- The extra-time and shootout rules themselves are unchanged: the picker only
  turns on the winner-required path #238 already ships.
- The first merge (#254) placed the chips under the KICK OFF doors on a short
  sheet. #256 places the doors from the control's bottom edge instead, and the
  suite now walks nine design spaces rather than three.
