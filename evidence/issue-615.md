# Evidence — issue #615

- Issue: https://github.com/waigore/footballsim/issues/615
- PRs: #626 (merged; schema, records and lifecycle), #635 (merged; season-settle collapse)
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools)

## Expected

- The save holds `market_war`, `market_bid`, `market_war_event` and
  `market_war_block`, with `war_id` on `deal` and `market_news`; an open war
  restores from disk.
- Open, join, raise, withdraw, resolve, collapse and block run without UI, and
  one live war per player holds under a second `open` (it joins instead).
- `MarketWars.committed()` reports promised fees; a winner's deal goes through
  the existing commit transaction with `war_id` recorded.
- The schema arrives once (`db_version` 21) and the season settle collapses any
  war still open.

## Proof

### The settle cleanup, from the code and the suite

```text
$ gd-tools test tests/test_market_wars.gd --timeout 300
14 passed, 0 failed, 0 skipped
  test_the_season_settle_collapses_every_open_war
```

The test opens a war, marks every fixture played, calls `SeasonSettle.apply`,
and asserts the war state is `collapsed`, that the collapse event carries
`season_end`, and that `SELECT COUNT(*) FROM market_war WHERE state = 'open'`
is zero.

### Schema and lifecycle (merged in #626, re-checked here)

```text
$ python3 - <<'PY'
source = open("scripts/data/league_save_schema.gd").read()
for table in ["market_war ", "market_bid ", "market_war_event ", "market_war_block "]:
    print(table.strip(), "CREATE TABLE IF NOT EXISTS " + table in source)
print("live index", "market_war_live_idx" in source)
print("db_version", [l for l in open("scripts/data/league_save.gd") if "SCHEMA_VERSION" in l][0].strip())
PY
market_war True
market_bid True
market_war_event True
market_war_block True
live index True
db_version const SCHEMA_VERSION := 21
```

### Impact selection and lint

```text
$ python tools/select_impacted_tests.py --base origin/main --check-complete
impact map complete (447 paths)
$ python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)
```

## Notes

#626 shipped the record set, the lifecycle, the one-live-war index, `committed()`
and the winner's commit path, with the UI and the `war` verb in L4/L5. Its body
promised a season-settle cleanup but no caller existed; #635 adds
`MarketWars.collapse_open` and the `SeasonSettle.apply` hook, so no war survives
into the next season. The wiki [Transfers](transfers) page and
[DR-20261129-05](dr-20261129-05) record the rule.
