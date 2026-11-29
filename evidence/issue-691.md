# Evidence — issue #691

- Issue: https://github.com/waigore/footballsim/issues/691
- PR: https://github.com/waigore/footballsim/pull/701 (merged 2026-11-29)
- Platform(s) exercised: sim-side only (no new chrome); macOS arm64 and CI tier 1 (ubuntu).

## Expected

- A player is not given two different ways of leaving that contradict each other
- If the match produced both a red and an injury, both outcomes are applied
- No goal, assist or booking names that player after the minute they left
- Formal verification: registry lists the predicates; named checks exist for the
  agreed tiers; the resolver proves the invariants in CI or a documented harness

## Proof

`MatchEvents.collapse_exits` now keeps every exit row at the player's earliest
exit minute. Settlement receives both the red (ban) and the injury (absence).

```text
$ gd-tools test tests/test_match_report_constraints.gd tests/test_league_rules.gd
[OK] All 47 test(s) passed.
```

Named checks:

- `test_a_red_and_an_injury_keep_one_exit_minute` — a red at 24 and an injury at
  61 keep two rows, both at 24.
- `test_a_red_and_an_injury_on_one_player_both_survive` (Tier B) — the same
  collapse with both outcomes.
- `test_a_red_and_an_injury_both_settle` — one report with a red and an injury
  leaves a `suspension` row and an `injury` row for the player.
- `test_a_player_has_one_exit_minute_and_leaves_before_later_events` (Tier B) —
  60 seeds × 3 goal counts; one exit minute per player and no later event names
  them.

Registry and oracle:

```text
$ python tools/check_match_report_constraints.py --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
```

`C-MATCH-07` names the one-exit-minute and both-outcomes rule; `C-MATCH-08`
names the no-event-after-exit rule. The plant corpus trips each with
`two_exit_minutes` and `event_after_exit`.
