# Evidence — issue #2576

- Issue: https://github.com/waigore/footballsim/issues/2576
- PRs: https://github.com/waigore/footballsim/pull/2593 (merged)
- Platform(s) exercised: headless macOS, Godot 4.7.2 (`gd-tools test`); the fade path is the shared pitch-canvas drawing and replay codec used by desktop and mobile.
- Design Record: [DR-20261225-14](dr-20261225-14)

## Expected

For every out-of-play restart (goal kick, corner, throw-in), the ball finishes its coast, fades out in the run-off, stays hidden for 0.50 s, and fades in on the restart spot — all inside the existing restart wait, with zero changes to match timing, outcomes or random draws. Kick-offs, free kicks and penalties stay immediately visible on their spot. Live play, live highlights and saved replay clips match, and replay blending never streaks the ball across a hidden frame. `C-PHASE-40` proves the invariant in the match-phase constraint registry, prose mirror, oracle and plant corpus while `C-PHASE-18`, `C-PHASE-19`, `C-PHASE-21` and `C-PHASE-25` stay green.

## Proof

### Code and tests (PR #2593)

Implemented:
- `scripts/sim/match_engine/out_sheet/match_out_sheet.gd`: pure `place_state(restart)` returns `pos`, `z`, `alpha`, `placed` for the 0.00–0.25 s fade-out, 0.25–0.75 s hidden gap, 0.75–1.00 s fade-in and settled spot across goal kicks, corners and throw-ins; non-out restarts are immediately placed. `camera_pos(restart)` keeps the camera on the exit during fade-out and moves it to the spot from the hidden gap.
- `scripts/sim/match_engine/match_engine_out_of_play.gd`: `_finish_out` records `end_pos` and `end_z` in the restart out facts.
- `scripts/sim/match_engine/match_engine_restarts.gd`: restart records track `place_elapsed` on match time, `place_clock`, and `place_rng_ok`; base waits are unchanged (throw-in 1.5 s, goal kick 2.4 s, corner 3.2 s).
- `scripts/sim/match_engine/match_engine_snapshot.gd` and `match_ball.gd`: snapshots export placement `alpha`, `place_pos`, `place_z` and `placed`; restore defaults older snapshots to opacity 1.0.
- `scripts/view/actor_layer.gd` and `scripts/view/match_camera.gd`: ball and shadow fade with opacity, hidden ball is not drawn, trail stops appending during fade-out, clears in the hidden gap and stays clear until settled; camera follows the exit then the spot.
- `scripts/sim/goal/goal_highlight.gd`, `scripts/sim/goal/goal_clip_build.gd` and `scripts/view/goal_replay.gd`: frames carry the fourth ball `alpha` element, older 3-element frames default to 1.0, and `blend` holds the visible endpoint's position whenever either endpoint is hidden.
- `scripts/sim/match_engine/match_phase_out_constraints.gd`, `match_phase_restart_checks.gd`, `match_phase_constraints.gd`, `data/match_phase_constraints.json`, `data/match_phase_constraints.md`, `data/match_phase_plants.json`, `data/constraint_ownership.json`: `C-PHASE-40` (Tiers A, B, scope `out`) and its three plants.

Named tests added (all passing):
- `test_the_placement_helper_fades_out_hides_and_fades_in`
- `test_an_out_restart_runs_the_placement_transition_on_match_time`
- `test_out_placement_advances_on_match_time_with_zero_rng_draws`
- `test_non_out_restarts_are_immediately_placed`
- `test_a_snapshot_during_the_fade_carries_the_placement_for_replay`
- `test_the_placement_oracle_faults_broken_restart_state`
- `test_seeded_placement_obeyed_the_stage_bands`
- `test_the_placement_plants_are_caught`
- `test_the_camera_stays_on_the_exit_then_glides_to_the_spot`
- `test_the_actor_layer_fades_and_clears_the_ball_trail`
- `test_ball_opacity_round_trips_and_old_frames_stay_visible`
- `test_replay_blend_never_streaks_from_a_hidden_frame`
- `test_the_replay_applies_opacity_and_holds_across_a_hidden_frame`

### Logs

```text
$ gd-tools test --coverage --parallel 4 --timeout 240 <20 impacted suites>
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│  1116 │   1116 │      0 │       0 │   92.70s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 1116 test(s) passed.

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (86% vs 80% required)

$ python3 tools/constraints/check.py --domain match_phase --check --print-summary
40 predicates, 40 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/constraints/check.py --domain match_phase --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 52 plants, 1 controls, 36 alloy maps

$ python3 tools/constraints/check.py --domain match_phase --oracle scripts/sim/match_engine/match_phase_constraints.gd
(exit 0)

$ python3 tools/constraints/check.py --all --check
38 registries, 425 facts, 0 pending

$ python3 tools/lint/lint_docs_words.py
(Docs word-limit: no failures)

$ python3 tools/lint/lint_no_comments.py
All 1374 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 21 files (max 64), 804 churn (max 2880), 20 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

### Wiki follow-ups

- [x] Design Record [DR-20261225-14](dr-20261225-14) created; Design Records index and Design Changelog updated.
- [x] [Open play](open-play) "Out of play" updated.
- [x] [Restarts](restarts) "The ball out of play" updated.
- [x] [Match phase constraints](match-phase-constraints) updated with `C-PHASE-40` row and explanation.

## Notes

- UX layouts: N/A (no screen, panel, chrome or control changes; only the ball on the existing match pitch canvas).
- Timing determinism: the transition runs inside the existing base waits and adds no match time and no random draws; same-seed engines produce identical snapshots after the transition ticks.
- Replay parity: the 0.50 s hidden gap exceeds the 0.45 s live highlight snapshot interval, and three-element frames from earlier clips still load at opacity 1.0.
- PR #2593 merged on 2026-12-25; all issue tasks and wiki follow-ups are done. Ready for verification.
