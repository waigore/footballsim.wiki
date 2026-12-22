# Evidence — issue #2219

- Issue: https://github.com/waigore/footballsim/issues/2219
- PRs: https://github.com/waigore/footballsim/pull/2229 (merged `c5052c19`), https://github.com/waigore/footballsim/pull/2231 (merged `c534c6c9`), https://github.com/waigore/footballsim/pull/2232 (merged `6f664782`)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2; Linux CI

## Expected

Tier-2 gate green on main: clear the full-suite, query-ceiling and constraint-count failures reported by the scheduled run.

## Proof

### Failures on main and fixes

| Run / job | Failure | Fix |
|-----------|---------|-----|
| 50859037337 · tests-full shard 4/4 | `test_conditions_constraints` expected old predicate counts (lineup 12, market 78, season geometry 13) after recent seed work | Updated the shared constraint counts and registry expectation (#2229) |
| 50859037337 · query-ceilings | New leagues pushed cold-open query counts over their recorded ceilings | Grouped club counts and batched market-news lookups (#2229); ratcheted the lower ceilings afterwards (#2231) |
| 50915348869 · tests-full shard 1/4 | Runner engine error: `save database is missing: user://saves_test_ui_issue58_<pid>/scroll-hub.sqlite` after `test_league_ui` teardown | Detach the season and wait one frame after queue-freeing the game before cleaning scratch saves (#2232) |

In run 50915348869 the other full-suite shards, query-ceilings, and the remaining tier-2 jobs passed. Coverage-gate was skipped only because shard 1 failed.

### Logs (local, after fixes)

```text
gd-tools test tests/test_league_ui.gd --timeout 900 --durations 5
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
│    39 │     39 │      0 │       0 │  577.70s │
engine_errors: []  engine_warnings: []
[OK] All 39 test(s) passed.

gd-tools test tests/test_conditions_constraints.gd --timeout 300
[OK] All 21 test(s) passed.

query ceiling sweep
SWEEP OK surfaces=46 wall=154.9s out=.gd-tools/query_ceilings_measured.json
python3 tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.
python3 tools/lint/lint_query_ceilings.py --base-ref origin/main
Query ceiling guard OK.
```
### Green tier-2 run on main

Run https://github.com/waigore/footballsim/actions/runs/50981306147 on `main` (`916eed66`) passed every tier-2 job, including the full suite, coverage gate, census, movement-final, fuzz, alloy, query ceilings/ratchet and TOI e2e.

| Job | Result | Window |
|-----|--------|--------|
| tests-full shard 1/4 | success | 05:29:22 → 05:44:50 (~15.5 min) |
| tests-full shard 2/4 | success | 05:29:12 → 05:41:08 (~12 min) |
| tests-full shard 3/4 | success | 05:29:01 → 05:41:32 (~12.5 min) |
| tests-full shard 4/4 | success | 05:29:25 → 05:45:41 (~16.3 min) |
| coverage-gate | success | 05:45:47 → 05:46:06 |

```text
Merge shard coverage and enforce 90%
│ Lines    │ 84353 │ 76554 │ 90.8% │
│ Branches │ 32095 │ 28864 │ 89.9% │
90.8% line coverage (threshold: 90%)
```

All shards finished inside the 20-minute limit, so the merged 90% coverage gate ran and passed.


## Notes

No simulation rule changed; the wiki Simulation rules are unaffected. The league UI failure was a test teardown race: the game's queued frame could still tick after the scratch save directory had been removed, reopening the deleted Scroll Hub save. The other fixes corrected expected constraint counts and trimmed cold-open queries. All three PRs are merged into main.
