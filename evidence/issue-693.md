# Evidence — issue #693

- Issue: https://github.com/waigore/footballsim/issues/693
- PRs: https://github.com/waigore/footballsim/pull/732 (merged)
- Platform(s) exercised: headless Linux (Godot 4.7, gd-tools). Shared sim; desktop and mobile build the same code.

## Expected

Each goal on the saved scoreline has one clip, in minute order, and the running
score on the last clip is the fixture score. Wiki: [Season](season) (goal clips).

## Actual before this change

`LeagueHighlights.store_auto` walked goal events and incremented a home/away
score from those rows alone. If the event list was short of the saved score, the
clips were short too, and nothing caught it.

## Proof

The clips now belong to the match-report constraint domain (`C-MATCH-11`,
`C-MATCH-12`, `C-MATCH-13`). The runtime oracle `MatchReportConstraints.scan("clips")`
reads `league_fixture` and `goal_highlight` for every played fixture and fails on:

- a clip count that does not equal the number of goal events,
- a clip count that does not equal the saved score (home goals plus away goals),
- clips out of minute order or a running score that does not end at the saved score.

### Plant corpus (known-defect probes)

`data/match_report_plants.json` gained three plant specs, one per predicate, each
proven to trip its id and nothing else:

- `clip_missing_for_a_goal_event` → `C-MATCH-11`
- `clips_short_of_the_score` → `C-MATCH-12`
- `clips_end_on_the_wrong_score` → `C-MATCH-13`

### Suites

```text
tests/test_match_report_constraints.gd  27 tests pass (clips scope, plants, registry)
tests/test_match_report_fuzz.gd          8 tests pass (seeded AUTO fixtures)
tests/test_match_report_constraints.gd tests/test_match_report_fuzz.gd tests/test_league_rules.gd
                                         57 tests pass
```

The seeded fuzz advances a pristine season to real AUTO fixtures and scans the
`clips` scope over the settled save.

### Registry parity

```text
python tools/check_match_report_constraints.py --self-test  → ok
python tools/check_match_report_constraints.py --check      → 13 predicates, 13 tiered
python tools/check_match_report_constraints.py --plants     → 12 plants, 1 control, 2 alloy maps
python tools/check_match_report_constraints.py --oracle     → ok
python tools/check_match_report_constraints.py --alloy      → ok
python tools/check_constraints_all.py --check               → 8 registries, 77 facts, 0 pending
```

## Notes

This is a check, not a rule change: clips stay correct whenever the goal events
already match the score. The clips share the saved scoreline, so the oracle now
catches drift from the same cases as the goal-count bug (#689). The predicates are
tiers A and B (runtime oracle and seeded fuzz); no Alloy model is required.
