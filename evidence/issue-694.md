# Evidence — issue #694

- Issue: https://github.com/waigore/footballsim/issues/694
- PRs: pending (this run)
- Platform(s) exercised: Linux desktop, Godot 4.7.2, headless suite.

## Expected

Every played play-off and relegation tie writes a full synthetic (AUTO) match
report through the same path as a league or cup fixture: goals, assists, cards,
injuries, player lines and absences. Extra-time goals use extra-time minutes.
Cards and injuries settle into bans and absences the same way. Extra time and
penalties still decide the tie; the report never changes the winner.

## Actual before this change

`LeaguePlayoffs` and `LeagueRelegation` (and the Serie B / Segunda play-off
helpers) sampled a score with the Poisson model and wrote nothing else — no
`MatchEvents`, no `LeagueSettle.auto`, no player lines or absences. The ties
were score-only.

## Proof

### Logs

The new oracle predicates (C-MATCH-11/12/13) run over every played tie leg:

```text
$ python3 tools/check_match_report_constraints.py --check --print-summary
13 predicates, 13 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/check_match_report_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 12 plants, 1 controls, 2 alloy maps
$ python3 tools/check_constraints_all.py --check
8 registries, 77 facts, 0 pending
```

The suite proves a played tie leg writes events, player lines and absences that
scan green, and that a settled two-tier pyramid writes lawful tie reports:

```text
$ gd-tools test --parallel 4 tests/test_match_report_constraints.gd \
    tests/test_match_report_fuzz.gd tests/test_german_relegation.gd \
    tests/test_italian_pyramid.gd tests/test_spanish_pyramid.gd
77 tests, 77 passed
```

```text
$ gd-tools test --parallel 4 <51 impacted suites>
779 tests, 779 passed
```

## Notes

- New writer `scripts/sim/league/tie_reports.gd` mirrors `LeagueSeasonSim._record`:
  `MatchEvents.side` → `LeagueReport.add_events` → `LeagueSettle.auto` (player lines
  and availability) → `LeagueHighlights.store_auto`. Extra-time goals ride the
  existing `extra_goals` argument stamped 91–120.
- Tie legs are written when the season settles (`SeasonSettle.apply` and
  `SeasonSettle.write_reports`, also called from the rollover), once per leg, and
  never join a league table or the calendar counts (`stage = 'TIE'` is filtered
  out of standings, calendar queries and matchday counts). The sampled winner is
  unchanged; it is copied onto the report row for `C-MATCH-13`.
- Formal verification: registry `data/match_report_constraints.json` gains
  `C-MATCH-11/12/13` (tiers A, B); the prose mirror, the ownership map, the
  runtime oracle (`_tie_rows`, `_tie_score`, `_tie_winner`) and the plant corpus
  (`tie_without_events`, `tie_scoreless_events`, `tie_winner_outside`) all move
  with them.
- Wiki follow-up done: [Season](season) now states play-off and relegation ties
  get a full synthetic report, not a score only.
