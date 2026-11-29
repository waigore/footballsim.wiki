# Evidence — issue #589

- Issue: https://github.com/waigore/footballsim/issues/589
- PRs: #627 (merged)
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

- The `signed` state and its event commit inside one `BEGIN`…`COMMIT`, with the
  money, contract and registration; news follows the commit.
- `deal --inject pre_signed` and `deal --inject fault` roll back the crash
  windows: `state: agreed`, unchanged cash, ledger count and contract.
- A failed registration write rolls the whole commit back.
- A second seal is a duplicate that moves nothing.
- `arch-lint` fails when a third module moves `club_finance.cash`.

## Proof

### Commit order, from the source

```text
$ python3 - <<'PY'
source = open("scripts/sim/market/market_deal_commit.gd").read()
order = ["BEGIN TRANSACTION;", "write_state(deal_id, MarketDealRecords.SIGNED",
         "event(deal_id, date, MarketDealRecords.SIGNED", "COMMIT;", "MarketNews.on_state"]
print([source.find(token) for token in order])
print("BEGIN", source.count("BEGIN TRANSACTION;"), "COMMIT", source.count("COMMIT;"))
PY
[385, 1257, 1398, 1532, 1543]
BEGIN 1 COMMIT 1
```

Same source-order check runs in `tests/test_market_deals.gd`
(`test_the_signed_write_sits_inside_one_transaction`).

### Deal suite

```text
$ gd-tools test --timeout 300 tests/test_market_deals.gd
23 passed, 0 failed, 0 skipped
[OK] All 23 test(s) passed.
```

Covers success, `pre_signed`, `contract`, a forced registration write failure
(`MarketRegistrationGate.force_write_failure`), a double seal, and the source
order above.

### The two crash windows from the CLI

```text
$ tools/market_sim.sh deal --inject pre_signed
signed: agreed; cash £0; registration registered
{"ok":false,"reason":"injected","rolled_back":true,"state":"agreed"}
exit 1

$ tools/market_sim.sh deal --inject fault
{"ok":false,"reason":"injected","rolled_back":true,"state":"agreed"}
exit 1

$ tools/market_sim.sh deal --json
{"cash":105134606,"deal":"deal:3b026c18-…:2026-08-20:1","fee":5000000,
 "registration":"registered","state":"signed","window_id":"2026-27-summer"}
exit 0
```

The rollback assertions on cash, ledger count, contract, registration and
`signed_on` are in `test_an_injected_pre_signed_fault_closes_the_crash_window`.

### A failed registration write rolls the commit back

```text
$ gd-tools test --timeout 300 tests/test_market_deals.gd
test_a_registration_write_failure_rolls_back_the_whole_commit  passed
```

The test sets `MarketRegistrationGate.force_write_failure`; the commit returns
`reason: registration`, leaves `state: agreed`, no cash, no contract, no
registration row, no `signed` event and no news row.

### One cash writer in `arch-lint`

```text
$ python tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
exit 0

$ cat scripts/sim/market/tmp_cash_probe.gd
    return PLDatabase.execute("UPDATE club_finance SET cash = cash + 1 WHERE club_id = ?;", …)

$ python tools/lint_arch.py
  scripts/sim/market/tmp_cash_probe.gd:6: RUB-P3-07 club_finance.cash moves outside
  scripts/sim/market/market_finance.gd, scripts/sim/market/market_finance_flows.gd
exit 1
```

### Neighbouring suites

```text
$ gd-tools test tests/test_market_registration.gd   → 16 passed
$ gd-tools test tests/test_market_news.gd           →  9 passed
$ gd-tools test tests/test_market_clearance.gd      → 10 passed
```

## Notes

- Wiki: `transfers.md` commit-order paragraph now says every write in the
  transaction is checked and a failed contract or registration write rolls the
  whole commit back.
- `data/market_constraints.json` is unchanged; C-MONEY-02, C-MONEY-03,
  C-DEAL-02 and C-REG-01 are now true of the code.
- No UI change; desktop and mobile are unaffected beyond the sim.
