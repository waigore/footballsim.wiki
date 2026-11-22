# Evidence — issue #13

- Issue: https://github.com/waigore/footballsim/issues/13
- Parent: [#11](https://github.com/waigore/footballsim/issues/11) · full proof: [evidence/issue-11](issue-11)
- PRs: https://github.com/waigore/footballsim/pull/18 (merged)
- Platform(s): desktop + compact landscape (sim)

## Expected

Live per-side FM tactics state round-trips in snapshots; pitch AI behaviour changes when tactics change (seeded); formations beyond one baked shape are supported; playable on both platforms; wiki updated.

## Proof

Board: mentality; formation (`4-2-3-1`, `4-4-2`, `4-3-3`, `3-5-2`, `5-3-2`, `4-1-4-1`); width, line, press; tempo, directness, crossing; time-wasting; role duties; opposition press/marking; corner and free-kick routines. Defaults equal club style exactly.

- `test_defaults_match_club_style` — every club: balanced default matches the documented style on all seven legacy keys.
- `test_every_formation_slots_the_whole_xi` — six shapes, eleven canonical slots each.
- `test_formation_change_reslots_the_engine`, `test_tactics_snapshot_round_trip` — live state and snapshots.
- `test_width_change_stretches_the_attacking_shape`, `test_formation_change_moves_targets`, `test_role_duty_moves_the_push`, `test_press_change_reaches_the_live_style`, `test_tempo_changes_pass_speed` — MatchAI/passing consume the live board.
- `test_corner_and_free_kick_routines_execute` — set-piece routines reach the restart path.
- Tactics card screenshot: [issue-11](issue-11#screenshots).

## Notes

Consumption map is documented on [Live tactics](../tactics). Static club `style` is only the kickoff default.
