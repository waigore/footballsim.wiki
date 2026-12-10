# Evidence — issue #1532

- Issue: https://github.com/waigore/footballsim/issues/1532
- PR: [#1547](https://github.com/waigore/footballsim/pull/1547).
- Platform(s) exercised: macOS desktop, Python 3.11 and headless Godot 4.7.2.

## Expected

- Non-hub files use hub-stopped nearest-non-empty BFS within 15 suites.
- Hub internals inherit the hub pin; 0 suites without a hub or more than 15 fails closed.
- `--check-complete` checks every non-hub file.
- Hub pins are shrink-only and guarded against god-class growth.
- Dead peels are retired; `test_impact_map.gd` pins graph invariants.

## Proof

```text
$ python tools/ci/select_impacted_tests.py --self-test
impact selector self-test OK (BFS, hub inheritance, fail closed, static).

$ python tools/ci/select_impacted_tests.py --check-complete
graph impact complete (727 .gd files, 21 hubs)

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 9 files (max 64), 1317 churn (max 2880), 2 suites (max 38)

$ python tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

tests/test_impact_map.gd + tests/test_hud_chrome.gd: 91 passed
```

The retired map is no longer read. Its 8.6k lines exceed the 2880-line churn
cap, so deletion follows in small removal PRs.

## Notes

Hub table starts at the measured 21; #1533 shrinks it toward fewer than five
foundation hubs.
