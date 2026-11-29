# Evidence — issue #675

- Issue: https://github.com/waigore/footballsim/issues/675
- PR: https://github.com/waigore/footballsim/pull/696 (merged)
- Platform(s) exercised: sim-side only; checker + GDScript suite on macOS arm64, CI tier 1 (ubuntu), tier 2 Alloy (ubuntu).

## Expected

- Behavior playable on desktop and mobile (sim-side)
- Registry lint passes; prose mirror matches
- Planted schedule breaches trip named predicates
- Wiki updated (fixtures constraints + Season cross-links)
- Formal verification: registry lists the predicates; named checks exist; the resolver proves them

## Proof

```text
$ python tools/check_fixtures_constraints.py --self-test
self-test: the fixtures registry, plant, oracle and model shapes were caught

$ python tools/check_fixtures_constraints.py --check --print-summary
2 predicates, 2 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_fixtures_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 3 plants, 1 controls, 2 alloy maps

$ python tools/check_fixtures_constraints.py --alloy tools/formal/fixtures/model.als
(alloy drift: ok)

$ gd-tools test tests/test_fixtures_constraints.gd
Total 7, Passed 7, Failed 0
```

A real PL+cups+UEFA save is green; a duplicate key and a same-date second
fixture each trip their id; the control touches no checked column and never
reports.

## Notes

The oracle is record-only: a real save can carry a schedule defect, and the log
keeps it without aborting. `C-FIX-02` is save-wide.
