# Evidence — issue #1390 (constraints family: one CLI, drop shims, CI)

- Issue: https://github.com/waigore/footballsim/issues/1390
- PR: https://github.com/waigore/footballsim/pull/1399 (commit `d1a9f9c2`)
- Platform(s) exercised: macOS desktop + Linux CI

## Expected

One constraints CLI, `python tools/constraints/check.py`, with `--domain <slug>`
covering every landed domain; `--all` for the cross-domain pass, `--fuzz` for the
Tier B gate, `--self-test` for dispatch. `run_constraints_lint.py` stays the PR
orchestrator and discovers domains from `constraints_registry.py` alone. No
`check_<domain>_constraints.py` shims, no `make_shims.py`.

## Proof

### Logs

```text
$ python3 tools/constraints/check.py --self-test
self-test: the cross-domain failures were caught, an orphan registry is flagged, and pending citations pass unless --strict
self-test: every one of 27 domains dispatches to a checker and the cross-domain failures are caught

$ python3 tools/constraints/run_constraints_lint.py --self-test
self-test: domain discovery and command selection OK

$ python3 tools/constraints/run_constraints_lint.py
All 27 domains and the cross-domain pass passed.
constraints-lint finished in 1.04s

$ python3 tools/constraints/check.py --domain lineup --check
11 predicates, 11 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ find tools -name 'check_*_constraints.py' | wc -l
0

$ python3 -c "import sys;sys.path.insert(0,'tools/constraints');import constraints_registry as r;print(len(r.DOMAINS))"
27
```

CI runs the orchestrator only:

```text
ci.yml:168  run: python tools/constraints/run_constraints_lint.py --self-test
ci.yml:171  run: python tools/constraints/run_constraints_lint.py
```

The four bespoke domains (`market`, `availability`, `season-geometry`,
`league-setup`) dispatch from the registry; `check.py` carries `--all` and
`--fuzz`, absorbing `check_constraints_all.py` and `check_market_fuzz.py`.

## Notes

A domain is now a registry row plus its data file, not a file under `tools/`.
Tier 2's Alloy matrix calls the same `check.py` with `--alloy`.
