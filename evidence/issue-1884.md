# Evidence — issue #1884

- Issue: https://github.com/waigore/footballsim/issues/1884
- PRs: https://github.com/waigore/footballsim/pull/1922 (merged)
- Platform(s) exercised: GitHub Actions Linux (tier-2 / census / movement eval); Linux desktop headless `gd-tools`

## Expected

The scheduled tier-2 gate on `main` passes again, with the census assertion
`test_pooled_census_agrees_with_poisson` (dispersion, goals vs displayed xG and
pooled census) green.

Before the fix the run failed with pooled goals `0.98` vs displayed xG `0.62`
(gap 58%, band 35.4%) and `mci_ips` home variance 73% off λ `3.49` (band 63%).

## Proof

### Logs

Merged `main` census run: https://github.com/waigore/footballsim/actions/runs/49997017074

```text
CENSUS mci_ips n=32  goals 1.84-0.38 (λ 3.49-0.60)  var 1.49-0.56 (band 63%/77%, gap 57%/6%)  xG 1.66-0.42 (gap 11%/11%, band 32%/67%)
CENSUS mci_mci n=32  goals 1.06-0.69 (λ 1.54-1.32)  var 1.09-1.06 (band 67%/68%, gap 29%/20%)  xG 1.08-0.98 (gap 2%/30%, band 43%/42%)
CENSUS-POOLED n=128  goals 0.99  xG 1.03  gap 4.1% (band 25.7%)  high-xG blanks 0% of 12
```

PR #1922 required checks all passed on the merged tree: `tests` (675/675),
`static-lints`, `constraints-lint`, `e2e-smoke`, `build`, `ux-vlm` and
`ai-bench-report` (movement bands plus the Poisson scoring smoke). Local
movement windows: coupling `0.854`, runs/10min `23.4`, run-to-pass `0.150`,
width `39.0 m`, block length `32.9 m`, offsides `0.63` — all in band.
Pass-volume projection over the fixture rotation: median `865`, range
`779–940`, inside the envelope.

The failing run before the fix: https://github.com/waigore/footballsim/actions/runs/49874210654

## Notes

The fix restores the deep-attack decision and reception cadence, keeps a
keeper's carried ball inside the pitch, and rebalances the open cadence,
midfield pass bar, run gap and block coupling so scoring, movement and pass
volume all agree. Wiki mirrors for Match AI, Open play, Pass volume constraints,
DR-20261215-02 and the Design Changelog were updated in the same retune.
