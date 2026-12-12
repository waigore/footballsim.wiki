# Evidence — issue #1540

- Issue: https://github.com/waigore/footballsim/issues/1540
- PRs: https://github.com/waigore/footballsim/pull/1620 (merged)
- Platform(s) exercised: GitHub Actions Tier 2 query-ceilings (candidate from run 48820334854)

## Expected

Land the Tier 2 cold-open query ceiling ratchet: copy the candidate store over `tools/arch/query_ceilings.json`, cite DR-20261209-03, shrink-only (no raises without a Design Record).

## Proof

### Diff (17 surfaces, shrink-only)

| Surface | Old | New |
|---------|-----|-----|
| league:bracket | 581 | 550 |
| league:conmebol | 68 | 36 |
| league:conmebol_stage | 44 | 12 |
| league:cup | 581 | 550 |
| league:cup_draw | 457 | 426 |
| league:deal | 36 | 4 |
| league:europe | 127 | 95 |
| league:europe_draw | 38 | 6 |
| league:europe_stage | 3280 | 3249 |
| league:job | 48 | 16 |
| league:job_pick | 64 | 32 |
| league:jobs | 76 | 44 |
| league:news | 100 | 65 |
| league:rules | 213 | 182 |
| league:system | 66 | 36 |
| league:transfers | 112 | 77 |
| league:war | 46 | 14 |

### Logs

```text
lint_query_ceilings self-test OK.
PR size: 1 files (max 64), 34 churn (max 2880), 0 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Candidate source: Tier 2 artifact query-ceilings from successful run on 2026-12-11 (`query_ceilings_candidate.json`, measured + 2 headroom).

## Notes

Chore-only JSON ratchet. Cite DR-20261209-03. No product UI change. PR #1620 merged. Ceiling store ratcheted; cite DR-20261209-03.
