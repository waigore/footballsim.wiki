# Evidence — issue #100

- Issue: https://github.com/waigore/footballsim/issues/100
- PRs: (linked when the fix PR opens)
- Platform(s) exercised: macOS desktop (Godot 4.7.2, real scene, windowed capture)

## Expected

- Continue on the hub opens the next pending watched fixture on a day that still
  holds watches.
- A watched match played to full time saves its physical result, and today's
  fixtures and reports show it.
- Leaving a watched match early finishes the rest of that match at its fastest
  on the physics engine and saves the same result.
- The hub and wiki wording match this Continue and leave-match behaviour.

## Proof

### Screenshots

Hub with a watch marked: the caption reads `TODAY'S FIXTURES · CONTINUE OPENS THE
NEXT WATCH` and `ARS v BOU` carries the `WATCH` chip.

![Hub with a pending watch](images/issue-100-hub-watch.png)

Continue pressed (no row tapped): the viewer opens the watched fixture —
`CONTINUE viewer paused=false home=ARS away=BOU watching=gw01-ARS-BOU`.

![Continue opened the watched match](images/issue-100-viewer.png)

`MENU` pressed in the viewer before full time: the hub comes back at once and its
caption reads `GW 1 · 0 OF 380 PLAYED · FINISHING THE WATCHED MATCH`; the finished
AUTO fixtures already show on the table beside it.

![Hub while the left-behind match finishes](images/issue-100-finishing.png)

The leftover match reaches full time on its own and lands on the save: the tool
printed `FINISHED slices=1458 settling=false played=true score=[5, 1]`.

![Hub after the left-behind result landed](images/issue-100-hub-result.png)

The stored report of that fixture — the engine's own goals, cards and the six
stored goal clips (goals with no live capture fall back to a generated clip):

![Report of the saved watched result](images/issue-100-report.png)

### Logs

```text
$ godot --path . --script res://tools/league_watch_shots.gd
SHOT issue-100-hub-watch
HUB pending=gw01-ARS-BOU watch chip=1
CONTINUE viewer paused=false home=ARS away=BOU watching=gw01-ARS-BOU
SHOT issue-100-viewer
LEAVE settling=true hub finishing=true
SHOT issue-100-finishing
FINISHED slices=1458 settling=false played=true score=[5, 1]
SHOT issue-100-hub-result
SHOT issue-100-report
EXIT ok fixture=gw01-ARS-BOU
```

```text
$ gd-tools test tests/test_league_season.gd tests/test_league_ui.gd
17 + 34 tests passed
```

## Notes

- `tests/test_league_season.gd` pins the clock side: a Continue reports the
  watched fixture as `pending`, the engine plays a left-behind match out both
  halves with `run_to_full_time`, and the recorded score is the engine's.
- `tests/test_league_ui.gd` pins the surface side: Continue opens the viewer,
  `MENU` returns the hub with `settling`, the sheet's own frame finishes the
  match and saves it, a result that lands behind the main menu does not pop the
  hub over it, and a new match drops a leftover watch instead of writing it.
- Wiki follow-up: [Season](https://github.com/waigore/footballsim/wiki/season),
  [UX — League season](https://github.com/waigore/footballsim/wiki/ux/league-season)
  and [UX — Match screen](https://github.com/waigore/footballsim/wiki/ux/match-screen)
  now say Continue opens pending watches and that an early exit finishes and
  saves the match
  ([DR-20261124-06](https://github.com/waigore/footballsim/wiki/dr-20261124-06)).
