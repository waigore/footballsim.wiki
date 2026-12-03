# Evidence — issue #969

- Issue: https://github.com/waigore/footballsim/issues/969
- PRs: https://github.com/waigore/footballsim/pull/986 (merged)
- Platform(s) exercised: desktop Linux (X11, Xvfb), Godot 4.7.2, 1600x900 live capture

## Expected

Leaving a watched match before full time finishes it behind the hub: the fixture is recorded and
`CONTINUE` moves the clock on. The hub never stays on `FINISHING THE WATCHED MATCH`.

## Proof

### Root cause

`LeagueWatch.tick` dropped its engine once the fast-forward reached full time and only told the
season through `PLSimStats.record_match`. That call is the only path that clears
`season.finishing`, and it is skipped once the broadcast has already set `result_recorded`. The
engine was then gone while the season still believed it was finishing, so the fixture stayed
pending, the played counter froze, and `CONTINUE` returned early for the rest of the session.

The watch now always hands its finished engine to the season after the broadcast's own recording,
so the fixture is written and the caption clears whether or not the global result was recorded.

### Tests

`tests/test_clip_wait.gd::test_a_leftover_watch_still_hands_the_season_back` fails on the old
code (`season.finishing` stuck true, fixture never recorded) and passes with the fix. The mapped
suites `test_clip_wait`, `test_goal_highlights`, `test_match_phase_constraints`,
`test_match_report_constraints` all pass (147 tests).

### Screenshot

![Today's Fixtures hub after the fix](images/ux-pr969b-league-hub.png)

## Notes

The capture is the live `league-hub` catalogue shot used for the `ux-vlm` PR gate. The hub paints
the day and the played counter with no `FINISHING THE WATCHED MATCH` suffix.
