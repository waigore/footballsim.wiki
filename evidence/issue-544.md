# Evidence — issue #544

- Issue: https://github.com/waigore/footballsim/issues/544
- PRs: https://github.com/waigore/footballsim/pull/554 (merged)
- Platform(s) exercised: GitHub Actions tier-2 census; local prove on the fix PR

## Expected

Tier-2 census on  passes: MCI v IPS and MCI v MCI goal variance sits inside the Poisson band.

## Proof

### Logs

Failed run: https://github.com/waigore/footballsim/actions/runs/46166129175



Fix PR #554 capped underdog chance openness so thin away chances are not priced off the fixture total. Sticky closed after squash-merge.

## Notes

 and UX catalogue were already green; only the census assert job failed. Duplicate follow-up PR #572 was closed without merge.
