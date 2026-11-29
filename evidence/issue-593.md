# Evidence — issue #593

- Issue: https://github.com/waigore/footballsim/issues/593
- PRs: merged — [#651](https://github.com/waigore/footballsim/pull/651), [#657](https://github.com/waigore/footballsim/pull/657)
- Platform(s) exercised: macOS arm64 / Linux, headless Godot 4.7.2; Alloy 6.2.0 on CI tier 2

## Expected

`C-WAGE-01/02/03` leave the deferred table and are checked across Tier A, B and C,
while #598 keeps ownership of the wage rule itself. The oracle proves the real
gate, the fuzz records a refusal and a forced override, and the Alloy model
declares the three predicates with a broken variant that still finds a
counterexample.

## Proof

### Registry

```text
$ python tools/check_market_constraints.py --check --print-summary
31 predicates, 29 with tiers, 2 deferred
```

Only `C-PRIZE-01/02` remain deferred (they wait on #597). No C-WAGE ID is deferred.

### Tier A — plants the oracle catches

```text
$ market_sim constraints --plant wage_over_budget
constraints: planted wage_over_budget -> C-WAGE-01 caught

$ market_sim constraints --plant wage_override_missing_stamp
constraints: planted wage_override_missing_stamp -> C-WAGE-02 caught

$ market_sim constraints --plant wage_short_line
constraints: planted wage_short_line -> C-WAGE-03 caught
```

Clean scans stay green in every scope:

```text
world  ok True checked 29 deferred 2 breaches 0
month  ok True checked 29 deferred 2 breaches 0
boot   ok True checked 29 deferred 2 breaches 0
```

### Tier A — an over-budget refusal moves no cash

`tests/test_market_deals.gd` (already on `main` from #598) pins it:

```text
agreed.state = failed, agreed.reason = wage_budget
buyer cash unchanged; ledger line count unchanged; the player stays at the seller
```

Forced over-budget signing:

```text
god = force on the deal row
deal_event with reason wage_budget_override counted = 1
```

### Tier B — the seeded fuzz covers both wage cases

```text
$ tools/market_sim.sh fuzz --seed 7 --clubs 8 --days 30 --deals 40
fuzz: covered arrears_completeness, arrears_refuse, block, clearance_fail,
  clearance_pass, force, month_tick, obligation, wage_budget, wage_override, window_edge
fuzz: ok, 0 breaches (358 ms)
```

`tools/check_market_fuzz.py` proves determinism, mode parity, replay and the budget:

```text
fuzz: deterministic, modes agree, plant replays at step 1, bench 377 ms
```

### Tier C — Alloy declares the predicates and catches a dropped ceiling

```text
$ python tools/check_market_constraints.py --check --alloy tools/formal/market/model.als
31 predicates, 29 with tiers, 2 deferred      (exit 0)

$ python tools/check_alloy.py --model tools/formal/market/model.als \
    --broken ... --broken wage_skipped=tools/formal/market/broken/wage_skipped.als
alloy: model.als clean and satisfiable; 5 broken variant(s) caught
```

`broken/wage_skipped.als` removes the ceiling fact; it must (and does) yield a
counterexample, so the negative proof is not weaker than the code.

## Notes

- No player-facing change: the wage rule shipped in #598; this issue owns proof.
- The model's wage facts run as standalone `check`s at `3 WageBook, 4 Int` so the
  existing deal commands keep the universe they were proved at.
- Wiki: `Market-constraints` carries the C-WAGE tier ownership `A B C` and the
  revised C-CASH-01 / C-FORCE-02 wording.
