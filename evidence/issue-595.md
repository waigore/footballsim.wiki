# Evidence — issue #595

- Issue: https://github.com/waigore/footballsim/issues/595 (#586 container)
- Platform(s) exercised: Linux headless (Godot 4.7.2, gd-tools, `market_sim` CLI)

## Expected

- `data/market_constraints.json` lists `C-PRIZE-01/02` with `tiers: ["A","B","C"]`
  and no `deferred`; `--check --print-summary` reports zero deferred IDs.
- The oracle's deferred set is empty and both prize IDs have a family.
- `market_sim constraints --plant missing_prize` exits 1 and prints
  `C-PRIZE-01`; `--plant tv_twin` exits 1 and prints `C-PRIZE-02`.
- A domestic league season posts exactly one `prize` row per club per
  competition, `counterparty` matches `<COMP>:<place>`, and no `commercial`
  `tv:%` row exists for that season.
- The Tier B fuzz records one cup settle and one UEFA league-phase win.
- The Alloy model declares `C_PRIZE_01` / `C_PRIZE_02`; `broken/tv_twin.als`
  yields a counterexample.

## Proof

### Registry and tier drift gate

```text
$ python tools/check_market_constraints.py --check --alloy tools/formal/market/model.als --print-summary
31 predicates, 31 with tiers, 0 deferred
```

The oracle's `DEFERRED` set is empty; `MarketConstraints.checked_ids()` names 31.

### Tier A plants

```text
$ tools/market_sim.sh constraints --plant missing_prize
constraints: planted missing_prize -> C-PRIZE-01 caught
market_sim constraints: ok=true isolated=true
{"after":[{"detail":"PL paid 19 of its 20 places","id":"C-PRIZE-01"}],...,"deferred":0,"expected":"C-PRIZE-01","ok":true,...}
```

```text
$ tools/market_sim.sh constraints --plant tv_twin
constraints: planted tv_twin -> C-PRIZE-02 caught
market_sim constraints: ok=true isolated=true
{"after":[{"detail":"PL still posts 1 competition TV twin lines","id":"C-PRIZE-02"}],...,"deferred":0,"expected":"C-PRIZE-02","ok":true,...}
```

### Tier B fuzz

```text
$ tools/market_sim.sh fuzz --seed 7 --json
covered: arrears_completeness, arrears_refuse, block, clearance_fail, clearance_pass,
         cup_settle, force, month_tick, obligation, uefa_win, wage_budget,
         wage_override, window_edge
breaches: []
```

Both `cup_settle` and `uefa_win` appear in the transcript each run.

### Suites

```text
$ gd-tools test tests/test_market_constraints.gd
[OK] All 24 test(s) passed.

$ gd-tools test tests/test_market_fuzz.gd
[OK] All 4 test(s) passed.
```

`tests/test_market_constraints.gd` covers the clean paid league scanning green,
the doubled crown reported as `C-PRIZE-02`, a `tv:PL` twin reported as
`C-PRIZE-02`, both plants caught and deterministic, and the registry matching the
oracle at 31 tiered / 0 deferred.

## Notes

- `ConstraintPrize` runs on the `world` scope; the settlements already post the
  lines, so the family reads the ledger rather than recomputing money.
- The Alloy pair sits on its own `PrizeBook` signature at `3 Club, 3 PrizeBook,
  3 Int`, so the shared deal universe does not grow.
- `broken/tv_twin.als` is added to the tier-2 Alloy job; it must yield a
  counterexample for `C-PRIZE-02`.
