# Evidence — issue #2638

- Issue: https://github.com/waigore/footballsim/issues/2638
- PRs: https://github.com/waigore/footballsim/pull/2639 (merged 2026-12-25)
- Platform(s) exercised: Linux local lint verification + GitHub Actions tier-2 `query-ceilings` artifact

## Expected
Ratchet cold-open SQLite query ceilings in `tools/arch/query_ceilings.json`: `league:bracket` 471 -> 230, `league:cup` 471 -> 230, `league:cup_draw` 345 -> 104, `wiki:cup` 422 -> 182, citing DR-20261209-03 and raising no ceiling.

## Proof
### Logs
```text
Source: CI tier-2 run https://github.com/waigore/footballsim/actions/runs/51847888010
artifact `query-ceilings` -> `.gd-tools/query_ceilings_candidate.json` (measured + 2 headroom)

Measured cold-open counts:
- league:bracket = 228 -> ceiling 230
- league:cup = 228 -> ceiling 230
- league:cup_draw = 102 -> ceiling 104
- wiki:cup = 180 -> ceiling 182

Candidate matches tools/arch/query_ceilings.json exactly after the ratchet (no other diffs).

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python tools/lint/lint_query_ceilings.py --base origin/main --body "DR-20261209-03"
Query ceiling guard OK.

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 1 files (max 64), 8 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes
The tier-2 candidate is copied over `tools/arch/query_ceilings.json` unchanged. Only the four surfaces named on the issue change; every other ceiling is untouched and no ceiling is raised.

PR #2639 merged into `main` on 2026-12-25 (`a06ff457`); all required checks passed (static-lints, constraints-lint, tests, build, e2e-smoke, ai-bench-report, ux-vlm, automerge). All issue tasks are complete and ready for verification.
