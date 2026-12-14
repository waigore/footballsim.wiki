# Evidence — issue #1688

- Issue: https://github.com/waigore/footballsim/issues/1688
- PRs: [#1702](https://github.com/waigore/footballsim/pull/1702)
- Platform(s) exercised: macOS desktop 1600×900; headless suite

## Expected

From the moment a goal kick is awarded until the ball is kicked, every opponent
stands outside the kicking side's penalty area. The award walks anyone inside
straight out to the 18-yard line at his own width; the restart tick holds that
line, including clamping a target that aims inside; an opponent already outside
is never pulled in. Team-mates of the taker may stay inside, there is no
goal-line exception, and the hold ends at the kick.

## Proof

### Screenshot

![Goal-kick opponents on the 18-yard line](images/issue-1688-goal-kick-18-yard-line.png)

Staged Manchester United goal kick at Old Trafford. Ten Manchester City
outfield players were placed inside the box before the award; all ten are on
the 18-yard line at their own widths while the ball sits on the six-yard spot.
The red Manchester United players remain outside. The page also shows the
goal-kick commentary line.

### Logs

```text
GOALKICK inside_before=10 inside_after=0 front=16.5 nearest_gap=0.00
GOALKICK after=[103.6, 16.5, 16.5, 16.5, 16.5, 16.5, 16.5, 16.5, 16.5, 16.5, 16.5] inside=0
SHOT restart_1688_goal_kick 1600x900

gd-tools test tests/test_match_phase_constraints.gd --timeout 240
[OK] All 120 test(s) passed.

gd-tools test --coverage ... (14 impacted suites)
[OK] All 624 test(s) passed.
gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (100% vs 80% required)

python3 tools/constraints/check.py --domain match_phase --check --print-summary
34 predicates, 34 with tiers, 0 deferred
python3 tools/constraints/check.py --domain match_phase --plants --print-summary
42 plants, 1 controls, 31 alloy maps
python3 tools/constraints/check.py --domain match_phase --alloy tools/formal/match_phase/model.als
pass
python3 tools/formal/alloy_check.py --model tools/formal/match_phase/model.als \
  --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 31 broken variant(s) caught
```

## Notes

- The runtime oracle (`MatchRestartChecks.box_checks`) checks the box at the
  award and on every restart tick; the fuzz plant `goal_kick_box_crowd` drives a
  corrupt box fact; the Alloy model proves `C-PHASE-34` and its broken variant
  produces a counterexample.
- The live-tick suite walks 120 ticks of a goal kick and finds no opponent
  inside the area on any tick.
- Wiki follow-up done: [Restarts](https://github.com/waigore/footballsim/wiki/restarts)
  and [Match phase constraints](https://github.com/waigore/footballsim/wiki/match-phase-constraints);
  [DR-20261214-03](https://github.com/waigore/footballsim/wiki/dr-20261214-03).
