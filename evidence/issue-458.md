# Evidence — issue #458

- Issue: https://github.com/waigore/footballsim/issues/458
- PRs: https://github.com/waigore/footballsim/pull/467 (carries the sim), https://github.com/waigore/footballsim/pull/469 (merged into the cup branch)
- Platform(s) exercised: headless Godot 4.7, seed build

## Expected
Every enabled country's cups and supercups run end-to-end in a save: rounds are
drawn from the season seed, fixtures settle on the shared clock, ties follow
each cup's own legs and extra-time rules, the save keeps the state, and the
winner feeds its European slot.

## Proof

### Sim modules
- `scripts/sim/league_cup.gd` — catalogue, entry pool, host/tier/region rules, stage.
- `scripts/sim/league_cup_draw.gd` — seeded draw with regional sections.
- `scripts/sim/league_cup_tie.gd` — single-leg and aggregate settlement, extra time, penalties.
- `scripts/sim/league_cup_state.gd` — `cup_round`/`cup_tie` state, fixture install, progression, bracket, honours.
- `LeagueSeasonBoot`, `LeagueSeason`, `LeagueSeasonSim` and `LeagueSeasonSummary` extended.

### Tests
```text
tests/test_league_cups.gd — 8 passed
  first-round pools, draw determinism, Shield settlement, round-two progression,
  two-leg aggregate, save/reopen, ledger isolation, no watch flag
tests/test_cup_season.gd — 2 passed
  every shipped country starts its cups; a full PL cup season reaches every final
  and the podium names three cups
```

### Formats exercised
FA Cup (8 rounds, 124 clubs), Carabao Cup (preliminary + 6 rounds, two-leg
semi-finals), Community Shield (one match, penalties), Copa del Rey (two-leg
preliminary, 126 clubs), Supercopa (four clubs), DFB-Pokal (64 clubs, six
rounds), DFL-Supercup (one match, penalties).

## Notes
Cup fixtures are auto-sim only in this workstream (a cup fixture refuses a Watch
flag), so the live broadcast stays a league and friendly surface. Extra time and
penalties are applied in the auto-sim where the cup's round requires a winner.
Cups are off unless `LeagueSeason.create(..., cups := true)`; the wizard toggle
in #459 turns them on by default.
