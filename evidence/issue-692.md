# Evidence — issue #692

- Issue: https://github.com/waigore/footballsim/issues/692
- PR: https://github.com/waigore/footballsim/pull/701 (merged 2026-11-29)
- Platform(s) exercised: sim-side only (no new chrome); macOS arm64 and CI tier 1 (ubuntu).

## Expected

- Each existing report rule is a named predicate in the match-report registry,
  with a prose line that matches
- An oracle or seeded check fails if a penalty gains an assist, an assist is the
  scorer, an outsider is named, a minute is illegal, or a replay drifts
- Existing passing tests stay green
- Formal verification: registry lists the predicates; named checks exist for the
  agreed tiers; the resolver proves the invariants in CI or a documented harness

## Proof

New domain: `data/match_report_constraints.json` (8 predicates) and its prose
mirror `data/match_report_constraints.md`. The registry is registered in the
shared seam (`data/constraint_ownership.json`, `tools/constraints_registry.py`),
so the cross-domain pass covers it.

```text
$ python tools/check_match_report_constraints.py --self-test
self-test: the match-report registry, plant, oracle and model shapes were caught

$ python tools/check_match_report_constraints.py --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_match_report_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 7 plants, 1 controls, 0 alloy maps

$ python tools/check_match_report_constraints.py --oracle scripts/sim/league/match_report_constraints.gd
(exit 0)

$ python tools/check_constraints_all.py --check
8 registries, 70 facts, 0 pending
```

Tier A oracle (`MatchReportConstraints.scan("report")`) checks penalty/assist,
selection, the minute window, one exit minute and no-event-after-exit.

Tier B (`tests/test_match_report_fuzz.gd`) proves the same rules over seeded
draws and adds the replay and penalty-tag invariants.

```text
$ gd-tools test tests/test_match_report_constraints.gd tests/test_match_report_fuzz.gd tests/test_league_rules.gd
[OK] All 47 test(s) passed.
```

Plants cover each oracle predicate plus a must-miss control. CI runs the checker
as `match-report-constraints-lint` and the cross-domain pass as
`constraints-all-lint`.

## Notes

The extra-time minute rule (#690) and the dual-exit rule (#691) are named here
as `C-MATCH-04/05` and `C-MATCH-07/08`; the five rules that already held are
`C-MATCH-01/02/03/04/06`.
