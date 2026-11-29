# Evidence — issue #588

- Issue: https://github.com/waigore/footballsim/issues/588
- PRs: #621, #623, #624 (merged)
- Platform(s) exercised: Linux headless (Godot 4.7.2)

## Expected

- `PRAGMA table_info(amort_schedule)` shows seven columns and the primary key
  `(deal_id, season_index)`.
- `market_sim amort --fee 10000001 --years 3` prints `3333333 3333333 3333335`,
  sums to the fee and exits 0.
- A £40,000,000 fee over 4 years posts 10,000,000 in each of four seasons; four
  `amortisation` rows sum to the fee.
- A second rollover for the same season posts nothing new.
- `club_finance.cash` is unchanged by every amortisation posting.
- `MarketFFP.measure` counts the slices whose `season_index` is in the window.
- A deal sealed for season 1 while the save is in season 0 posts slice 1 in
  season 1.
- A sale in season 2 posts no slice in season 3 and writes off the remainder
  once; the deal still totals the fee.
- A 3-year loan conversion writes 3 schedule rows.

## Proof

### The isolated walk (`ledger --amort`)

```text
$ tools/market_sim.sh ledger --amort --fee 10000001 --years 3
  slices: 3333333 3333333 3333335 (sum 10000001)
exit 0
```

### The standalone walk

```text
$ tools/market_sim.sh amort --fee 10000001 --years 3 --json
{"disposed":false,"fee":10000001,"isolated":true,
 "loaded":["LeagueSave","LeagueSeason","PLDatabase","MarketAmortisation",
           "MarketCurrency","MarketFinance"],
 "ok":true,"posted":[3333333,3333333,3333335],"rows":3,
 "slices":[3333333,3333333,3333335],"total":10000001,"verb":"amort","years":3}
exit 0
```

### The disposal walk

```text
$ tools/market_sim.sh amort --fee 10000001 --years 3 --dispose 1 --json
{"disposed":true,...,"posted":[3333333,6666668],"ok":true,"total":10000001}
exit 0
```

### The suite

```text
$ gd-tools test tests/test_market_amortisation.gd
13 tests, 13 passed, 0 failed
```

The suite pins the seven-column table, exact division, the non-divisible
remainder, a fee below the term, the rollover re-entry, the cash-invariance, the
measure window, the disposal write-off, the season attribution, the loan
conversion and the commit's single first slice.

## Notes

- Design Record [DR-20261129-04](dr-20261129-04); rules on
  [Finances](finances) and [Transfers](transfers).

## Status

Merged in #621 (core), #623 (`ledger --amort` spelling) and #624 (count/sum pin) on 2026-11-29. Tier-1 checks green:
`market-constraints-lint`, `tests` (31 suites, 4m10s), `e2e-smoke`, and every lint.
