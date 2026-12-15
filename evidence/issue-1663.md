# Evidence — issue #1663

- Issue: https://github.com/waigore/footballsim/issues/1663
- PRs: https://github.com/waigore/footballsim/pull/1784 (merged)
- Platform(s) exercised: GitHub Actions Tier 2 query-ceilings (candidate from run 49463195047)

## Expected

Land the Tier 2 cold-open query ceiling ratchet for the two new surfaces: copy
`.gd-tools/query_ceilings_candidate.json` over `tools/arch/query_ceilings.json`
and cite DR-20261209-03. No ceiling may be raised without a Design Record.

## Proof

### Diff (2 new surfaces)

| Surface | Old | New |
|---------|-----|-----|
| league:interest_news | — | 38 |
| league:setup | — | 151 |

### Logs

```text
lint_query_ceilings self-test OK.
Query ceiling guard OK.
PR size: 1 files (max 64), 2 churn (max 2880), 0 suites (max 38)
estimate: under cap — OK to open one PR for this diff
```

Candidate source: Tier 2 artifact `query-ceilings` from run 49463195047
(`query_ceilings_candidate.json`, measured 36 -> 38 and 149 -> 151 with +2 headroom).

## Notes

Chore-only JSON ratchet; no product UI change. Cite DR-20261209-03.
