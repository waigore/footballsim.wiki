# Evidence — issue #15

- Issue: https://github.com/waigore/footballsim/issues/15
- Parent: [#11](https://github.com/waigore/footballsim/issues/11) · full proof: [evidence/issue-11](issue-11)
- PRs: https://github.com/waigore/footballsim/pull/18 (merged)
- Platform(s): desktop + compact landscape (sim + existing match events)

## Expected

Substitutions respect IFAB counts and windows in seeded tests; managers drive who/when (not a minute schedule); injury replacements still work within the laws; playable; wiki updated.

## Proof

- Five changes, three windows; two changes at one stoppage share a window; half-time is free; emergency keeper change exempt from the window count (still one of the five).
- `test_five_changes_share_one_window`, `test_three_windows_then_no_more`, `test_half_time_is_a_free_window`, `test_injury_change_uses_a_change_and_a_window`, `test_injury_without_a_window_plays_on_short`, `test_manager_picks_the_change_not_the_clock`, `test_no_scheduled_substitutions_remain`, `test_substituting_the_ball_carrier_keeps_possession`, `test_windows_survive_a_snapshot`.
- Probe: 1–4 changes per side, windows 3/3, change events name the manager — [`logs/issue-11-probe-managers.log`](logs/issue-11-probe-managers.log).

## Notes

Concussion substitutions are explicitly deferred on [Substitutions](../substitutions). The old home 62/71/80 and away 58/68/78 schedule is removed.
