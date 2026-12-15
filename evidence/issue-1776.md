# Evidence — issue #1776

- Issue: https://github.com/waigore/footballsim/issues/1776
- PRs: https://github.com/waigore/footballsim/pull/1779 (merged)
- Platform(s) exercised: Linux CI (tier-2 `tests-full` shard 1/4) + local `gd-tools`

## Expected

Scheduled tier-2 gate on `main` should pass. The sticky failure named run https://github.com/waigore/footballsim/actions/runs/49463195047; only `tests-full shard 1/4` was red.

## Proof

### Failure (before)

`test_conditions_constraints.test_every_family_shares_one_count` expected market predicates **71**, live registry had **76** after pass-volume predicates landed with #1777.

```text
✗ test_conditions_constraints.test_every_family_shares_one_count: market counted
  assert_eq actual=76 expected=71
1 failed, 875 passed
```

### Fix

One-line bump in `tests/test_conditions_constraints.gd`: `"market": 71` → `"market": 76`.

### Local

```text
gd-tools test tests/test_conditions_constraints.gd
[OK] All 20 test(s) passed.
```

## Notes

No wiki Design Record or formal-verification work on this sticky CI issue — predicate counts already live in the market / pass-volume registries from #1777; this only re-syncs the shared family-count assert.

### Merged

https://github.com/waigore/footballsim/pull/1779 landed on main.
