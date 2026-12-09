# Evidence — issue #1357 (development sim curve, monthly tick, schema)

- Issue: https://github.com/waigore/footballsim/issues/1357
- PRs: https://github.com/waigore/footballsim/pull/1395, https://github.com/waigore/footballsim/pull/1388
- Platform(s) exercised: Linux desktop (headless suite)

## Expected

A deterministic, seeded monthly curve: byte-identical month-to-month sub-stats,
face bars and OVR for a fixed seed; a repeat month key is a no-op; all 34
sub-stats partition across five families with outfield gloves frozen; bounds and
`sub_ceiling` hold; the derived card equals `FCRatings.card`; peaks stay in band;
free agents stagnate before peak and decline after; `project()` is pure.

## Proof

### Logs

```text
gd-tools test tests/test_development_tick.gd
All 19 test(s) passed.

gd-tools test tests/test_development_constraints.gd
All 12 test(s) passed.
```

`DevelopmentTick.month` runs on the `-01` month key after
`MarketConstraints.after_month()`. The `SCHEMA_VERSION` bump (24 → 25) and the
float `sub_exact` persistence land with the schema change.

## Notes

The engine shipped in #1395 (dormant) and the tick in #1388. Curve, family
partition and projection are pure `RefCounted` code under
`scripts/sim/development/`; the wiki rule is [Player development](player-development).
