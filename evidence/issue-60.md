# Evidence — issue #60

- Issue: https://github.com/waigore/footballsim/issues/60
- PRs: https://github.com/waigore/footballsim/pull/65
- Platform(s) exercised: Linux desktop (headless suites)

## Expected

A new save gets a complete calendar in either mode: the real snapshot calendar,
or a PL-like generated season obeying the saved window, weekend bias, 38
gameweeks and home/away balance.

## Proof

```text
generated: 380 fixtures, 38 gameweeks × 10, every club 19 home / 19 away,
           190 pairings met twice, dates 2026-08-15 .. 2027-05-22,
           Saturdays with 5 midweek rounds, strictly increasing
real:      380 snapshot fixtures with their own dates; gameweeks rebuilt from
           the pairings, 38 × 10, every snapshot pairing present
```

`test_fixture_calendar` also proves determinism (same seed, same calendar;
different seed, different order) and the date helpers behind the day labels.

## Notes

Real mode clears the snapshot's results: the shipped seed is a finished season,
and the point of a real calendar is the pairings and dates. The gameweek number
is rebuilt because the snapshot stores no round number and real fixtures move
for cups and postponements.
