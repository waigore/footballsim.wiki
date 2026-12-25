# Evidence — issue #2629

- Issue: https://github.com/waigore/footballsim/issues/2629
- PRs: https://github.com/waigore/footballsim/pull/2630 (merged 2026-12-25)
- Platform(s) exercised: Linux local lint verification + GitHub Actions tier-2 `query-ceilings` artifact

## Expected
Ratchet cold-open SQLite query ceilings in `tools/arch/query_ceilings.json` to match the Tier 2 sweep: `league:europe_stage` 2779 -> 1367, new `league:friendly` -> 4, `league:job` 16 -> 15, `league:job_pick` 31 -> 30, citing DR-20261209-03 and raising no ceiling.

## Proof
### Logs
```text
Source: tier-2 run https://github.com/waigore/footballsim/actions/runs/51814780337
artifact `query-ceilings` -> `.gd-tools/query_ceilings_candidate.json` (measured + 2 headroom)

Measured cold-open counts:
- league:europe_stage = 1365 -> ceiling 1367
- league:friendly = 2 -> ceiling 4 (new surface)
- league:job = 13 -> ceiling 15
- league:job_pick = 28 -> ceiling 30

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python tools/lint/lint_query_ceilings.py --base origin/main --body "DR-20261209-03"
Query ceiling guard OK.

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 1 files (max 64), 7 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes
The candidate file from the tier-2 artifact is copied over `tools/arch/query_ceilings.json` unchanged. Only the four surfaces named on the issue change; every other ceiling is untouched and no ceiling is raised.

PR #2630 merged into `main` on 2026-12-25 after the branch was refreshed against `main`; all required checks (static-lints, constraints-lint, tests, e2e-smoke, ux-vlm, build, automerge) passed. All issue tasks are complete and ready for verification.
