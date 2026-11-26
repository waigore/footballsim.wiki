# Evidence — issue #276

- Issue: https://github.com/waigore/footballsim/issues/276
- PRs: https://github.com/waigore/footballsim/pull/291 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, real `scenes/main.tscn` at
  1600x900 and at the phone design space (727x409 units), plus the headless
  suite (`test_hud_chrome.gd`, `test_match_mode.gd`, `test_match_input.gd`)

## Expected

At full time the play-state line no longer says `LIVE`, and `PAUSE`/`SKIP` are
not offered as live-match controls.

## Proof

### Screenshots

Desktop, 1600x900, at the final whistle. The state line under the control bar
reads `FULL TIME · MATCH OVER`; `PAUSE`, the speed door (`1x`) and `SKIP` sit
dimmed in their usual places and answer nothing, while `HIGHLIGHTS`, `WIDE`,
`LEAGUE`, `PLAY AGAIN` (gold, the way on) and `MENU` stay bright. The ticker
holds the whistle line instead of falling back to `LIVE`.

![desktop full time](images/issue-276-desktop-fulltime.png)

The phone design space (727x409 units): the same three doors dim out, `PLAY AGAIN`
takes the gold, and the compact state line reads `FULL TIME · MATCH OVER`.

![phone full time](images/issue-276-phone-fulltime.png)

In play on the same build, so the contrast is two stills from one build rather
than a claim: the three doors are bright and live, `HIGHLIGHTS` carries the gold,
and the state line names the view.

![desktop in play](images/issue-276-desktop-in-play.png)

### Logs

```text
desktop full time: vp=(1600.0, 900.0) bar=[P: (347.0, 834.0), S: (906.0, 46.0)]
  door mode [P: (575.0, 834.0), S: (108.0, 46.0)]
  door camera [P: (803.0, 834.0), S: (108.0, 46.0)]
  door league [P: (917.0, 834.0), S: (108.0, 46.0)]
  door restart [P: (1031.0, 834.0), S: (108.0, 46.0)]
  door menu [P: (1145.0, 834.0), S: (108.0, 46.0)]
  dead cell 0 [P: (347.0, 834.0), S: (108.0, 46.0)] press=
  dead cell 1 [P: (461.0, 834.0), S: (108.0, 46.0)] press=
  dead cell 3 [P: (689.0, 834.0), S: (108.0, 46.0)] press=
STATE FULL TIME  ·  MATCH OVER
CHIP shown=false over=false
RESTART door=PLAY AGAIN
phone full time: vp=(727.2727, 409.0909) bar=[P: (24.0, 343.0909), S: (679.2727, 46.0)]
  dead cell 0 [P: (24.0, 343.0909), S: (70.14141, 46.0)] press=
  dead cell 1 [P: (100.1414, 343.0909), S: (70.14141, 46.0)] press=
  dead cell 3 [P: (252.4242, 343.0909), S: (70.14141, 46.0)] press=
desktop in play: vp=(1600.0, 900.0) bar=[P: (290.0, 834.0), S: (1020.0, 46.0)]
  dead cell 0 [P: (290.0, 834.0), S: (108.0, 46.0)] press=pause
  dead cell 1 [P: (404.0, 834.0), S: (108.0, 46.0)] press=speed
  dead cell 3 [P: (632.0, 834.0), S: (108.0, 46.0)] press=skip
```

`press=` is empty on every cell at full time — the overlay answers no door there,
so a press reaches the pitch instead of stamping `PAUSED` over the result — and it
answers `pause` / `speed` / `skip` in play, which is the reading the issue
reported on a finished match. `CHIP ... over=false` is the pulsing `SIMULATING`
chip suppressed at the whistle while still shown in play.

Suite: 218 tests passed across the 12 impacted suites; patch coverage 97%;
e2e smoke `SMOKE OK MUN 0-2 MCI`.

## Notes

- [DR-20261126-20](dr-20261126-20) records the reading; the capture script is
  `tools/issue276_shots.gd` (run on a display).
- Covered by `test_a_finished_match_offers_no_play_doors`,
  `test_ticker_keeps_the_whistle_line_after_full_time`,
  `test_the_state_line_and_chip_leave_with_the_whistle` and
  `test_the_play_keys_stop_at_the_whistle`.