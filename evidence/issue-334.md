# Evidence — issue #334

- Issue: https://github.com/waigore/footballsim/issues/334
- PRs: none required (coverage already ≥90% on trunk after #335)
- Companion gate: https://github.com/waigore/footballsim/pull/335 (merged)
- Platform(s) exercised: local full suite + CI tier-2 dispatch

## Expected

- Overall coverage on the tier-2 scope is at least 90%
- Existing coverage excludes unchanged
- Suite stays within documented tier budgets

## Proof

### Local full suite (main @ 54ee57b, after #335)



Excludes unchanged (, ,  still skipped;  still out of scope).

### Prior CI trunk

Run 45873192705 reported 90.3% under the old  gate.

### Notes

No new padding tests — measured coverage already clears 90% with meaningful existing cases. A fresh tier-2 run was dispatched to confirm the live  gate on main.
