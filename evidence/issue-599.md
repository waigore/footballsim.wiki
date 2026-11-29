# Evidence — issue #599

- Issue: https://github.com/waigore/footballsim/issues/599 (#574 container)
- PR: #634
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

- The month tick writes `club_finance.in_arrears` from the cash its lines posted:
  1 when `cash < 0`, 0 when `cash >= 0`.
- `MarketRegistrationGate.admit` returns code `arrears` for an incoming
  registration while the flag is set, ahead of the FFP embargo, and `ok` on the
  first tick after cash returns to zero or above.
- A move into a red club fails `arrears` without moving money; god's force signs
  it and leaves `god = force` plus exactly one `deal_event` row with reason
  `arrears_override`, and a forced obligation conversion through
  `MarketLoans.buy` reads back `CONVERTED` with the same single stamp.
- A completeness top-up still fills the XI to eleven; renewals still complete;
  no points deduction is booked.
- The club page reads IN ARREARS with the shortfall, and
  `market_sim ledger --arrears` walks clear → arrears → clear.

## Proof

### Isolated walk

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- ledger --arrears
ledger --arrears: ENG-BOU1 opens on 2026-08-15 with 97872413
  2026-08-15: cash £97,872,413, in arrears false
  2026-08-15: cash -£347,549, in arrears true
  2026-08-15: cash £9,653,451, in arrears false
```

Exit 0: every printed flag agrees with `cash < 0`, and the club clears on the
first tick back in the black.

### Suite

```text
$ gd-tools test tests/test_market_arrears.gd
[OK] All 9 test(s) passed.
```

`tests/test_market_arrears.gd` covers: the flag set and cleared by the tick (and
every solvent club reading clear), the gate refusal and its recovery, the deal
refusal with no ledger or cash movement (the buyer is put back in the black
without a tick, so `arrears` is the code that refuses), the forced signing with
exactly one `arrears_override` and none on a second seal, the obligation refusal
and the conversion forced through `MarketLoans.buy`, the completeness top-up
while red, the renewal while red, no `season_penalty` row, and the walk above.

### Patch coverage

```text
$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
TOTAL 48 tracked, 44 covered, 4 missed (92%)
Patch coverage gate: PASS (92% vs 80% required)
```

The four missed lines are the misanswer paths of the month tick and the loan
conversion guard; the rule itself and every refusal are covered.
