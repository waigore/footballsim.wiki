# Evidence — issue #574

- Issue: https://github.com/waigore/footballsim/issues/574
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

Three club-money rules are named, gated by the world and proved at tiers A/B/C:

- **Prize by competition** (#597): a domestic league pays its place curve at
  season end; a cup and supercup pay a round pot the day the round settles plus a
  champion share; UEFA pays a league-phase place curve at phase end, a win bonus
  per league-phase win and a pot per knockout round — each payment one
  `kind=prize` line, no competition TV twin.
- **Wage budget** (#598): the printed `wage_budget` is a hard signing ceiling;
  over-budget agree/seal refuse with `wage_budget`; force signs and stamps.
- **IN ARREARS** (#599): after a month tick, red cash reads IN ARREARS, an
  incoming registration is refused `arrears`, completeness and force are exempt,
  and a black tick clears it.

## Proof

### Every rule is merged

| Sub-issue | Fix PR | Registry predicates |
|-----------|--------|---------------------|
| #597 prize by competition | #639 | C-PRIZE-01/02 |
| #598 wage-budget hard gate | #628 | C-WAGE-01/02 |
| #599 IN ARREARS | #634 | C-ARREARS-01/02 |

### Every predicate is checked at A, B and C

```text
$ python tools/check_market_constraints.py --check --alloy tools/formal/market/model.als --print-summary
39 predicates, 39 with tiers, 0 deferred
```

```text
$ tools/market_sim.sh constraints --plant missing_prize   -> C-PRIZE-01 caught
$ tools/market_sim.sh constraints --plant tv_twin         -> C-PRIZE-02 caught
$ tools/market_sim.sh constraints --plant wage_over_budget -> C-WAGE-01 caught
$ tools/market_sim.sh constraints --plant silent_red_cash  -> C-ARREARS-01 caught
```

### Isolated runs

```text
$ tools/market_sim.sh prize
  PL:1  1 line(s)  £120,000,000
  ... duplicate crowns 0; competition TV twin lines 0
market_sim prize: ok=true isolated=true

$ tools/market_sim.sh deal --wage
{"ok": true, "refused": "wage_budget", "forced": "signed", "override": true}

$ tools/market_sim.sh ledger --arrears
  2026-08-15: cash £97,872,413, in arrears false
  2026-08-15: cash -£347,549, in arrears true
  2026-08-15: cash £9,653,451, in arrears false
```

### Wiki

Finances (prize shapes, wage ceiling, arrears), Transfers (validator order,
force rows, reason codes), Market AI, Domestic cups and supercups, UEFA club
competitions, Season (podium money), Market constraints (C-PRIZE/C-WAGE/C-ARREARS
tiered). Records DR-20261129-06 (wage), -07 (arrears), -08 (prize),
-11 (prize proof).

## Notes

- No open sub-issue remains; each fix and proof PR is merged on `main`.
- The rules read the ledger and the save; the player sees the club page's
  FINANCES block (WAGE BUDGET, IN ARREARS), the podium's prize money and the
  reason codes on a refused deal.
