# Evidence — issue #1302

- Issue: https://github.com/waigore/footballsim/issues/1302
- PRs: https://github.com/waigore/footballsim/pull/1318 (shims), #1320 (harness), #1321 (dup gate), #1324 (reorg), #1329 (skill paths), #1350 (last stale doc paths)
- Platform(s) exercised: ubuntu CI (Python 3.11) and a Linux dev shell.

## Expected

Deduplicate `tools/` without changing any working command, and add a
deterministic CI gate that stops new copy-paste scripts. The four sub-issues
cover the work: a shared shots harness (#1303), generated constraint shims
(#1304), a concern-folder reorg with CI scratch redirected (#1305), and the
similarity/structure gate (#1306).

## Proof

### Workstreams merged

| Sub-issue | PR | What it delivered |
|-----------|----|-------------------|
| #1303 | #1320 | one `tools/shots/harness.gd`; drivers keep only poses |
| #1304 | #1318 | 21 shims generated from the registry; 4 custom CLIs kept |
| #1305 | #1324, #1329, #1350 | 15 concern folders, scratch under `.gd-tools/`, docs paths updated |
| #1306 | #1321 | `tools/lint/lint_dupes.py` as a step in the existing `static-lints` job |

### Gates green

```
$ python3 tools/lint/lint_dupes.py --self-test
self-test: Rule A catches clones, Rule B catches triples, allowlists pass, growth fails

$ python3 tools/constraints/make_shims.py --check
21 generated shims are current

$ python3 tools/constraints/run_constraints_lint.py
constraints-lint finished in 15.03s
All 25 domains and the cross-domain pass passed.

$ python3 tools/lint/lint_pr_check_budget.py
PR check budget: 8 job(s) (max 15)
```

### No capture names lost

Comparing every `_shots.gd` / `_sweep.gd` driver before the harness commit
(`878296e2^`) with `HEAD`: **0 lost PNG names**. Later feature PRs added names;
none were removed.

### CI timing for the tree rule

The `--all` step on main run 47905462767 ran 19:56:33 → 19:58:30 (**1m57s**),
inside the 2-minute budget and the job's 5-minute timeout.

## Notes

Per-issue proof is on the child pages: [evidence/issue-1303](evidence/issue-1303),
[evidence/issue-1304](evidence/issue-1304),
[evidence/issue-1305](evidence/issue-1305),
[evidence/issue-1306](evidence/issue-1306). Wiki rules untouched: dev tooling is
not covered by the simulation rules.
