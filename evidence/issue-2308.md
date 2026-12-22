# Evidence — issue #2308

- Issue: https://github.com/waigore/footballsim/issues/2308
- PRs: https://github.com/waigore/footballsim/pull/2321 (merged `78ae343f`), https://github.com/waigore/footballsim/pull/2332 (merged `27570f88`), https://github.com/waigore/footballsim/pull/2334 (merged `26feb465`), https://github.com/waigore/footballsim/pull/2344 (merged `24565654`), https://github.com/waigore/footballsim/pull/2347 (merged `b5f75139`)
- Platform(s) exercised: Linux CI (GitHub Actions, Godot 4.7.2); local headless Godot 4.7.2

## Expected

Tier-2 gate green on main: clear the full-suite, coverage-gate and UX VLM failures reported by the scheduled run.

## Proof

### Failures on main and fixes

| Run / job | Failure | Fix |
|-----------|---------|-----|
| 51096882971 · sql-loops | SQL in loops in `league_conmebol_entries.gd` (cup winners, stub carry) and `market_australia.gd` `comply` | One `select_in` per pass, stubs fetched once (#2321) |
| 51096882971 · query-ceilings | Competition rules view ran 362 queries (CONMEBOL plan built 3x, per-club loads) | Plan once, prefetch `clubs_by_ids` (107 queries) (#2321) |
| 51096882971 · tests-full shards 2/4, 3/4 | 20-min shard timeout hid later failures | Six tier-2 shards (~10 min each) (#2321) |
| 51171438630 · tests-full shard 1/6 | `test_market_sandbox` expected 15 open windows; the seed opens 26 | Count the seeded associations (#2332) |
| 51171438630 · tests-full shard 2/6 | `test_wiki_screen` competition strip labels collided after the South American leagues | Distinct South American display and compact labels (#2332) |
| 51171438630 · tests-full shard 3/6 | `test_pl_stats` expected 39 competitions; the seed carries 50 | Updated the seed counts (#2332) |
| 51171438630 · tests-full shard 3/6 | `test_conditions_constraints` expected 17 season-geometry predicates after C-GEOM-18 landed | Updated the count to 18 (#2344); fixed the stale doc prose (#2347) |
| 51171438630 · tests-full shard 3/6 and 4/6 | `test_australia_cup` and `test_australia_season` lost the Australia Cup after #2327 replaced the Australia row in `COUNTRY_LEAGUES` | Restored `"Australia": ["ALM"]` (#2334) |

### Green tier-2 run on main

Run https://github.com/waigore/footballsim/actions/runs/51185496865 on `main` (`24565654`), attempt 2, passed every tier-2 job: full suite shards 1-6, merged coverage gate, census, movement-final, ux-vlm-catalogue, fuzz, match-clock-fuzz, added-time-fuzz, alloy, sql-loops, query-ceilings, query-ratchet, toi-august-e2e, custom-clubs-e2e and ui-playtest-e2e.

| Job | Result | Window (UTC) |
|-----|--------|--------------|
| tests-full shard 1/6 | success | 22:25:05 → 22:34:52 (~9.8 min) |
| tests-full shard 2/6 | success | 22:24:35 → 22:34:24 (~9.8 min) |
| tests-full shard 3/6 | success | 22:24:11 → 22:34:14 (~10.0 min) |
| tests-full shard 4/6 | success | 22:34:54 → 22:45:23 (~10.5 min) |
| tests-full shard 5/6 | success | 22:24:47 → 22:34:45 (~10.0 min) |
| tests-full shard 6/6 | success | 22:24:12 → 22:34:25 (~10.2 min) |
| coverage-gate | success | 22:45:28 → 22:45:44 |
| ux-vlm-catalogue | success (attempt 2) | 22:48:02 → 22:49:23 |

```text
merge_coverage_shards.py --self-test
self-test: path merge recovers 4/4 where the file_id merge undercounts to 2/4
merged 929 files by path into .gd-tools/coverage
│ Lines    │ 89170 │ 81115 │ 91.0% │
│ Branches │ 33997 │ 30625 │ 90.1% │
91.0% line coverage (threshold: 90%)
```

Attempt 1's `ux-vlm-catalogue` flagged the `encyclopedia` screen overflow; attempt 2 passed, and the phone/wiki overlap fix is also in https://github.com/waigore/footballsim/pull/2338.

### Logs (local, after fixes)

```text
gd-tools test tests/test_australia_cup.gd tests/test_australia_season.gd \
  tests/test_conditions_constraints.gd tests/test_wiki_screen.gd tests/test_pl_stats.gd
4 failed, 75 passed, 0 skipped   (before #2334/#2344 landed)
gd-tools test tests/test_australia_cup.gd tests/test_australia_season.gd \
  tests/test_conditions_constraints.gd
all passed (3 + 9 + 21 tests)
python3 tools/lint/lint_docs_words.py    All 41 docs ≤ 500 words.
python3 tools/lint/lint_arch.py          arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
python3 tools/ci/select_impacted_tests.py --check-complete   graph impact complete.
python3 tools/constraints/check.py --domain season_geometry --check --print-summary
18 predicates, 18 with tiers, 0 deferred
```

## Notes

The Australia Cup lost its country mapping when #2327 edited `LeagueCup.COUNTRY_LEAGUES`; #2334 restored it. The season-geometry family gained C-GEOM-18 in #2328, so #2344 updated the counts and #2347 fixed the stale prose count. Run 51185496865 proves the full suite and merged 90% coverage gate on main.
