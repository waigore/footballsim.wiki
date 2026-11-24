# Evidence — issue #73

- Issue: https://github.com/waigore/footballsim/issues/73 (part of
  [#72](https://github.com/waigore/footballsim/issues/72))
- PR: [#95](https://github.com/waigore/footballsim/pull/95) (merged 2026-11-24, squash `a25b2ec`);
  [#96](https://github.com/waigore/footballsim/pull/96) (merged 2026-11-24, squash `ab08f28`, the rebuild proof)
- Platform(s) exercised: headless suites on macOS arm64; the shared full-season
  run in `tests/test_league_season.gd`

## Expected

`league_table` keeps home and away P/W/D/L/GF/GA beside the official row; each
result moves the right side; a save written before the columns recomputes them
from the played fixtures on load, with no player-visible migration.

## Proof

### Schema

```
PRAGMA table_info(league_table) →
club_id, played, won, drawn, lost, gf, ga, points,
home_played, home_won, home_drawn, home_lost, home_gf, home_ga,
away_played, away_won, away_drawn, away_lost, away_gf, away_ga
```

`tests/test_league_save.gd::test_the_league_table_keeps_home_and_away_aggregates`
pins every one of them.

### A result moves the side of the club that played it

`LeagueRecord.save_result` now calls `_apply_table(..., "home")` for the home
club and `(..., "away")` for the away club, and the single `UPDATE` moves the
overall columns and that club's side columns together.

`test_continue_settles_the_autos_and_moves_the_clock` asserts, after one
matchday, that for every club `home_played + away_played == played` and that the
side goals add up to `gf` / `ga`.

### A full season adds up

`test_every_side_total_matches_the_fixture_ledger` runs on the completed 380-game
season and compares each club's `home_played`, `home_gf` and `home_ga` against a
`GROUP BY home_club_id` over `league_fixture`, plus the six home+away sums. The
round-robin test also pins 19 home and 19 away games per club.

### An older save

`test_an_older_save_gains_the_side_columns_when_it_opens` rewrites a save's table
back to the seven original columns, reopens it through `LeagueSave.open`, and
finds the twelve side columns added on zero. `LeagueSeason.open` then calls
`recompute_table`, which `test_recompute_restores_a_drifted_side_record` proves
repairs a corrupted row back to the ledger.

`test_opening_a_save_rebuilds_its_side_totals` (PR #96) closes the loop: a
finished save has its side columns zeroed, is reopened through
`LeagueSeason.open`, and comes back with 19 home games per club, 380 in all, and
side goals equal to `SUM(home_goals) + SUM(away_goals)` over the played
fixtures.

### Wiki

[Season](season) — Standings now documents the side aggregates, the single
write, the recompute on open and the absence of home/away points.

## Suites and gates

```
tests/test_league_save.gd      11 passed
tests/test_league_season.gd    15 passed
patch coverage on the changed data paths   100% (league_record), 89% (league_save)
python tools/lint_arch.py      arch-lint OK
```
