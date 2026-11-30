# Evidence — issue #702

- Issue: https://github.com/waigore/footballsim/issues/702
- PRs: https://github.com/waigore/footballsim/pull/762 (merged), https://github.com/waigore/footballsim/pull/765 (merged; Alloy scopes), https://github.com/waigore/footballsim/pull/766 (merged; deferred doc), https://github.com/waigore/footballsim/pull/767 (merged; impact-map pin)
- Platform(s) exercised: desktop (Godot 4.7.2, xvfb, 1600×900 window)

## Expected

A watched cup or UEFA deciding leg is the game the player watched: the round's
own rule decides whether it plays extra time or takes kicks at ninety, the
engine owns the score, extra-time goals, shootout and winner, the season draws
no decider again, and the fixture row, match report, bracket, Europe reading and
podium print the same 120-minute score, `PENS a–b` and winner.

## Proof

### Screenshots

![the match report prints the watched shootout](images/issue702-report-pens.png)

Desktop match report after a watched pens-only Community Shield final: the
score line reads `Manchester City 1–1 (5–4 PENS) Arsenal`, the engine's own
kicks, and the cup tie holds the same 5–4 and winner.

### Logs

The seeded fuzz and the oracle corpus:

```text
tests/test_knockout_constraints.gd   passed
tests/test_knockout_fuzz.gd          passed
tests/test_knockout_decider.gd       passed
tests/test_extra_time.gd             passed
tests/test_league_cups.gd            passed
61 tests, 0 failed
```

Constraint registry checks:

```text
python tools/check_knockout_constraints.py --self-test
  self-test: the knockout registry, plant, oracle and model shapes were caught
python tools/check_knockout_constraints.py --check --print-summary
  4 predicates, 4 with tiers, 0 deferred
python tools/check_knockout_constraints.py --plants --print-summary
  0 predicates, 0 with tiers, 0 deferred, 4 plants, 1 controls, 2 alloy maps
python tools/check_constraints_all.py --check
  10 registries, 87 facts, 0 pending
python tools/check_alloy.py --jar alloy.jar --model tools/formal/knockout/model.als \
    --broken-from data/knockout_plants.json
  alloy: model.als clean and satisfiable; 2 broken variant(s) caught
```

Tier 2 on `main` after the merges (run 46394720672): `knockout-fuzz` and
`alloy (knockout)` both green.

## Notes

- DR-20261130-02 and the cup, UEFA, Match and Season rules pages, the Cups and
  Europe readings and the Knockout constraints page were updated with the
  design; the predicate table on that page now mirrors
  `data/knockout_constraints.json` exactly.
- Formal verification: `C-KO-01` to `C-KO-04` in `data/knockout_constraints.json`,
  prose mirror `data/knockout_constraints.md`, Tier A
  `KnockoutConstraints.scan("knockout")` (also on the rollover commit), Tier B
  `tests/test_knockout_fuzz.gd`, Tier C `tools/formal/knockout/` (model plus two
  broken variants), and the plants in `data/knockout_plants.json`.
- Desktop and mobile share the Control tree and theme; no fixed pixel layout was
  added. Only desktop was captured for this page.