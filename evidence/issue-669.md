# Evidence — issue #669

- Issue: https://github.com/waigore/footballsim/issues/669
- PRs: https://github.com/waigore/footballsim/pull/743 (merged), plus the domain PRs #695, #696, #699, #700, #704
- Platform(s) exercised: sim-side only, no new chrome — headless Linux (local) and GitHub Actions (tier 1 and tier 2)

## Expected

Six constraint domains (availability, lineup, season-geometry, rollover,
substitutions, fixtures), each with registry + prose mirror + checker + plants
+ Tier A oracle and Tier B/C where the state is finite; one owner per shared
fact in `data/constraint_ownership.json` with every other domain citing it; the
cross-domain pass exits 0 with no pending citation; wiki constraint page per
domain in sync with its registry; tier checks proved in CI.

## Proof

### Six domains

| Domain | Predicates | With tiers | Deferred | Plants | Alloy variants | Registry | Wiki page |
|--------|-----------|------------|----------|--------|----------------|----------|-----------|
| availability | 7 | 7 | 0 | 8 | 5 | `data/availability_constraints.json` | [Availability constraints](availability-constraints) |
| lineup | 4 | 4 | 0 | 5 | 3 | `data/lineup_constraints.json` | [Lineup constraints](lineup-constraints) |
| season geometry | 5 | 5 | 0 | 6 | 5 | `data/season_geometry_constraints.json` | [Season geometry constraints](season-geometry-constraints) |
| rollover | 2 | 2 | 0 | 6 | 4 | `data/rollover_constraints.json` | [Rollover constraints](rollover-constraints) |
| substitutions | 5 | 5 | 0 | 8 | 4 | `data/substitutions_constraints.json` | [Substitutions constraints](substitutions-constraints) |
| fixtures | 2 | 2 | 0 | 3 | 2 | `data/fixtures_constraints.json` | [Fixtures constraints](fixtures-constraints) |

Every wiki page names each registry id, and each page's cited ids resolve to the
owning registry (availability ids on the lineup page, `C-AVAIL-05`/`C-ELIG-09`
on the rollover page, and so on). The repo mirror (`data/<domain>_constraints.md`)
is what the checker compares, so the wiki page and the machine view move
together.

### Cross-domain pass (owner per fact, no duplicates, no pending)

```text
$ python tools/check_constraints_all.py --check
8 registries, 78 facts, 0 pending

$ python tools/check_constraints_all.py --check --strict
8 registries, 78 facts, 0 pending            (exit 0)

$ python tools/check_constraints_all.py --self-test
self-test: the five cross-domain failures were caught and pending citations pass unless --strict
```

Runtime 0.39 s, well inside the 5 s registry-lint budget. The ownership map
covers the two facts #660 added to availability (`C-AVAIL-06`, `C-AVAIL-07`)
and the two later season-geometry facts (`C-GEOM-04`, `C-GEOM-05`) as well as
the original table in the issue.

### Runtime and fuzz suites

```text
gd-tools test tests/test_availability_constraints.gd tests/test_lineup_constraints.gd \
  tests/test_season_geometry_constraints.gd tests/test_rollover_constraints.gd \
  tests/test_substitutions_constraints.gd tests/test_fixtures_constraints.gd \
  tests/test_availability_fuzz.gd tests/test_lineup_fuzz.gd tests/test_season_geometry_fuzz.gd

Total 86 | Passed 86 | Failed 0 | Skipped 0 | 115.70s
```

### CI wiring

Tier 1 runs a self-test, registry check, plant check and oracle-drift check per
domain (`market-…-lint` … `fixtures-constraints-lint`, plus
`constraints-all-lint`); all green on PR #743:

```text
docs-lint pr-closing-keywords no-comments-lint market-constraints-lint
lineup-constraints-lint season-geometry-constraints-lint
availability-constraints-lint match-report-constraints-lint
constraints-all-lint rollover-constraints-lint substitutions-constraints-lint
fixtures-constraints-lint tools-hygiene arch-lint data-ids skills-isolation
tests build ai-bench-report ux-vlm e2e-smoke        all SUCCESS
```

### Tier C: what this run fixed

The tier-2 Alloy job used to be one job for eight models under a single
ten-minute timeout. The market model alone takes 2m49s locally, and the first
failure aborted every later domain — so the rollover and fixtures models had
never run. PR #743 splits the job into a matrix (one job per model, its own
timeout, log and failure artifact) and repairs both models:

- rollover opened `util/ordering[Step]` without an alias but called `ord/lt`;
  now `as ord` in the model and its three broken variants;
- fixtures' `C-FIX_02` check omitted the `Competition` scope that
  `Fixture.competition: one Competition` needs;
- the `step_repeated` plant dropped only `trace_unique`, which the total
  ordering plus completeness already implied — it now asserts the repeated
  trace it names.

Tier-2 run on `25f1e46`
([run 46348617764](https://github.com/waigore/footballsim/actions/runs/46348617764),
matrix, one job per model — the previous single job failed on `main` at
`tools/formal/rollover/model.als line 53`, which is the failure this fixes):

```text
alloy (market)         success
alloy (lineup)         success
alloy (season_geometry) success
alloy (availability)   success
alloy (rollover)       success
alloy (substitutions)  success
alloy (fixtures)       success
alloy (match_report)   success
```

Local runs of the same commands (pinned Alloy 6.2.0 jar, SHA-256 verified):
market 6 broken variants caught, lineup 3, season geometry 5, availability 5,
rollover 4, substitutions 4, fixtures 2, match report 5 — every model clean and
satisfiable, every plant producing a counterexample.

## Notes

- #660's house yellow table is accepted and availability absorbed it as
  `C-AVAIL-06`/`C-AVAIL-07`; no deferred predicate remains in any of the six
  registries.
- The distinct-fact rule is proved by `check_constraints_all.py`, which fails on
  a duplicate id, a missing owner, an unresolved citation (`--strict`) and a
  registry whose mirror has drifted.
- No game code or chrome changed in this pass: the container's remaining gap
  was proof in CI, not behaviour.
