# Evidence — issue #1632

- Issue: https://github.com/waigore/footballsim/issues/1632
- PRs: https://github.com/waigore/footballsim/pull/1657 (merged)
- Platform(s) exercised: Linux desktop (local gd-tools), GitHub Actions (failing tier-2 run)

## Expected

The scheduled tier-2 gate is green on `main`, including full-suite shards 1–4.

## Failing run

[Run 49104604626](https://github.com/waigore/footballsim/actions/runs/49104604626)
failed only `tests-full shard 4/4`.

```text
✗ test_conditions_constraints.test_every_family_shares_one_count:
  interest counted 8 predicates, not 3; interest left a predicate unchecked
1 failed, 1016 passed, 0 skipped
```

Earlier run [49041419021](https://github.com/waigore/footballsim/actions/runs/49041419021)
had separate contract-table / skip-arming failures cleared in #1641; this sticky
issue stayed open for the later interest-count break.

## Cause and fix

`data/interest_constraints.json` grew to eight live predicates with Auto advance
(#1645). The shared family-count map in `tests/test_conditions_constraints.gd`
still expected three. #1657 bumps the expected interest count to 8.

## Proof

Local suite:

```text
gd-tools test tests/test_conditions_constraints.gd --timeout 240
[OK] All 20 test(s) passed.
```

## Notes

No wiki rules change. Formal verification for interest already lives under the
interest domain; this issue is CI gate repair only.

### Merged

https://github.com/waigore/footballsim/pull/1657 landed on main.
