# Evidence — issue #59

- Issue: https://github.com/waigore/footballsim/issues/59
- PRs: https://github.com/waigore/footballsim/pull/65
- Platform(s) exercised: Linux desktop (headless SQLite suites)

## Expected

A named, self-contained SQLite save per season that copies the seed, carries its
own `league_rules`, and leaves single-match mode on the cached seed.

## Proof

```text
tables in a save: save_meta, league_rules, league_fixture, league_table,
                  match_event, league_player_stat + every seed table
league_rules:     (win 3, draw 1, ucl 4, uel 1, uecl 1, relegation 3,
                   matchdays 38, 2026-08-15..2027-05-22, fixture_days, generated)
```

- `test_league_save` proves: the file is written under `user://saves`, the seed
  tables come along, rules round-trip (including a changed UCL count), two saves
  never share a file, a save reopens on its own clock, deletion unbinds, and
  closing a save returns the game to the cached seed.
- `test_league_ui` proves the load list opens and deletes saves and the wizard
  stores the name, calendar mode and advance mode.
- Wiki: [Season](season) and [DR-20261124-01](dr-20261124-01) document the
  game-vs-save split and every regulation field.

## Notes

The repository reads the save while it is open (`PLRepository.table()` switches
to the live `league_table`), so the encyclopedia shows the season in progress.
