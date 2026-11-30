# Evidence — issue #694

- Issue: https://github.com/waigore/footballsim/issues/694
- PRs: https://github.com/waigore/footballsim/pull/742 (merged)
- Platform(s) exercised: Linux desktop, Godot 4.7.x, headless suite.

## Expected

Every played play-off and relegation tie writes a full synthetic (AUTO) match
report through the same path as a league or cup fixture: goals, assists, cards,
injuries, player lines and absences. Extra-time goals use extra-time minutes.
Cards and injuries settle into bans and absences the same way. Extra time and
penalties still decide the tie; the report never changes the winner. The Season
page says so.

## Actual before the fix

`LeaguePlayoffs` and `LeagueRelegation` (and the Serie B / Segunda play-off
helpers) sampled a score with the Poisson model and wrote nothing else — no
match events, no `LeagueSettle.auto`, no player lines or absences. Those ties
were score-only.

## Proof

Formal verification is in place and green on `main`:

```text
$ python3 tools/check_match_report_constraints.py --check
16 predicates, 16 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python3 tools/check_match_report_constraints.py --plants
0 predicates, 0 with tiers, 0 deferred, 21 plants, 1 controls, 2 alloy maps

$ python3 tools/check_match_report_constraints.py --oracle \
    scripts/sim/league/match_report_constraints.gd
(exit 0)

$ python3 tools/check_constraints_all.py --check
8 registries, 80 facts, 0 pending
```

The two tie predicates are `C-MATCH-15` (a played play-off, play-out or
relegation leg writes match-event rows, player lines and absences) and
`C-MATCH-16` (the tie winner still matches the score, extra time and penalties
rule). Their plants are `tie_without_events` and `tie_winner_outside`, and the
runtime oracle reads them through `_tie_rows`.

The suites that own the behaviour, run on `main` at the merged commit:

```text
$ gd-tools test tests/test_match_report_constraints.gd tests/test_match_report_fuzz.gd
52 tests, 52 passed

$ gd-tools test tests/test_german_relegation.gd tests/test_italian_pyramid.gd \
    tests/test_spanish_pyramid.gd
42 tests, 42 passed
```

## Notes

- `scripts/sim/league/tie_reports.gd` mirrors `LeagueSeasonSim._record`:
  match events → `LeagueReport.add_events` → `LeagueSettle.auto` (player lines
  and availability) → `LeagueHighlights.store_auto`. Extra-time goals are
  stamped 91–120.
- Tie legs are written when the season settles (`SeasonSettle.apply` and
  `SeasonSettle.write_reports`, also called from the rollover), once per leg.
  They carry `stage = 'TIE'`, which keeps them out of league tables, calendar
  counts and matchday totals. The sampled winner is unchanged and is copied
  onto the report row, which is what `C-MATCH-16` checks.
- Wiki follow-up done: [Season](season) states play-off and relegation ties get
  a full synthetic report, not a score only (wiki commit `80bbd90`).
