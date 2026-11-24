# Evidence — issue #61

- Issue: https://github.com/waigore/footballsim/issues/61
- PRs: https://github.com/waigore/footballsim/pull/65
- Platform(s) exercised: Linux desktop (headless suites + scene-driven UI suite)

## Expected

Continue drives the season: auto-sim with Dixon–Coles, optional watched matches
through the engine, strongest XIs, and a podium with champion, runner-up,
European places and relegation from the saved rules.

## Proof

```text
full season, seed 2026, generated calendar:
  ARS 106 pts (149-30)  LIV 93  CHE 91  MCI 78  NEW 66  AVL 64
  relegated: WOL 30, BUR 27, LEE 21
  top scorer: V. Gyökeres (ARS) 58
podium summary: champion ARS, runner-up LIV, 6 European places, 3 relegated
```

- `test_league_season` proves: a new season starts on gameweek one with an empty
  table; Continue settles ten autos and moves the clock; a WATCH fixture holds
  the clock, then a finished engine result lands on the save and the clock moves;
  suggestions after five rounds only flag top-six clashes; a full season ends
  with every club on 38 games and a podium read from the rules.
- `test_league_ui` proves the viewer hand-off: tapping a watched fixture starts
  the engine with those clubs, full time returns to the hub, and the score is in
  the save.
- Lineups: `test_strongest_xi` proves best-player-per-slot selection, one keeper,
  no duplicates, and that the XI is written into the save so both paths agree.

## Notes

The matchday loop runs inside one SQLite transaction, so ten matches cost a
handful of statements; a full 380-fixture season simulates in about three
seconds on the reference machine.
