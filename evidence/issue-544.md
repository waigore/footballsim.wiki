# Evidence — issue #544

- Issue: https://github.com/waigore/footballsim/issues/544
- PRs: https://github.com/waigore/footballsim/pull/572
- Platform(s) exercised: macOS arm64 local census (Godot 4.7.2 headless)

## Expected

Tier-2 census on `main` passes: pooled n=32 MCI v IPS and MCI v MCI sit inside the Poisson variance band and the goals↔xG band.

## Proof

### Logs

Failed run (before): https://github.com/waigore/footballsim/actions/runs/46166129175

```text
mci_ips away goal variance 1.16 is 81% off λ 0.64 (band 76% at n=32)
```

Local census after the finishing refit (`CENSUS_N=32`, both anchors + aggregate):

```text
CENSUS mci_ips n=32  goals 3.84-0.78 (λ 3.68-0.64)  var 4.20-0.76 (band 63%/76%, gap 14%/18%)  xG 4.47-0.52 (gap 14%/50%, band 25%/65%)  slowest 91623 ms
CENSUS mci_mci n=32  goals 2.06-1.41 (λ 1.63-1.40)  var 2.38-0.89 (band 67%/68%, gap 46%/36%)  xG 1.67-1.51 (gap 23%/7%, band 34%/32%)  slowest 37566 ms
CENSUS-POOLED n=128  goals 2.02  xG 2.04  gap 0.9% (band 21.2%)  high-xG blanks 2% of 47
```

Aggregate assert: pass.

### Change

Dominated sides no longer take the shared open-fixture chance lift; contest elasticity 0.13 → 0.35 and `XG_SCALE` 0.50 → 0.47 so favourites still sit on λ.

## Notes

Sticky `ci-tier2` failure was the census assert job only (`tests-full` and UX catalogue were green). Ready for review once #572 merges.
