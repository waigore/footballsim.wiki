# Evidence — issue #14

- Issue: https://github.com/waigore/footballsim/issues/14
- Parent: [#11](https://github.com/waigore/footballsim/issues/11) · full proof: [evidence/issue-11](issue-11)
- PRs: https://github.com/waigore/footballsim/pull/18 (merged)
- Platform(s): desktop + compact landscape (sim)

## Expected

Managers change tactics in response to major events, not every tick; typical seeded matches show about 2–3 changes per side; deterministic given seed + tick sequence; playable; wiki updated.

## Proof

`MatchManager` sits beside `MatchAI` and is owned by the engine. Triggers: goal for/against, red card, opponent tactics change, injury, half-time, plus a 120 s poll for fatigue (after 55') and a chase (after 70'). Cap 3 per side, ≥420 s apart, nothing before 15'. All rolls use the match RNG.

- `test_typical_match_changes_tactics_two_to_three_times` — 60 seeded simulated matches: mean per side inside 1.4–3.0, never above the cap.
- `test_tactics_are_event_driven_not_per_tick` — 900 ticks with nothing happening produce zero changes.
- `test_a_red_card_draws_a_reaction_across_seeds`, `test_same_seed_same_managerial_decisions` — event response + determinism.
- Whole-match probe: tactics per side 1–3, mean 2.17 (seeds 1001–1003), with full decision logs — [`logs/issue-11-probe-managers.log`](logs/issue-11-probe-managers.log). Snapshot round-trip true in every match.

## Notes

Calibration constants and the trigger table are in [DR-20261122-05](../dr-20261122-05) and [Match AI](../match-ai) §Manager agency.
