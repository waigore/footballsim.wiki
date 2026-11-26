# Evidence — issue #206

- Issue: https://github.com/waigore/footballsim/issues/206
- PR: [#215](https://github.com/waigore/footballsim/pull/215) (squash merged)
- Design record: [DR-20261126-03](dr-20261126-03) — a real-fixture gameweek is
  the weekend it was played on
- Rules: [season](season) — Fixtures / Real row
- Platform(s) exercised: Linux desktop host, Godot 4.7.2 headless, against the
  shipped 2026-27 snapshot (`data/pl_seed.sqlite`). The report came from a
  macOS run; the fix is in the calendar data (`FixtureCalendar.real_rows`), not
  in any screen, so no presentation code is platform-dependent.

## Expected

A `REAL FIXTURES` season labels each date group of the snapshot with one
gameweek: a whole date joins one round, each round holds the league's ten
games, and the round only moves forward with the calendar. The hub's `GW n` and
`STATS`' `MATCHDAY n` therefore name the round the current date plays.

## Proof

### The calendar the save receives

`FixtureCalendar.real_rows()` on the shipped snapshot:

```text
fixtures=380
--- opening week ---
2026-08-21  fixtures=1  gameweeks=[1]
2026-08-22  fixtures=5  gameweeks=[1]
2026-08-23  fixtures=3  gameweeks=[1]
2026-08-24  fixtures=1  gameweeks=[1]
2026-08-28  fixtures=1  gameweeks=[2]
2026-08-29  fixtures=4  gameweeks=[2]
2026-08-30  fixtures=4  gameweeks=[2]
--- every gameweek ---
GW 01  games=10  dates=2026-08-21..2026-08-24  calendar_days=4
GW 02  games=10  dates=2026-08-28..2026-08-31  calendar_days=4
GW 03  games=10  dates=2026-09-04..2026-09-06  calendar_days=3
GW 04  games=10  dates=2026-09-12..2026-09-14  calendar_days=3
GW 05  games=10  dates=2026-09-18..2026-09-20  calendar_days=3
GW 06  games=10  dates=2026-10-10..2026-10-12  calendar_days=3
GW 07  games=10  dates=2026-10-17..2026-10-19  calendar_days=3
GW 08  games=10  dates=2026-10-23..2026-10-25  calendar_days=3
GW 09  games=10  dates=2026-10-31..2026-11-02  calendar_days=3
GW 10  games=10  dates=2026-11-06..2026-11-08  calendar_days=3
GW 11  games=10  dates=2026-11-21..2026-11-23  calendar_days=3
GW 12  games=10  dates=2026-11-27..2026-11-29  calendar_days=3
GW 13  games=10  dates=2026-12-01..2026-12-03  calendar_days=3
GW 14  games=10  dates=2026-12-05..2026-12-06  calendar_days=2
GW 15  games=10  dates=2026-12-12..2026-12-14  calendar_days=3
GW 16  games=10  dates=2026-12-19..2026-12-21  calendar_days=3
GW 17  games=10  dates=2026-12-26..2026-12-27  calendar_days=2
GW 18  games=10  dates=2026-12-29..2026-12-30  calendar_days=2
GW 19  games=10  dates=2027-01-01..2027-01-03  calendar_days=3
GW 20  games=10  dates=2027-01-05..2027-01-07  calendar_days=3
GW 21  games=10  dates=2027-01-16..2027-01-18  calendar_days=3
GW 22  games=10  dates=2027-01-23..2027-01-25  calendar_days=3
GW 23  games=10  dates=2027-01-30..2027-02-01  calendar_days=3
GW 24  games=10  dates=2027-02-06..2027-02-06  calendar_days=1
GW 25  games=10  dates=2027-02-10..2027-02-10  calendar_days=1
GW 26  games=10  dates=2027-02-20..2027-02-20  calendar_days=1
GW 27  games=10  dates=2027-02-27..2027-02-27  calendar_days=1
GW 28  games=10  dates=2027-03-03..2027-03-03  calendar_days=1
GW 29  games=10  dates=2027-03-13..2027-03-13  calendar_days=1
GW 30  games=10  dates=2027-03-20..2027-03-20  calendar_days=1
GW 31  games=10  dates=2027-04-10..2027-04-10  calendar_days=1
GW 32  games=10  dates=2027-04-17..2027-04-17  calendar_days=1
GW 33  games=10  dates=2027-04-24..2027-04-24  calendar_days=1
GW 34  games=10  dates=2027-05-01..2027-05-01  calendar_days=1
GW 35  games=10  dates=2027-05-08..2027-05-08  calendar_days=1
GW 36  games=10  dates=2027-05-15..2027-05-15  calendar_days=1
GW 37  games=10  dates=2027-05-23..2027-05-23  calendar_days=1
GW 38  games=10  dates=2027-05-30..2027-05-30  calendar_days=1
dates=83  dates_with_more_than_one_gameweek=0
```

No date carries two gameweeks; every gameweek holds ten games and spans at
most four calendar days. The snapshot itself stores `matchday = 0` on every
row, so the label is the calendar's own walk, not a stored number.

### Hub and STATS on a real-fixtures save

A `REAL FIXTURES` season built on the shipped snapshot, advanced one day at a
time through the opening weekend:

```text
hub caption: 21/AUG/2026 · GW 1 · 0 OF 380 PLAYED
today's fixtures on 2026-08-21:
  ARS v COV  matchday=1
advanced to 22/AUG/2026 · GW 1 · 1 OF 380 PLAYED
advanced to 23/AUG/2026 · GW 1 · 6 OF 380 PLAYED
advanced to 24/AUG/2026 · GW 1 · 9 OF 380 PLAYED
advanced to 28/AUG/2026 · GW 2 · 10 OF 380 PLAYED
STATS rows (played matchdays):
  MATCHDAY 1 · 21/AUG/2026 · 1 RESULTS
  MATCHDAY 1 · 22/AUG/2026 · 5 RESULTS
  MATCHDAY 1 · 23/AUG/2026 · 3 RESULTS
  MATCHDAY 1 · 24/AUG/2026 · 1 RESULTS
```

The hub's `GW` only moves to 2 once the whole opening weekend is played, and
every `STATS` row for those dates says `MATCHDAY 1` — the same number the
calendar gives those dates.

### Tests

`gd-tools test tests/test_fixture_calendar.gd`:

```text
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    12 │     12 │      0 │       0 │    0.42s │
└───────┴────────┴────────┴─────────┴──────────┘
```

The suite grew two regressions for this issue:
`test_a_real_calendar_keeps_one_gameweek_per_date` (one round per date, span
≤ 4 days) and `test_real_gameweeks_follow_the_calendar` (the number never
runs backwards with the dates and the opening weekend is gameweek one).

## Notes

- Acceptance, one gameweek per date group: shown above — 83 dates, none split,
  38 rounds of ten.
- Acceptance, hub and STATS agree with the calendar: both read the stored
  `matchday` of the fixture rows; the probe prints `GW 1` on 21–24 Aug and
  `MATCHDAY 1` on the same dates, and `GW 2` on 28 Aug.
- Wiki follow-ups listed by the fix are on `master` with PR #215: the `season`
  calendar table and [DR-20261126-03](dr-20261126-03).
- The generated-calendar mode was not touched and its suites still pass.
