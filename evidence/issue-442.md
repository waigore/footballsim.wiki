# Evidence — issue #442

- Issue: https://github.com/waigore/footballsim/issues/442
- PRs: https://github.com/waigore/footballsim/pull/505 (L3 code);
  https://github.com/waigore/footballsim/pull/532 (currency switch and gates);
  https://github.com/waigore/footballsim/pull/535 (isolated-run assertion).
- Platform(s) exercised: desktop (1600x900) and a handset pose (913x411 design
  units at 2x, touch on); headless for the isolated run and the suites.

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

### The currency switch

The club page's FINANCES block carries a GBP / EUR / USD door row under the five
facts. GBP is lit by default:

![finances switch on GBP](images/market-20261128-finances-switch-gbp-1600.png)

Pressing USD re-renders the same block and ledger tail in dollars — every symbol
changes, no stored integer does. The same run prints `cash=97525864` in both
poses, so the setting moves the display and nothing else:

![finances switch on USD](images/market-20261128-finances-switch-usd-1600.png)

The nine-hundred-unit handset pose keeps the row on the card, full width, with
the active code lit and every amount legible:

![finances switch on a phone](images/market-20261128-finances-switch-phone-1826.png)

### Suites

`gd-tools test tests/test_market_finance.gd` — the opening envelope for all
twenty Premier League clubs (cash at or above zero, wage bill at or under 55%
of the anchor, FFP headroom at or above zero), every ledger kind, the fee's cash
movement, the 40m-over-four-years amortisation and its FFP bite, a home
fixture's gate on the tick and not twice, a month's commercial and wage lines,
the prize curve by place with season one's index, the currency display and
conversion, the setting leaving stored amounts alone, and the club page block.

The currency switch is asserted rather than described: the club page lays out
three currency doors with GBP lit, the euro door answers its own press, and a
press moves the stored cash and budget by zero while the rendered CASH line
gains the euro symbol. A second case runs one fee through all three settings and
pins the same FFP headroom, the same affordability verdict and the same base
amount after entry and conversion. A third pins reputation at rollover: bounded
1–99 by the purse, recomputed from the archived place, champion above
last place.

The isolated run is asserted too, not only pasted here: the suite loads
`tools/market_sim/ledger.gd`, pins `ok`, every revenue kind plus amortisation, a
prize paid, no deal fee line, and the same stored cash and row count in pounds
and in euros.

```text
[OK] All 16 test(s) passed.
```

## Notes

- What L3 lands: `club_finance`, `club_ledger`, the bootstrap envelope, gate
  and month revenue stubs, the prize/TV curve at rollover, amortisation,
  the currency display and the club page block. The display is switchable from
  the club page's own FINANCES block, so the setting is reachable without a
  console flag. Deals still cannot move money; the deal engine (#444) is the
  next level and will call `MarketFinance.post` on `signed`.
- FFP here is the headroom measure (`revenue − wages − amortisation`) the commit
  check will read; the rolling three-year rules, embargo and points deduction are
  [#449](https://github.com/waigore/footballsim/issues/449).
- Opening balances are written by the save's own bootstrap, in the same step
  that writes the contracts, so a new save is funded from its first fixture; the
  shipped seed itself stays untouched.
