# Evidence — issue #780 (match-engine goal-clip director)

- Issue: https://github.com/waigore/footballsim/issues/780
- Parent: [#779](https://github.com/waigore/footballsim/issues/779)
- PRs: https://github.com/waigore/footballsim/pull/794 (merged),
  https://github.com/waigore/footballsim/pull/807 (merged)
- Platform(s): headless Linux desktop (shared sim).

## Expected

`GoalClipDirector.play(request, sides, seed)` plays one report goal as a short
directed MatchEngine chance and always finishes as that goal. The engine fields
the report's XI; directed mode suspends clock-end, manager ticks and the AI's
own ball decisions while steering, ball physics and the referee keep running.
`shoot_ball(..., force_goal)` sets `planned_goal`, aims away from the keeper and
keeps the assist. A tagged penalty is a restart taken by the report's scorer.

## Proof

`scripts/sim/goal/goal_clip_director.gd` + `goal_clip_cast.gd` +
`goal_clip_drive.gd` implement the contract from the issue. Engine changes:
`MatchEngine.new(..., sides, directed)`, `shoot_ball(..., force_goal)`, and the
`directed` no-ops in `match_engine_clock.gd` / `match_engine_core.gd`.

`tests/test_goal_highlights.gd` proves:

- `test_the_clip_ends_with_the_reported_goal` — the clip opens before the goal
  and ends with the ball in the net.
- `test_an_away_goal_is_mirrored` — an away goal lands in the away net with no
  manual mirror.
- `test_a_penalty_clip_reads_and_plays_as_a_spot_kick` — the report's scorer
  takes the penalty, not `_best_penalty_taker`.
- `test_the_reported_men_play_their_parts` — the report's XI fields the run and
  the tagged assist is credited.
- `test_the_engine_moves_the_bodies_and_keeps_the_referee` — bodies, ball and
  referee move by the engine.
- `test_every_seeded_chance_finishes_inside_the_frame` — every seed scores.

## Suites

```text
gd-tools test tests/test_goal_highlights.gd
[OK] all tests passed (part of the 95-test clip/match-report run)
```
