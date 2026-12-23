# Evidence — issue #2406

- Issue: https://github.com/waigore/footballsim/issues/2406
- PRs: https://github.com/waigore/footballsim/pull/2409 (merged `225aee6a`), https://github.com/waigore/footballsim/pull/2408 (merged `b6193d21`)
- Platform(s) exercised: Linux CI (GitHub Actions tier 2, Godot 4.7.2)

## Expected

Scheduled tier-2 gate green on `main`: full suite shards, merged 90% coverage,
census, movement-final, UX VLM catalogue, fuzz, SQL loops, query ceilings /
ratchet, tier-2 e2e and Alloy checks all pass.

## Failure and cause

Failed run: https://github.com/waigore/footballsim/actions/runs/51369166735 on `main` (`d5d0207b`).
Three jobs failed:

| Job | Failure |
|-----|---------|
| `tests-full shard 1/6` | `test_ui_league_drawer.test_narrow_chip_labels_stay_distinct_across_every_competition` expected 99 competitions; the Swedish seed (#2383) shipped 102 |
| `query-ceilings` | `league:transfers` measured 21 cold-open queries (ceiling 20) and `wiki:team` measured 169 (ceiling 168) |
| `movement-final` | `poisson_goals_ok` and `goals_xg_ok` hard gates failed: goals 0.5–0.33 per side against λ 3.07–0.66 |

```text
Query ceiling sweep failures:
  league:transfers: measured 21 cold-open queries > ceiling 20
  wiki:team: measured 169 cold-open queries > ceiling 168
```

```text
test_ui_league_drawer.test_narrow_chip_labels_stay_distinct_across_every_competition:
actual 102, expected 99 (the shipped seed carries every competition)
```

```text
"poisson_goals_ok": false, "poisson_goals_side": 0.5, "poisson_lambda_side": 1.654
"goals_xg_ok": false
"failures": ["hard poisson_goals_ok: False != True", "hard goals_xg_ok: False != True"]
```

## Fix and proof

- #2409 updates the drawer competition count for the seeded pair and Svenska Cupen (99 → 102), reuses the starred set and loaded club links to bring `league:transfers` under its ceiling and ratchet it 20 → 17, and restores movement after the seed rebuild.
- #2408 restores finishing calibration (`MatchPricingSheet.XG_SCALE` 0.36 → 0.50, documented DR-20261126-08 level), which the #2409 branch keeps.
- Green tier-2 run: https://github.com/waigore/footballsim/actions/runs/51405116655 dispatched on `fix/ci-tier2-suite-cost-20261223` (`ef83b49a`); its tree (`4b9982fc…`) is identical to merged `main` `225aee6a`. Every job succeeded: tests-full shards 1-6, coverage-gate, census, movement-final, ux-vlm-catalogue, fuzz, shape-fuzz, match-clock-fuzz, added-time-fuzz, alloy (all domains), sql-loops, query-ceilings, query-ratchet, toi-august-e2e, custom-clubs-e2e and ui-playtest-e2e.
- Green tier-2 run on `main` itself: https://github.com/waigore/footballsim/actions/runs/51427249442 (workflow_dispatch at `225aee6a`): all jobs succeeded, and `coverage-gate` merged 963 files by path with `│ Lines 92046 │ 83798 │ 91.0% │`, `│ Branches 35281 │ 31800 │ 90.1% │` (threshold 90%).

Key logs from the green run:

```text
tests-full shard 1/6: 760 passed, 0 failed, 0 skipped (1193.36s)

merged 963 files by path into .gd-tools/coverage
│ Lines    │ 92046 │ 83799 │ 91.0% │
│ Branches │ 35281 │ 31801 │ 90.1% │
91.0% line coverage (threshold: 90%)

SWEEP OK surfaces=47 wall=16.0s out=.gd-tools/query_ceilings_measured.json
Query ceiling sweep OK (47 surfaces).
RATCHET OK within the stored density ceilings

"passed": true, "in_band": 7, "banded": 7
"poisson_goals_ok": true, "poisson_goals_side": 2.167, "poisson_lambda_side": 1.654
"goals_xg_ok": true, "goals_xg_gap": 0.218, "goals_xg_tol": 0.383
mci_ips goals 3.33-1.00 vs lambda 3.07-0.66
mci_mci goals 1.67-2.67 vs lambda 1.55-1.33

CENSUS-POOLED n=128  goals 1.49  xG 1.70  gap 12.4% (band 20.1%)  high-xG blanks 10% of 50
[OK] All 1 test(s) passed.
```

### Screenshots

UX VLM catalogue captures attached to PR #2409:

![Encyclopedia screen](images/ux-pr2409-encyclopedia.png)
![League transfers drawer](images/ux-pr2409-league-transfers.png)

## Notes

All three tier-2 failures from run 51369166735 are cleared, and the full tier-2
gate ran green on the tree merged to `main` as `225aee6a`. The wiki evidence page
was added after the review pass found it missing; no issue tasks remain.
