# Evidence — issue #1451

- Issue: https://github.com/waigore/footballsim/issues/1451
- PR: https://github.com/waigore/footballsim/pull/1461 (merged)
- Platform(s) exercised: macOS (verification harness), Python 3 + Java 21 + Alloy 6.2.0

## Expected

Add the deferred Tier C (Alloy) proof for the `development` domain:

- `model.als` declares `C-DEV-01`, `02`, `04`, `05`, `06`, `07`; every assert names a registry ID; the model has no counterexample and is satisfiable.
- Each broken variant yields a counterexample; the must-miss control yields none.
- Registry JSON/Markdown and the plant corpus agree with the model.
- `constraints-lint` and `check.py --all --self-test` pass with no runtime change.
- Wiki and `docs/deferred.md` updated.

## Proof

### Logs

```text
$ python tools/constraints/check.py --domain development --check --alloy tools/formal/development/model.als --print-summary
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/constraints/check.py --domain development --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 11 plants, 1 controls, 6 alloy maps

$ python tools/formal/alloy_check.py --jar .gd-tools/alloy.jar \
    --model tools/formal/development/model.als \
    --broken-from data/development_plants.json
alloy: model.als clean and satisfiable; 6 broken variant(s) caught

$ python tools/constraints/run_constraints_lint.py
...
All 27 domains and the cross-domain pass passed.

$ python tools/constraints/check.py --all --self-test
self-test: the cross-domain failures were caught, an orphan registry is flagged, and pending citations pass unless --strict

$ gd-tools test --timeout 300 tests/test_development_constraints.gd
[OK] All 12 test(s) passed.
```

### Model

`tools/formal/development/model.als` models the tick graph, sub-stat bounds and
ceilings, peak/grade bands and the five-family partition, academy isolation,
promotion atomicity and intake provenance. `C-DEV-03` is deliberately absent:
it is a numeric identity over `FCRatings.card` and stays on Tiers A + B.

Broken variants: `non_idempotent_tick`, `sub_over_ceiling`, `two_families`,
`academy_in_xi`, `double_promotion`, `intake_wrong_home`. The plant corpus maps
each one to a defect plant, and `control_noop` keeps no `alloy` block.

## Notes

- Registry tiers: six IDs move to `A, B, C`; `C-DEV-03` stays `A, B`.
- Wiki `Development constraints` now lists the six modelled IDs as `A, B, C`,
  states `C-DEV-03` stays `A, B`, and carries a Tier C dispatch section
  pointing at `tools/formal/development/model.als` and its broken variants;
  it no longer calls Tier C an unfiled gap. `docs/deferred.md` no longer lists
  the gap.
- No runtime behaviour change; the change surface is the formal harness and docs.
