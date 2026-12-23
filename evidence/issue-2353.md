# Evidence — issue #2353

- Issue: https://github.com/waigore/footballsim/issues/2353
- PR: https://github.com/waigore/footballsim/pull/2354 (merged)
- Platform(s) exercised: CI Linux

## Expected

Tier-2 full suite green on `main`.

## Failure and cause

- Failed run: https://github.com/waigore/footballsim/actions/runs/51192413562
- Failing job: `tests-full` shard 3/6
- Failing assertion: `test_conditions_constraints.gd` `test_every_family_shares_one_count` — market family expected `80`, got `81`.
- Cause: `C-ELIG-20` was added by #2314 without updating the shared market family predicate count.

## Fix and proof

- Fix: https://github.com/waigore/footballsim/pull/2354 (merged to `main`) updated the shared market family count from 80 to 81.
- Green tier-2 run on `main`: https://github.com/waigore/footballsim/actions/runs/51198701014 — passed every job in full.
