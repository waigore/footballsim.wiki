# Evidence — issue #845

- Issue: https://github.com/waigore/footballsim/issues/845
- PRs: https://github.com/waigore/footballsim/pull/855 (merged), https://github.com/waigore/footballsim/pull/860 (merged)
- Platform(s) exercised: headless sim + tests on Linux (shipped seed db_version 23). Android was not exercised: this environment has no `adb`, emulator or attached device (#818 records the same gap). The surfaces are the same Control tree and the same seed rules every platform renders.

## Expected

Every round whose rule is `host: neutral` plays at a named ground with no home
advantage: FA Cup semi-finals and final, Carabao final, Community Shield →
Wembley Stadium; Copa del Rey final → Estadio de La Cartuja; Supercopa de España
→ King Abdullah Sports City; DFB-Pokal final → Olympiastadion Berlin;
DFL-Supercup → Signal Iduna Park; Coppa Italia final → Stadio Olimpico;
Supercoppa Italiana → Stadio Diego Armando Maradona. The pre-match, bracket, HUD
and cup wiki show that ground and present both clubs as neutral sides. The auto
Poisson draw and the watched engine apply no home edge. Non-neutral rounds keep
their home advantage.

## Proof

### Logs

Neutral rounds and their named venues from the shipped seed (headless probe,
db_version 23):

```text
PROBE FAC SF host=neutral venue=Wembley Stadium
PROBE FAC F host=neutral venue=Wembley Stadium
PROBE EFLC F host=neutral venue=Wembley Stadium
PROBE CS F host=neutral venue=Wembley Stadium
PROBE CDR F host=neutral venue=Estadio de La Cartuja
PROBE SCE SF host=neutral venue=King Abdullah Sports City
PROBE SCE F host=neutral venue=King Abdullah Sports City
PROBE DFBP F host=neutral venue=Olympiastadion Berlin
PROBE DFLS F host=neutral venue=Signal Iduna Park
PROBE CI F host=neutral venue=Stadio Olimpico
PROBE SCI F host=neutral venue=Stadio Diego Armando Maradona
```

The installed tie resolves the venue from the round rule (no club stadium), the
Poisson lambdas are equalised, and the watched engine turns its home advantage
off while a friendly keeps it:

```text
PROBE CS F resolved_venue=Wembley Stadium neutral=true
PROBE CS F neutral_modifiers home=0.9296 away=1.0819
PROBE CS F lambda home=1.2550 away=1.2550
PROBE CS F bench neutral=true venue=Wembley Stadium
PROBE CS F engine home_advantage=0.000 neutral=true venue=Wembley Stadium
PROBE friendly engine home_advantage=0.050
PROBE knockout scan ok=true checked=7
```

### Formal verification

New knockout predicates `C-KO-06` (a neutral round names its venue) and `C-KO-07`
(no neutral home edge), proven by the runtime oracle (tier A) and the seeded fuzz
(tier B), with plants:

```text
$ python tools/check_knockout_constraints.py --check
7 predicates, 7 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_knockout_constraints.py --plants
9 plants, 1 controls, 2 alloy maps
$ python tools/check_constraints_all.py --check
11 registries, 145 facts, 0 pending
```

### Tests

```text
tests/test_league_cups.gd            test_a_neutral_round_names_its_venue_and_drops_the_home_edge
tests/test_knockout_fuzz.gd          test_a_watched_neutral_final_turns_the_home_edge_off
tests/test_knockout_constraints.gd   green scan + early_fa_cup_forced_lower + neutral_tie_without_venue plants
tests/test_league_cup_ui.gd          WikiCup.draw_note reads "WEMBLEY STADIUM  ·  NO HOME ADVANTAGE"
```

All 35 cup/knockout tests pass; the full impacted set (198 tests) passes.

## Notes

- The venue is derived from `competition.rules` (the round's own rule) rather
  than a saved column (#860), so the save schema is unchanged and a round's venue
  is always its config value.
- Wiki follow-up done: Domestic cups (named neutral list, no-home-advantage,
  neutral presentation) and Knockout constraints (`C-KO-05..07`); DR-20261201-04.
- `e2e_smoke.gd` times out on this host at the 212 s wall budget under load; the
  same timeout occurs on unmodified `main`, so it is host speed, not this change.
