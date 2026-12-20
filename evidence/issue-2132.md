# Evidence — issue #2132

- Issue: https://github.com/waigore/footballsim/issues/2132
- PRs: https://github.com/waigore/footballsim/pull/2135 (merged)
- Platform(s) exercised: GitHub Actions CI (static-lints, constraints-lint, tests, build, ux-vlm, e2e-smoke); local Python lints

## Expected

Copy `.gd-tools/query_ceilings_candidate.json` over `tools/arch/query_ceilings.json` for the 28 surfaces measured cheaper by Tier 2, and cite DR-20261209-03. No ceiling may be raised without a Design Record.

## Proof

### Diff (28 surfaces lowered)

| Surface | Old | New |
|---------|-----|-----|
| league:bracket | 550 | 549 |
| league:calendar | 36 | 35 |
| league:cup | 550 | 549 |
| league:cup_draw | 426 | 425 |
| league:cups | 96 | 94 |
| league:europe_stage | 3249 | 3248 |
| league:hub | 45 | 44 |
| league:interest | 43 | 41 |
| league:interest_news | 38 | 35 |
| league:job_pick | 32 | 31 |
| league:jobs | 57 | 50 |
| league:player_brief | 37 | 35 |
| league:player_interest | 43 | 40 |
| league:podium | 36 | 34 |
| league:pulse | 69 | 52 |
| league:report | 38 | 36 |
| league:rules | 182 | 181 |
| league:setup | 151 | 147 |
| league:stats | 132 | 130 |
| league:system | 36 | 34 |
| league:table | 56 | 54 |
| league:transfers | 27 | 23 |
| overlay:interest | 12 | 11 |
| wiki:cup | 535 | 534 |
| wiki:league | 259 | 257 |
| wiki:manager | 75 | 71 |
| wiki:player | 122 | 113 |
| wiki:team | 172 | 168 |

### Logs

```text
lint_query_ceilings self-test OK.
Query ceiling guard OK.
PR size: 1 files (max 64), 56 churn (max 2880), 0 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

CI on PR #2135 passed all checks (static-lints, constraints-lint, tests, build, ai-bench-report, ux-vlm, e2e-smoke) and squash auto-merge landed it.

## Notes

Chore-only JSON ratchet; no product UI change. Cites DR-20261209-03 and keeps every ceiling shrink-only.
