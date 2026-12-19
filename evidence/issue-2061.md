# Evidence — issue #2061

- Issue: https://github.com/waigore/footballsim/issues/2061
- PRs: https://github.com/waigore/footballsim/pull/2062 (merged `f7ba1bd`)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2

## Expected

- Tier-2 full suite green on main; the only failing shard-4 test is cleared.

## Proof

### Logs

Failure on main (tests-full shard 4/4, run 50439615052):

```text
✗ test_market_sandbox.test_the_windows_verb_is_deterministic_and_isolated:
August does not open every association
Diagnostics: {"failures": [{"actual": "12", "assertion": "assert_eq",
"expected": "11", ... "source": "res://tests/test_market_sandbox.gd"}]}
1 failed, 935 passed, 0 skipped
```

The sandbox test still expected 11 associations from before Turkey joined the
market table as the twelfth association (#1941). `tests/test_market_windows.gd`
already expects 12.

After updating the expected count to 12:

```text
gd-tools test tests/test_market_sandbox.gd --test test_the_windows_verb_is_deterministic_and_isolated
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
│     1 │      1 │      0 │       0 │    0.03s │
[OK] All 1 test(s) passed.
```

## Notes

One-line test expectation update. CI checks on PR #2062 cover the full suite.
