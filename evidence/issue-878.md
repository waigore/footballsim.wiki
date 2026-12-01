# Evidence — issue #878

- Issue: https://github.com/waigore/footballsim/issues/878
- PRs: merged https://github.com/waigore/footballsim/pull/886
- Platform(s) exercised: headless Linux test runtime (desktop/mobile share the same sim path)

## Expected

- Every calendar advance heals each open injury by elapsed days × its recovery
  rate.
- `due_on` and `BACK <day>` always match the live days left; a row is deleted on
  the tick that reaches zero, and the player is eligible again.
- Season rollover keeps open injuries and the same tick keeps running across
  the boundary.
- Coarse labels still read from the live days left; no new god verb.

## Proof

### Tests

```text
$ gd-tools test tests/test_season_availability.gd \
    tests/test_availability_constraints.gd tests/test_availability_fuzz.gd
[OK] All 68 test(s) passed.
```

Covered cases:

- `test_every_calendar_step_heals_by_the_elapsed_days` — mid-month moves take
  the elapsed days and keep `due_on` on the same return day.
- `test_a_short_knock_is_gone_on_its_return_day` — `OUT` clears and the XI
  fields the player on the `BACK` day.
- `test_the_recovery_rate_bends_every_step` — fast (1.2) and slow (0.8) healers
  differ inside the same month.
- `test_a_leftover_injury_finishes_recovery_inside_the_next_month`.
- `test_the_boundary_keeps_bans_and_injuries_and_clears_discipline`.
- `test_a_heal_tick_refreshes_the_return_date_and_clears_the_row`.
- `test_a_seeded_short_knock_heals_over_moves_that_cross_a_month`.
- `test_an_unserved_ban_carries_into_the_next_season` — the crossing tick takes
  the elapsed days and the injury carries with a matching return date.

### Constraint model

```text
$ python3 tools/check_availability_constraints.py --check --print-summary
13 predicates, 13 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_availability_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 13 plants, 1 controls, 10 alloy maps
```

The registry now carries `C-AVAIL-12` (day heal and delete at zero) and
`C-AVAIL-13` (return date follows days left); `C-AVAIL-05` keeps open injuries at
the boundary. The Alloy model adds `C_AVAIL_12`/`C_AVAIL_13` with broken
variants `heal_skips_same_month` and `due_date_skewed`.

## Notes

The player-visible flow uses the same `SeasonAvailability.day_tick` path on
desktop and mobile; no UI-only branch was added. Full gameplay screenshots are
not part of this headless run, so the proof above is the sim/oracle suite that
drives both platforms.
