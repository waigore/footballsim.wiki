# Evidence — issue #837

- Issue: https://github.com/waigore/footballsim/issues/837
- PRs: https://github.com/waigore/footballsim/pull/882 (merged)
- Platform(s) exercised: shared sim engine (headless); desktop and mobile run the same core, so the rule is platform-neutral.

## Expected

Credits come only from the post-2022 catalog, once per interruption: a booked foul is one, an injury is one, a substitution is one, a goal plus its kick-off is one, and plain throw-ins/corners are zero. Each half's board uses that half's credit count with the published base, random band and cap.

## Proof

### Registry (tiers A, B, C)

```text
$ python tools/check_added_time_constraints.py --check --print-summary
6 predicates, 6 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/check_added_time_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 7 plants, 1 controls, 6 alloy maps
$ python tools/check_added_time_constraints.py --oracle scripts/sim/match_engine/added_time_constraints.gd
$ python tools/check_added_time_constraints.py --alloy tools/formal/added_time/model.als
$ python tools/check_constraints_all.py --check
13 registries, 154 facts, 0 pending
```

### Tier A + B + engine behaviour

```text
$ gd-tools test tests/test_added_time_constraints.gd tests/test_added_time_fuzz.gd tests/test_match_laws.gd
49 passed, 0 failed
$ gd-tools test --parallel 4 <tier-1 impacted suites>
All 655 test(s) passed.
$ gd-tools test tests/test_league_season.gd tests/test_league_ui.gd tests/test_match_mode.gd tests/test_knockout_fuzz.gd tests/test_season_availability.gd tests/test_goal_clips.gd
All 114 test(s) passed.
```

The behaviour tests pin: booked foul = 1, injury = 1, substitution = 1, goal then kick-off = 1, plain corner/throw-in = 0, and both half boards inside their capped bands.

### Docs / lint

```text
$ python tools/lint_docs_words.py
All 27 docs <= 500 words.
$ python tools/lint_no_comments.py
All 631 in-scope .gd files are comment-free.
$ python tools/lint_arch.py
arch-lint OK.
```

## Notes

The change is sim-only: no platform-specific code and no UI layout change, so desktop and mobile share it exactly. The added-time board's on-screen chrome is unchanged; only which events move it changes. Wiki follow-ups are committed: Added time owns the catalog, Match cites it, Injuries notes the one-credit rule, and a new Added time constraints page carries `C-ADDED-01..06`.
