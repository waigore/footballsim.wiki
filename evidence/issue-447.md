# Evidence — issue #447

- Issue: https://github.com/waigore/footballsim/issues/447
- Platform(s) exercised: macOS desktop and a handset pose (the player page's
  TRANSFER block shows `CLEARANCE` with its `CLEARS` date); headless for the
  suites and the isolated run.

## Expected

Transfer market L8 — international clearance:

- a move between associations pends in `clearance_pending` for 1–5 days; the
  registration row reads `pending` and becomes `registered` on clearance;
- a move inside one association never enters clearance;
- a failed clearance leaves every balance unchanged and writes no registration;
- clearance that outlives the buying association's window fails the deal;
- the same deal key yields the same clearance length and outcome;
- `market_sim clearance` pends, clears and fails with only the clearance module;
- the inspector shows clearance as a state with a date.

## Proof

### Isolated run — a cross-association move pends then signs

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- clearance
agreed: clearance_pending, clears on 2026-08-25
outcome: signed ()
market_sim clearance: {"agreed":"clearance_pending","clearance_days":5,
"clears_on":"2026-08-25","deal":"deal:3b026c18-…","ok":true,"outcome":"signed","reason":""}
```

### Isolated run — an injected failure writes no money

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- clearance --inject clearance
agreed: clearance_pending, clears on 2026-08-25
outcome: failed (no_clearance)
```

### Isolated run — a window that closes first

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- clearance --inject window
agreed: clearance_pending, clears on 2026-08-25
outcome: failed (window_closed)
```

### Player page (the inspector)

A cross-association move paused for clearance reads `STATE CLEARANCE` with a
`CLEARS 2026-08-22` line — the state and the date on the deal's inspector.

![Player page clearance block, desktop](images/market-20261128-inspector-clearance-1600.png)

![Player page clearance block, handset pose](images/market-20261128-inspector-clearance-phone-1826.png)

### Suites

`tests/test_market_clearance.gd` pins the cross-association wait, the domestic
exception, the no-money failure, the window-close failure, the deterministic
length, the pending-then-registered registration, the cleared signing, and the
player page's clearance line — `test_the_player_page_shows_clearance_with_a_date`
reads the TRANSFER block and asserts the `CLEARS` date — plus the verb.
