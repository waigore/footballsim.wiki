# Evidence — issue #445

- Issue: https://github.com/waigore/footballsim/issues/445
- Platform(s) exercised: macOS desktop (1600x900) and a handset pose
  (913x411 design units at 2x, touch on); headless for the suites and the
  isolated run.

## Expected

Transfer market L6 — loans with options and obligations:

- a loan is a **temporary registration**: `player.club_id` moves to the loanee
  while the parent keeps the contract, and the return restores both;
- the two wage shares sum exactly to the weekly wage;
- a 7th loan in, a 7th out and a 3rd from one club are each refused with a
  reason code (6/6/2, data-driven);
- each obligation trigger (`appearances_n`, `club_promoted`, `league_position`,
  `season_end`) fires and converts through the permanent path;
- an obligation commits even when the loanee's cash goes negative;
- the loan ends on its end date or after the loanee's last fixture, writes
  history and re-homes absence;
- `market_sim loan` splits, triggers and returns with no AI or news module.

## Proof

### The player page

| desktop | phone |
|---------|-------|
| ![desktop](images/issue-445-loan-desktop-1600.png) | ![phone](images/issue-445-loan-phone-2x.png) |

The LOAN block reads parent, loanee, wage split, end date, buy term and trigger.

### Isolated run — split and return

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- loan --trigger none
proposed loan:3b026c18-…:2026-08-20:1: ENG-ARS1 -> ENG-AVL1
sealed: active; split 53490 / 53490
obligations fired: 0
returned: returned
market_sim loan: {"fired":0,"loan":"loan:3b026c18-…","ok":true,"returned":"returned",
"split_ok":true,"state":"returned","wage":106980,"wage_loanee":53490,"wage_parent":53490}
```

### Isolated run — an appearance obligation converts

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- loan --trigger appearances_n=10
obligations fired: 1
market_sim loan: {"fired":1,"loan":"loan:3b026c18-…","ok":true,"returned":"","split_ok":true,
"state":"converted","wage":106980,"wage_loanee":53490,"wage_parent":53490}
```

### Suites

`tests/test_market_loans.gd` (14 tests) pins the temporary registration, the
split, the three caps, the four triggers, the negative-cash obligation, the
return with history, the rollover return, the player page and the verb.
