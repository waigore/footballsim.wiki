# Evidence — issue #2087

- Issue: https://github.com/waigore/footballsim/issues/2087
- Parent: https://github.com/waigore/footballsim/issues/2089 · [evidence/2089](issue-2089)
- PRs: https://github.com/waigore/footballsim/pull/2102 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS; engine tests and two-half seeded exits fuzz.

## Expected
After half time, a shot over the bar or past the post runs out behind the line it actually crossed, with the resulting corner or goal kick at that same end, instead of snapping to the opposite end's goal line.

## Proof
### Logs
```text
tests/test_match_laws.gd::test_a_second_half_goal_line_exit_coasts_behind_the_crossed_line
tests/test_match_phase_constraints.gd::test_a_second_half_goal_line_exit_locks_to_the_crossed_end
tests/test_match_phase_constraints.gd::test_seeded_over_the_bar_exits_lock_the_crossed_end_in_both_halves
tests/test_match_phase_constraints.gd::test_the_out_oracle_faults_a_goal_line_exit_at_the_wrong_end
tests/test_match_phase_constraints.gd::test_the_out_oracle_faults_a_goal_line_restart_at_the_wrong_end
tests/test_match_phase_constraints.gd::test_the_goal_line_plants_are_caught (out_goal_line_end_swapped)

All 154 match phase constraint tests and 84 match law tests passed.
```

## Notes
- `C-PHASE-38` locks a goal-line exit to the crossed line, which is the defending side's own goal line in every half and extra-time period; Tier A checks the lock in `MatchPhaseOutConstraints.live` and the restart in `restart_checks`, Tier B seeds both halves, Tier C proves it in Alloy (`out_end_swap`).
- Merged as PR #2102 on 2026-12-19.
- Full proof and before/after measurements: [evidence/2089](issue-2089).
