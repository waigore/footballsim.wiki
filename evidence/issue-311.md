# Evidence — issue #311

- Issue: https://github.com/waigore/footballsim/issues/311
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 and at the phone design space (727x409 units), plus the headless suite
  (`test_hud_chrome.gd`)

## Expected

Over a held league result the control bar does not offer a live `PLAY AGAIN`,
and no door advertises a key the card swallows.

## Proof

### Screenshots

A watched Premier League fixture (ARS v BOU) at its whistle. The `FULL TIME`
card is held, the strip is one dimmed piece — no gold door, no key hint under any
caption — and the state line reads `FULL TIME · MATCH OVER`.

![held desktop](images/issue-311-held-whistle-desktop.png)

The same held card at the phone design space: all nine cells (the compact bar
carries `TEAMS`) dim the same way, and every label is still readable.

![held phone](images/issue-311-held-whistle-phone.png)

The contrast — a friendly at the same whistle, where the result is nobody's to
hold. `PLAY AGAIN` takes the gold rule and `R`, and the doors that are not play
stay live.

![friendly desktop](images/issue-311-friendly-whistle-desktop.png)

### Read back from the live game

`tools/issue311_shots.gd`, generated season, one fixture marked `WATCH`:

    HELD phase=full_time holding=true result_hold=true touch=false
    DOORS held desktop = []
    R held=true seed_changed=false clock_changed=false
    DOORS held phone = []
    FRIENDLY phase=full_time holding=false result_hold=false
    DOORS friendly desktop = [hud/U, mode/H, camera/C, league/L, restart/R,
      menu/M, teams/CLUBS, team_0/CLUB, team_1/CLUB]

`tools/league_result_shots.gd` drives the same held card through the scene's own
`_input`: `BAR doors=[]`, then `AFTER R holding=true seed_changed=false
league_open=false` — `R` neither restarts the fixture nor leaves the card, and
`SPACE` still hands the season back (`HUB ... played=true score=[0, 0]`).

### Suite

`gd-tools test tests/test_hud_chrome.gd` — 24 passed. The new case asserts the
held strip has the same doors, captions and order as a friendly's and that none
answers, while a friendly's whistle keeps `mode, camera, league, restart, menu`
live with `PLAY AGAIN` / `R` on the restart door.
