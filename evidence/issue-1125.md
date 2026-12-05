# Evidence — issue #1125

- Issue: https://github.com/waigore/footballsim/issues/1125
- PR: https://github.com/waigore/footballsim/pull/1162
- Platform(s) exercised: Linux, Godot 4.7.2 `opengl3` under Xvfb, 1600 × 900; headless
  `gd-tools` suites.

## Expected

At full time the skip status line is cleared and the skip control reads `SKIP`, so the card
does not claim a skip is still running.

## Proof

### Screenshots

The same full-time card, `2 – 2`, with the skip flag still latched (the state the playtest
reached): before the fix the bottom-right keeps `SKIPPING · TO FULL TIME` and the skip
control keeps `STOP`; after the fix the status line reads `FULL TIME · MATCH OVER` and the
control reads `SKIP`.

Before (main @ `36641790`):

![Full-time card with the stale SKIPPING · TO FULL TIME and STOP](images/issue-1125-before.png)

After (PR #1162):

![Full-time card with FULL TIME · MATCH OVER and SKIP](images/issue-1125-after.png)

### Logs

```text
before: phase=full_time skip_armed=true status=SKIPPING  ·  TO FULL TIME skip_door=STOP
after:  phase=full_time skip_armed=true status=FULL TIME  ·  MATCH OVER skip_door=SKIP
after one process frame: skip_armed=false

gd-tools test tests/test_match_mode.gd — 29 passed
gd-tools test tests/test_league_ui.gd — 37 passed
impacted suites (impact map): 318 passed (test_league_ui re-run alone: 37 passed)
patch coverage: 15/15 lines (100%) against origin/main
merged as 6276d1ed on main; re-run at 67692d0f: tests/test_match_mode.gd 29 passed
(the four skip/HUD tests included; `test_skip_runs_the_match_on_to_the_next_whistle`
fails on roughly one run in three — a pre-existing race in that test, which predates
this fix and exercises skip arming, not the HUD lines)
```

## Notes

Two belts: the playback tick now disarms the skip as soon as the engine sits in a break
phase, before a sheet or the league result card can hold the tick back; and the HUD treats
a finished match as finished — `FULL TIME · MATCH OVER` on the status line, `SKIP` on the
control — even if a latched flag survives. Behaviour for half time and extra time is
unchanged.
