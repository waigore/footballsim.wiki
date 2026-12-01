# Evidence — issue #812

- Issue: https://github.com/waigore/footballsim/issues/812
- PRs: https://github.com/waigore/footballsim/pull/883 (merged)
- Platform(s) exercised: headless (tier A/B/C), desktop and mobile playable via
  the shared engine

## Expected

A penalty awarded in the last seconds of a half (or an extra-time period) is
taken before the whistle. The period is extended until the kick is completed
under the end-of-period rule (no rebound follow-up), and the half-time /
extra-time-break / full-time card follows the completed kick. At the end of the
second extra period the kick is taken before kicks from the mark. A taker may
not play the ball twice, and the extension never changes the added-time board.

## Proof

### Automated

```text
python tools/check_match_clock_constraints.py --check --print-summary
4 predicates, 4 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python tools/check_match_clock_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 9 plants, 1 controls, 6 alloy maps

python tools/check_match_clock_constraints.py --alloy tools/formal/match_clock/model.als
# (exit 0: every tier-C id declared)

python tools/check_alloy.py --jar alloy.jar \
  --model tools/formal/match_clock/model.als \
  --broken-from data/match_clock_plants.json
alloy: model.als clean and satisfiable; 6 broken variant(s) caught

python tools/check_constraints_all.py --check
12 registries, 149 facts, 0 pending
```

Tier A/B suites:

```text
gd-tools test \
  tests/test_match_clock_constraints.gd \
  tests/test_match_clock_fuzz.gd \
  tests/test_match_phase_constraints.gd \
  tests/test_match_phase_fuzz.gd \
  tests/test_extra_time.gd \
  tests/test_engine_rules.gd
[OK] All tests passed.
```

The suites prove, on the live engine: a penalty forced on each period limit is
taken (both sides, both halves, both extra-time periods); the extension keeps
the added-time board; a saved end-of-period kick ends the period with a lawful
completion and no follow-up; a goal from the end-of-period kick ends the period
with no kick-off; and the taker's own second touch is a free kick, never a goal.

### Player-visible check

A watched match with a penalty in the last seconds of a half shows the spot kick
taken, then the half-time card — the whistle no longer beats the kick.

## Notes

- Wiki: Match, Restarts, Added time, Open play, Constraint registry,
  Match clock constraints (new), DR-20261201-08, Design Changelog.
- Registry: `C-CLOCK-01..04`, tiers A/B/C, with 9 plants (1 must-miss control)
  and 6 Alloy broken variants.
