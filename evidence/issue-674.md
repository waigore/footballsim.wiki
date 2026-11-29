# Evidence — issue #674

- Issue: https://github.com/waigore/footballsim/issues/674
- PR: https://github.com/waigore/footballsim/pull/696 (merged)
- Platform(s) exercised: sim-side only; checker + GDScript suite on macOS arm64, CI tier 1 (ubuntu), tier 2 Alloy (ubuntu).

## Expected

- Behavior playable on desktop and mobile (sim-side)
- Registry lint passes; prose mirror matches
- Planted counter breaches trip named predicates
- Wiki updated (substitutions constraints + Substitutions cross-links)
- Formal verification: registry lists the predicates; named checks exist; the resolver proves them

## Proof

```text
$ python tools/check_substitutions_constraints.py --self-test
self-test: the substitutions registry, plant, oracle and model shapes were caught

$ python tools/check_substitutions_constraints.py --check --print-summary
5 predicates, 5 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_substitutions_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 8 plants, 1 controls, 4 alloy maps

$ python tools/check_substitutions_constraints.py --alloy tools/formal/substitutions/model.als
(alloy drift: ok)

$ gd-tools test tests/test_substitutions_constraints.gd
Total 8, Passed 8, Failed 0
```

Every scope (kickoff, full time, extra-time start) is green on a clean state and
on a real team's `MatchBenchRules`; each of the seven plants trips C-SUB-01…05,
including the injury substitution and emergency keeper; the control never
reports.

## Notes

The Tier A audit runs from the engine at kickoff, full time and
`_grant_extra_time_bench`; it records a breach and never aborts a release match.
