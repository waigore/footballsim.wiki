# Evidence — issue #673

- Issue: https://github.com/waigore/footballsim/issues/673
- PR: https://github.com/waigore/footballsim/pull/696 (merged)
- Platform(s) exercised: sim-side only (no new chrome); checker + GDScript suite on macOS arm64, CI tier 1 (ubuntu), tier 2 Alloy (ubuntu).

## Expected

- Behavior playable on desktop and mobile (sim-side)
- Registry lint passes; prose mirror matches
- Planted order / boundary breaches trip named predicates
- Wiki updated (rollover constraints + Multi-season cross-links)
- Formal verification: registry lists the predicates; named checks exist for the agreed tiers; the resolver proves them

## Proof

```text
$ python tools/check_rollover_constraints.py --self-test
self-test: the rollover registry, plant, oracle and model shapes were caught

$ python tools/check_rollover_constraints.py --check --print-summary
PENDING C-AVAIL-05: the owner registry has not landed
2 predicates, 2 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_rollover_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 6 plants, 1 controls, 4 alloy maps

$ python tools/check_rollover_constraints.py --alloy tools/formal/rollover/model.als
(alloy drift: ok)

$ gd-tools test tests/test_rollover_constraints.gd
Total 9, Passed 9, Failed 0
```

The suite proves a real rollover writes one row per declared step, the trace
equals the registry order, a wrong bump and a missing step are reported, each of
the six plants trips its named predicate, the control is never mistaken for a
catch, and the namespaced breach log dedupes and caps per domain.

## Notes

The boundary outcome is cited (`C-AVAIL-05`), not restated; it stays pending
until #670 lands. Tier C runs on CI tier 2 with `data/rollover_plants.json`.
