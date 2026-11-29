# Evidence — issue #586

- Issue: https://github.com/waigore/footballsim/issues/586
- Platform(s) exercised: macOS arm64 host checks; Linux CI (tier 1 registry lint, tier 2 fuzz + Alloy)

## Expected

A declared, checkable constraint set for the transfer, market and finance ledger:
one machine-readable registry, Tier A runtime oracle, Tier B seeded fuzz, Tier C
Alloy model; multi-season amortisation with disposal; `signed` inside the commit
transaction; wage-budget hard gate with durable force override; prize and arrears
proofs. Theme success includes plants that catch the known defects.

## Proof

### Every level is merged

| Level | Sub-issue | Fix PR(s) |
|-------|-----------|-----------|
| L0 registry + DR + wiki | #587 | #621 |
| L1 multi-season amort | #588 | #621, #623, #624 |
| L3 commit atomicity | #589 | #627 |
| L2 Tier A oracle | #590 | #641, #644 |
| L4 Tier B fuzz | #591 | #647 |
| L5 Tier C Alloy | #592 | #647 |
| L6 C-WAGE proof | #593 | #651, #657 |
| L7 C-PRIZE proof | #595 | #661, #662 |
| L8 C-ARREARS proof | #596 | #651, #657 |

Rule siblings that L6–L8 prove against: #598 (wage), #597 (prize), #599 (arrears).

### Theme acceptance on `main` (2026-11-29)

```text
$ python3 tools/check_market_constraints.py --check --print-summary
39 predicates, 39 with tiers, 0 deferred, 31 plants, 1 controls, 6 alloy maps

$ python3 tools/check_market_constraints.py --self-test
self-test: the bad registry, plant, oracle and consumer shapes were caught

$ python3 tools/check_market_constraints.py --plants --print-summary
31 plants, 1 controls, 6 alloy maps

$ python3 tools/check_market_constraints.py --oracle scripts/sim/market/market_constraints.gd
(exit 0)

$ python3 tools/check_market_constraints.py --alloy tools/formal/market/model.als
(exit 0)

$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (509 paths)
```

Predicate set v2 IDs from the issue table are all present (plus later C-ELIG-02…09).
No deferred entries remain. Known-defect plants map as required:

| Plant | Predicate |
|-------|-----------|
| `signed_after_commit` | C-MONEY-02 |
| `one_shot_amort` | C-AMORT-01 |
| `tv_twin` | C-PRIZE-02 |
| `silent_red_cash` | C-ARREARS-01 |

### CI

- Tier 1: `market-constraints-lint` in `.github/workflows/ci.yml`
- Tier 2: `fuzz` (Tier B) and `alloy` (Tier C) in `.github/workflows/tier2.yml`; sticky `ci-tier2` issue names the failing tier

### Wiki

- [Market constraints](../Market-constraints) — predicate table + tier ownership
- [Finances](../Finances) — amort per season, disposal, conservation
- [Transfers](../Transfers) — commit atomicity, force matrix, wage_budget in validator order
- Design Record [DR-20261129-02](../dr-20261129-02) and related money DRs

Child evidence: [587](issue-587), [588](issue-588), [589](issue-589), [590](issue-590), [591](issue-591), [592](issue-592), [593](issue-593), [595](issue-595), [596](issue-596).

## Notes

- No open sub-issue remains; every fix PR listed above is merged on `main`.
- Container work is verification only — no further code change in this run.
