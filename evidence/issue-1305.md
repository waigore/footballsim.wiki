# Evidence — issue #1305

- Issue: https://github.com/waigore/footballsim/issues/1305
- PRs: https://github.com/waigore/footballsim/pull/1324 (reorg, e1b618bb), #1329 (skill paths), #1350 (stale doc paths)
- Platform(s) exercised: ubuntu CI and a Linux dev shell.

## Expected

`tools/` is navigable by concern, CI scratch output leaves the source tree, and
every referenced path keeps working with `.gd.uid` files moved alongside their
scripts.

## Proof

### Concern folders

```
tools/arch  tools/constraints  tools/e2e   tools/formal  tools/lint
tools/market_sim  tools/profile  tools/seed  tools/shots  tools/sim
tools/smoke  tools/ui  tools/ux_vlm
```

17 intentional top-level files remain (entrypoints such as
`market_sim.gd`, `merge_coverage_shards.py`, `select_impacted_tests.py`).

### Scratch out of the tree

```
$ ls -d tools/coverage tools/census* tools/shard-* tools/results* \
         tools/latest tools/bin tools/fuzz.log 2>/dev/null | wc -l
0
```

Workflows now write `.gd-tools/coverage`, `.gd-tools/census-results`,
`.gd-tools/shard-*`, `.gd-tools/fuzz-ci.json`, `.gd-tools/alloy-ci.json` and
`.gd-tools/ux_vlm_failures.json`.

### UID files moved with scripts

```
gd without uid: 0
orphan uid: 0
```

### Lints and paths

```
$ python3 tools/lint/lint_tools_hygiene.py   -> All 123 tools/**/*.gd filenames are clean
$ python3 tools/lint/lint_arch.py            -> arch-lint OK
$ python3 tools/lint/lint_pr_check_budget.py -> 8 job(s) (max 15)
```

A path-existence sweep over docs, workflows, data and tools found two remaining
stale references (`tools/check_<domain>_constraints.py` and
`tools/android_playtest.sh`), fixed in #1350. `tools/profile_android.sh` stays a
documented future tier-1 script.

## Notes

Docs updated: `AGENTS.md` layout table, `docs/README.md`, `docs/testing.md`,
`docs/*-constraints.md` command lines. Wiki untouched.
