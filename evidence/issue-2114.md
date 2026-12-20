# Evidence — issue #2114

- Issue: https://github.com/waigore/footballsim/issues/2114
- PRs: https://github.com/waigore/footballsim/pull/2122 (merged `940972a`), https://github.com/waigore/footballsim/pull/2126 (merged `e3cf225`)
- Platform(s) exercised: macOS desktop, headless Godot 4.7; Linux CI

## Expected

- Tier-2 gate green on main: sql-loops lint, query ceilings and tests-full shard 4.

## Proof

### Failures on main and fixes

| Job | Failure | Fix |
|-----|---------|-----|
| sql-loops | `PLDatabase.rows` inside a loop in `match_bench_rules.gd` (`_matchday_non_eu`) | One batched `SELECT id, club_id, nationality FROM player WHERE club_id IN (...)`, grouped by club |
| query-ceilings | `wiki:player` 126 > 122, `wiki:team` 176 > 172 (repeated `sqlite_master` probes) | `PLDatabase.table_exists` warms all table names in one query per path/epoch |
| tests-full shard 4 | Czech competitions (#2110) all showed the narrow badge `CHANC`; drawer test expected 65 competitions | `NARROW_LABELS` add `CZ1`→`CZE`, `CZ2`→`CZE2`, `CZC`→`CZC`; count now 68 |

### Logs (local, after fix)

```text
python3 tools/lint/lint_sql_loops.py            OK
query ceilings: 46/46 surfaces pass (wiki:player 113, wiki:team 168)
gd-tools test tests/test_ui_league_drawer.gd    26/26 passed
related suites (bench rules, pl_db, picker)     47/47 passed
```

### Screenshot

League hub after the picker label change (CI `ux-vlm-shots` capture, 1600×900):

![league-hub](images/ux-pr2122-league-hub.png)

## Notes

Split into two PRs because the union of impacted tier-1 suites (22) exceeded the 8-minute budget under coverage: #2122 covers sql-loops and shard 4 (8 suites), #2126 covers query ceilings (15 suites). No rule change; wiki Simulation rules unaffected.
