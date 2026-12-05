# Evidence — issue #1154

- Issue: https://github.com/waigore/footballsim/issues/1154
- PRs: merged https://github.com/waigore/footballsim/pull/1164
- Platform(s) exercised: headless sim (desktop and mobile share this core); registry, runtime oracle, seeded fuzz and Alloy harness.

## Expected

Opponents stand at least about 2 m from the throw-in spot, so the taker has clear
space to throw, and the stand-off never drags a defender who is already further
out back toward the taker.

## Proof

### Headless sim probe

Two defenders placed on the touchline: one inside the ring (0.4 m from the spot),
one outside it (6.0 m) but with its pressing target on the spot. The award and six
restart ticks (0.1 s each) read:

```text
award: near=2.35 far=6.00
tick 0: near=2.35 far=6.03 far_target=60.40
tick 1: near=2.35 far=6.10 far_target=60.40
tick 2: near=2.35 far=6.20 far_target=60.40
tick 3: near=2.35 far=6.34 far_target=60.40
tick 4: near=2.35 far=6.52 far_target=60.40
tick 5: near=2.35 far=6.74 far_target=60.40
```

The crowded opponent is pushed to 2.35 m and stays there while the restart is
pending; the outside opponent is never pulled in.

### Constraint harness

```text
python tools/check_match_phase_constraints.py --check --print-summary
16 predicates, 16 with tiers, 0 deferred

python tools/check_match_phase_constraints.py --plants
23 plants, 1 control, 19 alloy maps

python tools/check_match_phase_constraints.py --oracle scripts/sim/match_engine/match_phase_constraints.gd
ok

python tools/run_constraints_lint.py
All 22 domains and the cross-domain pass passed.
```

### Suites

```text
gd-tools test --coverage --parallel 4 tests/test_engine_rules.gd \
  tests/test_extra_time.gd tests/test_match_floor.gd tests/test_match_laws.gd \
  tests/test_match_phase_constraints.gd tests/test_match_phase_fuzz.gd
```

PASSED (see the PR checks for the live run).

### Alloy (tier C)

`python tools/check_alloy.py --model tools/formal/match_phase/model.als
--broken-from data/match_phase_plants.json` proves `C_PHASE_16` over the model
and catches the planted `throw_in_crowd` variant.

## Notes

- Registry row `C-PHASE-16`: every opponent at least 2 m from the throw-in spot;
  the stand-off only moves opponents out, never in.
- Runtime oracle checks the ring at every restart commit; the seeded fuzz drives
  the clean and crowded sequences; the Alloy model carries the stand-off row.
- Wiki follow-ups done: [Restarts](restarts) names the 2 m stand-off and
  [Match phase constraints](match-phase-constraints) lists `C-PHASE-16` and
  explains the ring.
