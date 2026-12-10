# Evidence — issue #1513

- Issue: https://github.com/waigore/footballsim/issues/1513 (covers #1514–#1518)
- PRs: https://github.com/waigore/footballsim/pull/1524 (merged as 2bff9e82; squash); https://github.com/waigore/footballsim/pull/1525 (merged as 3f2aab67; drops the leftover shadowed `entity_label.gd` rule)
- Platform(s) exercised: CI impact-map tooling only (desktop/mobile behaviour unaffected)

## Expected

Every `[domains.*]` lists at most 15 unique suites; `--check-complete` rejects oversize and duplicate-entry domains; the unused `pyramid` domain and the broad `league` catch-alls are deleted; `entity_doors` shrinks to a core set with cup/Europe/podium/market-chrome/picker paths peeled onto theme domains; docs name domain width, not file size, as the tier-1 lever.

## Proof

### Logs

```text
$ python tools/ci/select_impacted_tests.py --check-complete
impact map complete (899 paths)

$ python tools/ci/select_impacted_tests.py --self-test
self-test passed (max 15 unique suites/domain, duplicates rejected)

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 5 files (max 64), 525 churn (max 2880), 1 suites (max 38)
estimate: under cap — OK to open one PR for this diff

domains 191, max width 15, over-15 [], duplicate-entry domains []
All 955 .gd.uid companions resolve (0 unmapped in scope)
```

```text
$ gd-tools test tests/test_impact_map.gd
Total 32 | Passed 32 | Failed 0 | Skipped 0
[OK] All 32 test(s) passed.
```

### Before / after domain widths

| Domain | Before | After |
|--------|--------|-------|
| `pyramid` | 21 (unused) | deleted |
| `league` | 35 | deleted (12 residuals peeled) |
| `entity_doors` | 21 | 8 core |
| `cup_ui` / `europe` / `picker` | 6 / 4 / 9 | 7 / 5 / 10 (door suite added) |

## Notes

Sub-issues landed together so `main` stays green: #1515, #1516, and #1517 first, then #1514 and #1518 in the same squash. `lint_pr_size.py` keeps the 38-suite PR-union cap; `SOFT_MAX_LINES` is unchanged.

Follow-up PR #1525 removes the last dead `entity_doors` rule: `scripts/ui/entity_label.gd*` already first-matches the earlier `data_doors` rule, so the duplicate never ran. `scripts/ui/entity_label.gd` now resolves to the 10-suite `data_doors` set, and `[domains.entity_doors]` stays at its 8-suite core.
