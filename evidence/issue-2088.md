# Evidence — issue #2088

- Issue: https://github.com/waigore/footballsim/issues/2088
- Parent: https://github.com/waigore/footballsim/issues/2089 · [evidence/2089](issue-2089)
- PRs: https://github.com/waigore/footballsim/pull/2102 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS; engine tests and full-match woodwork probe.

## Expected
Shots aimed at the post or bar that reach the goal line hit the frame, are credited as woodwork with commentary, stats and involvement, and rebound into play. Genuine wide misses still go out for a goal kick, and the woodwork rate stays in a sensible range.

## Proof
### Logs
```text
tests/test_match_stats.gd::test_the_frame_branch_never_scores_and_misses_bypass_the_frame
tests/test_match_stats.gd::test_a_shot_off_the_post_stays_in_play_and_is_counted
tests/test_match_stats.gd::test_a_shot_off_the_bar_stays_in_play_and_is_counted
tests/test_match_stats.gd::test_a_bar_rebound_off_the_left_goal_still_travels_into_play
tests/test_match_engine_fuzz.gd::test_a_frame_aimed_shot_takes_the_frame_branch_and_aims_the_bar_just_over
tests/test_match_engine_fuzz.gd::test_an_open_play_penalty_off_the_frame_rebounds_live_and_keeps_the_double_touch
tests/test_match_phase_constraints.gd::test_a_frame_shot_rebounds_off_the_post_and_bar_in_both_halves
tests/test_match_phase_constraints.gd::test_a_frame_branch_never_scores_in_the_mouth_and_a_miss_band_leaves_out
tests/test_match_phase_constraints.gd::test_the_woodwork_oracle_faults_a_missing_credit_or_bad_rebound

All 25 match stats tests, 112 match engine fuzz tests and 154 match phase constraint tests passed.
```

## Notes
- Shots carry an explicit `frame` branch; the goal-line verdict lets a post or bar inside `0.17 m` resolve as woodwork for `frame`, `save` and loose crossings with an attacking last touch, credits the stat, clears the shot state and rebounds `0.55 m` into play; a defending last touch falls through to a corner or goal kick. `C-PHASE-39` proves it with Tier A/B/C checks (`frame_goal_mouth` and `frame_swallowed_out` broken variants).
- Woodwork rate: 0.33 per match before (1 in 3 matches) to 2.33 per match after (7 in 3 matches), 10 goals against 10.77 xG across the two probes; `WOODWORK_P` stays 0.18.
- Merged as PR #2102 on 2026-12-19.
- Full proof: [evidence/2089](issue-2089).
