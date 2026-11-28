# Evidence — issue #442

- Issue: https://github.com/waigore/footballsim/issues/442
- PRs: (this PR)
- Platform(s) exercised: Linux desktop (xvfb, 1600x900) and a handset pose
  (913x411 design units at 2x, touch on); headless for the isolated run and the
  suites.

## Expected

Transfer market L3 — club finances and the ledger:

- one pound base unit, stored as integers, with a global GBP/EUR/USD display at
  fixed rates and no live FX; the setting never changes a stored amount or a
  rule;
- `club_finance` carries cash, reputation, `revenue_base`, `wage_budget` and
  `updated_on`; `club_ledger` carries a season, a date, a kind, a signed amount,
  a counterparty and the player or deal it belongs to;
- gate per home fixture (written on the market tick from the fixtures played
  since the last one), commercial monthly, prize and TV at season end, plus
  fee, wage, agent and amortisation lines;
- amortisation is fee ÷ contract years on the buyer's books and is not a cash
  movement;
- every club opens solvent, inside 55% of revenue and with FFP headroom at or
  above zero;
- the club page reads cash, wage bill, FFP headroom and the ledger tail;
- `market_sim ledger` runs the money path headless.

## Proof

### Screenshots

The club page's FINANCES block on desktop: cash, the wage bill against its
budget, FFP headroom, reputation, and the ledger tail as it was written.

![club finances on desktop](images/market-20261128-finances-1600.png)

The same block in the handset pose — the same five lines and the same ledger
rows, folded into the narrow sheet with no clipping.

![club finances on a phone](images/market-20261128-finances-phone-1826.png)

### Isolated run

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- ledger --currency EUR
ledger: ENG-BOU1 opens on 2026-08-15 with 20 finance rows
won: cash £97.9M, wage bill £17.2M, budget £17.9M, ffp £15.3M
amortisation £10.0M a season; prize paid to 20 clubs; 522 ledger rows
  2026-08-15  AMORTISATION   £10,000,000
  2026-08-15  PRIZE          £108,000,000
  2026-08-15  COMMERCIAL     £54,000,000
  2027-08-10  WAGE           -£1,429,307
market_sim ledger: {"amortisation":10000000,"cash":255713825,"currency":"GBP",
"kinds":["amortisation","commercial","gate","prize","wage"],"ok":true,
"prize_clubs":20,"rows":522}
```

The same run with `--currency EUR` prints euros through `MarketCurrency` and
stores the identical pound integers.

### Suites

`gd-tools test tests/test_market_finance.gd` — the opening envelope for all
twenty Premier League clubs (cash at or above zero, wage bill at or under 55%
of the anchor, FFP headroom at or above zero), every ledger kind, the fee's cash
movement, the 40m-over-four-years amortisation and its FFP bite, a home
fixture's gate on the tick and not twice, a month's commercial and wage lines,
the prize curve by place
with season one's index, the currency display and conversion, the setting
leaving stored amounts alone, and the club page block.

```text
[OK] All 9 test(s) passed.
```

## Notes

- What L3 lands: `club_finance`, `club_ledger`, the bootstrap envelope, gate
  and month revenue stubs, the prize/TV curve at rollover, amortisation,
  the currency display and the club page block. Deals still cannot move money;
  the deal engine (#444) is the next level and will call `MarketFinance.post`
  on `signed`.
- FFP here is the headroom measure (`revenue − wages − amortisation`) the commit
  check will read; the rolling three-year rules, embargo and points deduction are
  [#449](https://github.com/waigore/footballsim/issues/449).
- Opening balances are written by the save's own bootstrap, in the same step
  that writes the contracts, so a new save is funded from its first fixture; the
  shipped seed itself stays untouched.
