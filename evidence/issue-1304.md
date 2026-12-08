# Evidence — issue #1304

- Issue: https://github.com/waigore/footballsim/issues/1304
- PRs: https://github.com/waigore/footballsim/pull/1318 (merged as e6984f14)
- Platform(s) exercised: ubuntu CI (Python 3.11) and a Linux dev shell.

## Expected

The identical `check_<domain>_constraints.py` stubs are generated from the
constraint registry, keeping every filename and CLI flag. Regenerating is
byte-identical, and a new registry domain needs no hand-written stub.

## Proof

```
$ python3 tools/constraints/make_shims.py --check
21 generated shims are current

$ python3 tools/constraints/make_shims.py --self-test
self-test: shims regenerate cleanly and drift is caught

$ python3 tools/constraints/run_constraints_lint.py
constraints-lint finished in 15.03s
All 25 domains and the cross-domain pass passed.
```

21 of the 25 registry domains are plain shims; the 4 with real logic
(`market`, `availability`, `season-geometry`, `league-setup`) stay hand-written
and are listed in `KEEP_CUSTOM`. Shims live under `tools/constraints/` and keep
their existing filenames, so CI, docs and the runner invoke them by the same
names as before.

## Notes

The registries and their `--self-test` / `--check` / `--plants` / `--oracle` /
`--alloy` flags are unchanged.
