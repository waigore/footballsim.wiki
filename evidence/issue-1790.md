# Evidence — issue #1790

- Issue: https://github.com/waigore/footballsim/issues/1790
- PRs: [#1794](https://github.com/waigore/footballsim/pull/1794)
- Platform(s) exercised: macOS desktop 1600x900; headless suite

## Expected

Opponents stay outside the goal-kick penalty area and outside the throw-in,
corner and free-kick rings on the state after movement on every restart tick,
even when they start inside or on the edge with inward speed. Non-taker
teammates of the restart side stay at least 3.0 m from the restart spot on those
restarts (award push-out to 3.35 m, per-tick hold pre- and post-move, target
clamp, never pulled in; taker and corner runners exempt). The restart audit
reads the post-move state.

## Proof

### Screenshot

![Goal-kick mid-hold frame under chase conditions](images/issue-1790-goal-kick-chase-mid-hold.png)

Mid-hold frame from the staged Manchester United goal kick at Old Trafford.
Ten Manchester City outfield players started inside the penalty area moving
inward at 8 m/s; after 24 live ticks (0.4 s into the hold) none are inside the
area, the nearest opponent is on the 18-yard line, and the nearest non-taker
United teammate is 3.40 m from the six-yard restart spot.

### Logs

```text
CHASE phase=restart inside=0 nearest_opp_gap=0.00 nearest_mate_gap=3.40
SHOT restart_1790_goal_kick_chase 1600x900

gd-tools test tests/test_match_phase_constraints.gd
[OK] All 132 test(s) passed.

gd-tools test tests/test_match_laws.gd tests/test_match_restart_kicks.gd tests/test_match_engine_fuzz.gd
[OK] All 191 test(s) passed.

python3 tools/constraints/check.py --domain match_phase --check --plants \
  --oracle scripts/sim/match_engine/match_phase_constraints.gd --print-summary
35 predicates, 35 with tiers, 0 deferred, 43 plants, 1 controls, 32 alloy maps

python3 tools/formal/alloy_check.py --model tools/formal/match_phase/model.als \
  --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 32 broken variant(s) caught
```

## Notes

- Live-tick chase tests cover goal kick, throw-in, corner and free kick with
  inward velocity, plus the teammate standoff and post-move audit.
- Wiki follow-up done: [Restarts](https://github.com/waigore/footballsim/wiki/restarts)
  and [Match phase constraints](https://github.com/waigore/footballsim/wiki/match-phase-constraints).
