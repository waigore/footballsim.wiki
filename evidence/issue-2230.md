# Evidence — issue #2230

- Issue: https://github.com/waigore/footballsim/issues/2230
- PRs: https://github.com/waigore/footballsim/pull/2231 (merged)
- Design Record: [DR-20261209-03](dr-20261209-03)
- Platform(s) exercised: Linux headless lint and static PR checks only (tooling JSON store; no runtime code changed)

## Expected

From the issue: land the tier-2 query ceiling ratchet in a small PR by copying
the measured candidate over `tools/arch/query_ceilings.json`:

- `league:news`: 14 -> 10
- `league:transfers`: 23 -> 20
- `wiki:cup`: 534 -> 502
- `wiki:league`: 257 -> 225

Cite DR-20261209-03; do not raise a ceiling without a Design Record.

## Proof

### Logs

```text
$ git diff --stat
 tools/arch/query_ceilings.json | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python tools/lint/lint_query_ceilings.py --base-ref origin/main
Query ceiling guard OK.

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 1 files (max 64), 8 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

The store now matches the tier-2 candidate produced after the cold-open query
trims merged in #2229; the diff changes only the four listed ceilings.

## Notes

Only shrink-only ceiling reductions were applied; no Design Record is needed
for a reduction, and DR-20261209-03 is cited in the PR body as the issue asks.
All issue tasks are covered by PR #2231, which merged into main
(2026-12-21T22:53:07Z) with all required checks green; main now reads 10, 20,
502, and 225 for the four surfaces.
