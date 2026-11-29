# Evidence — issue #690

- Issue: https://github.com/waigore/footballsim/issues/690
- PR: https://github.com/waigore/footballsim/pull/701 (merged 2026-11-29)
- Platform(s) exercised: sim-side only (no new chrome); macOS arm64 and CI tier 1 (ubuntu).

## Expected

- Goals from extra time use extra-time minutes
- Regulation goals stay within 90
- The goal count still matches the leg score including extra time
- Formal verification: registry lists the predicates; named checks exist for the
  agreed tiers; the resolver proves the invariants in CI or a documented harness

## Proof

`LeagueCupTie.simulate` returns the extra-time goals per side. `LeagueSeasonSim`
routes them into `MatchEvents.side`, which draws the extra-time goals on 91–120
and the regulation goals on 1–90.

```text
$ gd-tools test tests/test_league_rules.gd tests/test_match_report_constraints.gd tests/test_match_report_fuzz.gd
[OK] All 47 test(s) passed.
```

Named checks:

- `test_extra_time_goals_are_stamped_after_90` — for 30 seeds, 2 regulation and
  2 extra-time goals: exactly two goals land after 90, no card or exit does, and
  the goal count is four.
- `test_extra_time_goals_never_exceed_the_score` — an extra-time count above the
  score is clamped.
- `test_extra_time_goals_are_split_and_stamped_after_90` (Tier B) — 60 seeds × 1–3
  extra-time goals.
- `test_the_season_events_route_extra_time_to_the_right_side` — home 3 (2 after
  90), away 1 (none after 90).

Registry and oracle:

```text
$ python tools/check_match_report_constraints.py --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_match_report_constraints.py --oracle scripts/sim/league/match_report_constraints.gd
(exit 0)
```

`C-MATCH-04` and `C-MATCH-05` name the extra-time window and split. The runtime
oracle also checks that a minute after 90 appears only when the tie's
`cup_tie.extra_time` is set, and only on a goal or its assist.

## Notes

The cup and continental knockout legs share `LeagueCupTie.simulate`, so both get
the fix. Domestic league fixtures remain 90 minutes.
