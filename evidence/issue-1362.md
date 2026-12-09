# Evidence — issue #1362 (formal verification domain and predicates)

- Issue: https://github.com/waigore/footballsim/issues/1362
- PRs: https://github.com/waigore/footballsim/pull/1418, https://github.com/waigore/footballsim/pull/1449
- Platform(s) exercised: Linux (CI constraints-lint + Godot oracle/fuzz)

## Expected

A `development` domain owning `C-DEV-01..07` with registry, prose mirror,
ownership facts, defect plants (including a must-miss control), a runtime oracle
across `tick` / `promote` / `world`, dispatch on the month tick and the rollover
commit, and a Tier B seeded fuzz. Tier C (Alloy) is deferred.

## Proof

### Logs

```text
python3 tools/constraints/run_constraints_lint.py
All 27 domains and the cross-domain pass passed.
constraints-lint finished in 8.05s

python3 tools/constraints/check.py --domain development --check --plants
7 predicates, 7 with tiers, 0 deferred, 10 plants, 1 controls, 0 alloy maps

python3 tools/constraints/check.py --all --check
27 registries, 287 facts, 0 pending
```

### Regression and fix

PR #1446 (player-interest) dropped the `development` domain from
`constraints_registry.DOMAINS`, from `constraint_ownership.json`, and from the
rollover oracle dispatch, leaving the registry orphaned while `constraints-lint`
stayed green. PR #1449 restores all three and adds an `orphan_registries` guard
so a landed `data/<slug>_constraints.json` with no domain fails CI, plus a
self-test case and a rollover-dispatch test.

## Notes

Pages: [Development constraints](development-constraints). Tier C remains a
follow-up.
