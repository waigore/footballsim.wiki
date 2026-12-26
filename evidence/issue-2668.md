# Evidence — issue #2668

- Issue: https://github.com/waigore/footballsim/issues/2668
- PRs: https://github.com/waigore/footballsim/pull/2669 (merged 2026-12-26)
- Platform(s) exercised: Linux local lint verification

## Expected
Ratchet cold-open SQLite query ceilings in `tools/arch/query_ceilings.json`: `league:news` 10 -> 8, `league:transfers` 17 -> 15, `league:war` 14 -> 4, citing DR-20261209-03 and raising no ceiling.

## Proof
### Logs
```text
$ git diff tools/arch/query_ceilings.json
-    "league:news": 10,
+    "league:news": 8,
-    "league:transfers": 17,
-    "league:war": 14,
+    "league:transfers": 15,
+    "league:war": 4,

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.

$ python tools/lint/lint_query_ceilings.py --base origin/main --body "DR-20261209-03"
Query ceiling guard OK.

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 1 files (max 64), 6 churn (max 2880), 0 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

## Notes
The three ceilings named on the issue are lowered to the tier-2 measured + 2 values. No ceiling is raised and no other surface changes. Shrink-only per DR-20261209-03. Merged in https://github.com/waigore/footballsim/pull/2669 (commit 548a4d07) on 2026-12-26. Every ceiling named on the issue is now at the target value on `main`, no ceiling was raised, and the PR cites DR-20261209-03. Ready for verification.
