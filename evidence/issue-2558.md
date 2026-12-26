# Evidence — issue #2558

- Issue: https://github.com/waigore/footballsim/issues/2558
- PR: https://github.com/waigore/footballsim/pull/2663 (open, squash auto-merge armed)
- Platform(s) exercised: Linux headless Godot 4.7.2 test harness (shared desktop/mobile sim code)

## Expected
Implement the Swiss simulation rules: `SSL` 33+5 full-points split, `SCL` 36-matchday quadruple schedule, `SSL` 11th vs `SCL` 2nd two-leg Barrage, 64-club `SC` pool excluding FC Vaduz, `SUI` UEFA rank-17 access with Vaduz pass-down, `LIE` cup-only slot for Vaduz, Swiss tiebreaks, jobs/youth, and formal verification for `C-GEOM-28` plus Swiss coverage on existing season-geometry predicates.

## Proof
### Runtime tests
```text
gd-tools test tests/test_switzerland_split.gd tests/test_switzerland_europe.gd tests/test_denmark_europe.gd
=> 26 passed

gd-tools test tests/test_season_geometry_constraints.gd
=> 32 passed

gd-tools test tests/test_league_cups.gd tests/test_league_rules.gd tests/test_rules_split.gd tests/test_jobs.gd
=> 127 passed

gd-tools test tests/test_competition_projection.gd tests/test_scotland_pyramid.gd tests/test_denmark_split.gd tests/test_denmark_europe.gd
=> 69 passed
```

### Constraint / formal registry
```text
python tools/constraints/check.py --domain season_geometry --check --plants --alloy tools/formal/season_geometry/model.als --oracle scripts/sim/league/geometry_constraints.gd --print-summary
=> 29 predicates, 29 with tiers, 0 deferred, 30 plants, 1 controls, 20 alloy maps

python tools/constraints/check.py --all --check
=> 38 registries, 427 facts, 0 pending
```

### Repository gates
```text
python tools/seed/seed.py pl-snapshot verify
=> verify: OK

python tools/lint/lint_arch.py --require-rules-tests
=> arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python tools/lint/lint_no_comments.py
=> All 1415 in-scope .gd files are comment-free.

python tools/ci/select_impacted_tests.py --check-complete
=> graph impact complete (1124 .gd files, 4 hubs)

python tools/lint/lint_pr_size.py --base origin/main --estimate
=> 40 files (max 64), 1356 churn (max 2880), 78 suites (max 80) — under cap
```

## Notes
- Swiss split extraction uses `ssl_split_lock` (6/6, five rounds, full points, band-locked order).
- The Swiss Cup pool stays at 64 entrants (12 + 9 + 43 or 11 + 10 + 43 with Vaduz in SSL), never includes `LIE`, and keeps the neutral Stadion Wankdorf final.
- `C-GEOM-28` is in the registry, prose mirror, runtime oracle, plant corpus, Alloy model and broken variant; existing Swiss clauses are mirrored for C-GEOM-01/03/04/05/06/08/12.
- Sim-only issue: UI surfaces and screenshots are covered by UX sub-issue #2559; this page records the sim/formal proof. Awaiting PR #2663 merge before `resolved`.
