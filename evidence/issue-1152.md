# Evidence — issue #1152

- Issue: https://github.com/waigore/footballsim/issues/1152
- PRs: https://github.com/waigore/footballsim/pull/1172 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, shared by desktop and mobile.

## Expected

In possession, holders and backs keep a rest-defence shelf, eligible attackers
commit typed proactive runs (`behind`, `check`, `overlap`, `box_crash`) under the
three-runner budget and onside at commit, a carrier's pass selection recognizes
and feeds those runs, and pass reception stays a distinct `receive` run.

## Actual (pre-fix)

`MatchAIAttack._support` was a 50 cm lerp, `_runner` only fired past halfway with
no committed duration, and `_best_pass` ignored overlapping/surging runners.

## Proof

Measured across five formations and many carrier states:
- Proactive runner-ticks fired in every probed formation; concurrent runners
  never exceeded **3** (`C-MOVE-02`).
- Rest-defence held in **0/480** attacking-third states breached (floor ≥2).
- All four run kinds are reachable by game state: `behind` when forwards are
  advanced, `check` in central build, `overlap`/`box_crash` with a wide
  final-third ball.
- Run-to-pass: a run receives a pass within 3 s in a usable share of commits
  (the hills run read ~0.40 for the probe window).

### Tests
`tests/test_match_ai_runs.gd` (8 tests): commit + budget, onside commit, turnover
cancel, expiry, cooldown, rest-defence shelf, lead-pass to a runner, and the
`receive` distinction. `C-MOVE-01..04` and `C-SHAPE-01..05` stay green.

## Notes

`MatchAIRuns` owns the lifecycle; `MatchAIPlanning._run_lead` feeds an active
runner onside; `match_engine_kicks.pass_ball` marks reception `receive`.
