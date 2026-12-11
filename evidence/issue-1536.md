# Evidence — issue #1536

- Issue: https://github.com/waigore/footballsim/issues/1536 (children #1537, #1538, #1539)
- PRs: #1557 (merged as 7e4af080)
- Wiki record: [DR-20261211-01](dr-20261211-01)
- Platform(s) exercised: Linux, Python static linters; no game runtime needed (lint only).

## Expected

- `static-lints` fails when a registered domain fingerprint appears outside its canonical owner, when a UI door or press module is missing or drifts from the registry, when a press handler exceeds its branch budget, or when a function exceeds its soft body-line ceiling.
- The three allowlists are shrink-only: no new entries against the base ref, no raised numbers, and stale or slack rows fail.
- Hard ceilings hold even for allowlisted rows: 130 general / 80 orchestrator function lines and 8 pre-guards for delegated routers.
- No new CI job, and no player-visible change.

## Proof

### Logs

```text
$ python tools/lint/lint_arch.py --self-test
arch-lint self-test OK (UI SQLite door ban).
arch-lint self-test OK (layer graph bans).
arch-lint self-test OK (canonical-owner fingerprints).
arch-lint self-test OK (door branch budget).
arch-lint self-test OK (function-size ratchet).

$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python tools/lint/lint_dupes.py --base origin/main
no duplicate scripts among 4 changed file(s); 70% threshold, Rule B <= 2 definitions

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 8 files (max 64), 1517 churn (max 2880), 1 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python tools/lint/lint_docs_words.py
All 36 docs ≤ 500 words.
```

Negative check with the allowlists emptied: the gates report exactly the seeded offenders, and the owner scan reports no out-of-owner hits.

```text
door offenders without exceptions: 12
fn offenders without allowlist: 14
owner scan failures (should be 0): 0
```

### Seeds on current `main`

| Gate | Seed |
|------|------|
| Canonical owners | 9 strays: standings 2, knockout 1, constraint plumbing 6; cash, competition door, sqlite_master and continental have 0 |
| Door branch budget | 12 handlers: `wiki_doors` 18, four at 11, three at 9, `search_press` 8, two at 7, two at 6 |
| Function size | 14 rows: 5 general (86–122 lines) and 9 orchestrators (30–71 lines) |

`scripts/sim/shared/tactics.gd::apply` measures 59 non-blank body lines on current `main`, so the gate records 59; the container text's earlier 49 is stale.

## Notes

- The two old inline checks (cash writer and club-competition door) now live in the owner registry, so `RUB-P3-07` and `RUB-P3-01` messages are unchanged in intent.
- Wiki follow-up: [DR-20261211-01](dr-20261211-01) records the three gates and the strict policy.
- Status: merged (#1557); all four issues are marked resolved and await verification.
