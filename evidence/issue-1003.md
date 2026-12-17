# Evidence — issue #1003

- Issue: https://github.com/waigore/footballsim/issues/1003
- PRs: [core lineup/bench/availability #1912](https://github.com/waigore/footballsim/pull/1912), [cup/friendly AUTO parity #1917](https://github.com/waigore/footballsim/pull/1917), [Poisson lineup/handicap API #1915](https://github.com/waigore/footballsim/pull/1915), [league AUTO parity #1918](https://github.com/waigore/footballsim/pull/1918), [pre-match SHORT label #1914](https://github.com/waigore/footballsim/pull/1914)
- Platform(s) exercised: Linux headless tests (GDScript), Alloy 6.2.0 (Java), local UX catalogue capture

## Expected

Availability is strict across the XI, the named bench, and friendlies. A side
fields only eligible, fit bodies; with 7–10 fit bodies it kicks off short with
an empty bench, and below seven it never kicks off (forfeit 0–3 or 0–0 void,
serving one match of pending competition bans for both sides). Watched and AUTO
paths read the same fit-only XI and floor decision; the AUTO Poisson path scales
a short side's expected goals by `own × 0.85^m` and `opponent × 1.20^m` for
`m = 11 − n`. A short 7–10 briefing shows `SHORT · N/11` in the `OUT` panel,
and a sub-seven Watch settles straight to the forfeit/void report.

## Proof

### Screenshots

Pre-match briefing (friendly capture, `pre-match` screen):

![pre-match](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1003-pre-match.png)

### Logs

Changed suites and key sim suites:

```text
gd-tools test --parallel 4 --timeout 300 \
  tests/test_availability_constraints.gd tests/test_friendlies_flows.gd \
  tests/test_lineup_constraints.gd tests/test_match_floor.gd \
  tests/test_poisson_model.gd tests/test_pre_match.gd \
  tests/test_season_availability.gd tests/test_ui_pre_match.gd \
  tests/test_cup_season.gd tests/test_cup_tied.gd tests/test_league_cups.gd \
  tests/test_knockout_constraints.gd tests/test_league_rules.gd
[OK] All 370 test(s) passed.
```

Engine and league impacted batches:

```text
tests/test_engine_rules.gd tests/test_injury_replacement.gd tests/test_match_laws.gd
tests/test_match_mode.gd tests/test_match_ai_choices.gd tests/test_match_stats.gd
tests/test_tactics.gd -> [OK] All 267 test(s) passed.
tests/test_match_engine_fuzz.gd tests/test_match_phase_constraints.gd
tests/test_match_shape_constraints.gd tests/test_match_restart_kicks.gd
tests/test_knockout_constraints.gd tests/test_commentary.gd tests/test_pitch_geometry.gd
-> [OK] All 371 test(s) passed.
tests/test_academy_promotion.gd tests/test_cup_season.gd tests/test_cup_tied.gd
tests/test_friendlies_mint.gd tests/test_friendlies_ui.gd tests/test_goal_highlights.gd
tests/test_league_busy.gd tests/test_league_cup_ui.gd tests/test_league_cups.gd
tests/test_league_rules.gd tests/test_market_finance.gd tests/test_market_move.gd
-> [OK] All 223 test(s) passed.
```

Formal checks:

```text
python3 tools/constraints/check.py --domain lineup --check --plants \
  --alloy tools/formal/lineup/model.als --oracle scripts/sim/league/lineup_constraints.gd --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 10 alloy maps
python3 tools/constraints/check.py --domain substitutions --check --plants \
  --alloy tools/formal/substitutions/model.als --oracle scripts/sim/match_engine/substitutions_constraints.gd --print-summary
13 predicates, 13 with tiers, 0 deferred, 26 plants, 1 controls, 15 alloy maps
python3 tools/constraints/check.py --domain availability --check --plants \
  --alloy tools/formal/availability/model.als --oracle scripts/sim/league/availability_constraints.gd --print-summary
14 predicates, 14 with tiers, 0 deferred, 16 plants, 1 controls, 13 alloy maps
python3 tools/formal/alloy_check.py --model tools/formal/lineup/model.als --broken-from data/lineup_plants.json
alloy: model.als clean and satisfiable; 10 broken variant(s) caught
python3 tools/formal/alloy_check.py --model tools/formal/substitutions/model.als --broken-from data/substitutions_plants.json
alloy: model.als clean and satisfiable; 15 broken variant(s) caught
python3 tools/formal/alloy_check.py --model tools/formal/availability/model.als --broken-from data/availability_plants.json
alloy: model.als clean and satisfiable; 13 broken variant(s) caught
python3 tools/constraints/check.py --all --check
32 registries, 346 facts, 0 pending
python3 tools/lint/lint_arch.py
arch-lint OK
python3 tools/lint/lint_no_comments.py
All 946 in-scope .gd files are comment-free.
```

## Notes

- Design record: [DR-20261217-01](https://github.com/waigore/footballsim/wiki/dr-20261217-01).
- Wiki rule pages and constraint mirrors updated with the merged code; superseded
  clauses marked in DR-20261125-14 and DR-20261201-11.
- The pre-match screenshot is the affected `pre-match` catalogue screen; the
  short-side `SHORT · N/11` label and sub-seven instant report are covered by
  `tests/test_pre_match.gd` and `tests/test_ui_pre_match.gd`.
