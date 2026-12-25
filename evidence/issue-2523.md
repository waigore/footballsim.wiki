# Evidence — issue #2523

- Issue: https://github.com/waigore/footballsim/issues/2523
- PRs: https://github.com/waigore/footballsim/pull/2549 (merged as `6db23145`)
- Platform(s) exercised: macOS (local lint verification) + GitHub Actions CI

## Expected
Ratchet cold-open SQLite query ceilings in `tools/arch/query_ceilings.json` to match the Tier 2 sweep (2 new surfaces, 23 lowered ceilings) and cite DR-20261209-03.

## Proof
### Logs
```text
$ python3 tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python3 tools/lint/lint_query_ceilings.py --base-ref origin/main
Query ceiling guard OK.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 1 files (max 64), 48 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes
All 25 surface updates from issue #2523 are applied in PR #2549 with no ceiling raises or removals.
