# Evidence — issue #364

- Issue: https://github.com/waigore/footballsim/issues/364
- PRs: [#366](https://github.com/waigore/footballsim/pull/366) (merged)
- Platform(s) exercised: macOS arm64 desktop at 1600x900 (windowed run,
  viewport read-back); headless for the full-match logs and the suites.

## Expected

- Live Highlights and Goals only play the action back instead of re-simming it.
- A goal-triggered replay still shows that goal, and the live score still counts
  it afterwards.
- Goals only still ignores shots, corners, cards and missed penalties.
- After playback the live match resumes from the real post-trigger state.

## Proof

### Screenshots

Live goal clip in Goals only, first half MUN v MCI. `◀ REPLAY` is up, the status
line reads `GOALS ONLY · LIVE`, and the scoreboard still reads `MUN 1–0 MCI`
while the clip runs — the goal that triggered the replay is on the board:

![Live goal clip, opening pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-364-live-clip-open-1600.png)

The same clip at its goal frame: the ball is in the net at the MCI end and the
goal card still reads `IT'S IN! B. Šeško scores – MUN 1-0 MCI`. Nothing is
simulated twice — this is the recorded frame being drawn:

![Live goal clip, goal frame](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-364-live-clip-goal-1600.png)

### Logs

Full matches, seed 1000, MUN v MCI, both replay views, driven headless through
the real scene. `ENGINE_HELD` compares `engine.sim_tick` across each clip, and
`max_ball_err` / `max_pose_err` compare the engine's ball and every bound body
against the blended ring pose on every clip frame — 0.0 means the picture is the
recording, not a fresh roll:

```text
goals CLIP open #1 clock=154.0 board=[0, 1] held=[0, 1] frames=17 length=7.5
goals GOAL_FRAME shown t=6.5 board=[0, 1]
goals CLIP close #1 clock=161.9 board=[0, 1] sim_tick=9712
goals CLIP open #2 clock=1182.5 board=[0, 2] held=[0, 2] frames=17 length=7.5
goals CLIP close #2 clock=1190.2 board=[0, 2] sim_tick=71412
goals CLIP open #3 clock=3773.6 board=[0, 3] held=[0, 3] frames=17 length=7.5
goals CLIP close #3 clock=3781.5 board=[0, 3] sim_tick=226890
goals RESULT phase=full_time board=[0, 3] goals_seen=3 clips=3 frames_shown=675 goal_frames=87
goals SCORE goals 0-3 vs board [0, 3] MATCH
goals ENGINE_HELD yes max_ball_err=0.0 max_pose_err=0.0
highlights RESULT phase=full_time board=[0, 3] goals_seen=3 clips=28 frames_shown=6378 goal_frames=87
highlights SCORE goals 0-3 vs board [0, 3] MATCH
highlights ENGINE_HELD yes max_ball_err=0.0 max_pose_err=0.0
```

Before the fix the same seed finished **0-0** in Goals only while opening two
goal clips. It now finishes 0-3, matching the full-match baseline, in both
replay views.

Tier 1 suites (`tests/test_goal_highlights.gd`, `tests/test_match_mode.gd`),
50 tests, each acceptance bullet pinned:

```text
[OK] All 50 test(s) passed.
Patch coverage gate: PASS (83% vs 80% required)
```

The suite asserts, per the issue's contract:

- **Score does not regress** — the board is compared to the held score on every
  step of a goal clip, and again after it closes.
- **RNG poison** — `engine.rng.state` is scrambled after the clip opens; the
  goal frame still shows and the poses still track the ring.
- **Live engine does not tick the clip window** — `engine.sim_tick` is unchanged
  across the clip.
- **Poses match the ring** — ball and bodies are compared to
  `GoalHighlight.blend` of the recorded frames (tolerance 0.02 / 0.05).
- **Resume from post-trigger state** — score, clock and phase after the clip
  equal the held state captured at open, not a divergent re-sim.
- **Goals only opens only for goals** — shots, corners, cards and a missed
  penalty queue nothing; a scored goal does.

## Notes

- Design record: [DR-20261127-07](dr-20261127-07).
- Wiki pages updated: [Match screen](ux/match-screen) (a replay is a playback,
  not a second try) and [Match](match) (the snapshot ring cuts report clips; a
  live rewind no longer restores one).
- Out of scope, as the issue says: `from_dict` completeness, UX VLM stills and
  `e2e_smoke`.
