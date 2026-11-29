# Evidence — issue #596

- Issue: https://github.com/waigore/footballsim/issues/596
- PRs: merged — [#651](https://github.com/waigore/footballsim/pull/651), [#657](https://github.com/waigore/footballsim/pull/657)
- Platform(s) exercised: macOS arm64 / Linux, headless Godot 4.7.2; Alloy 6.2.0 on CI tier 2

## Expected

`C-ARREARS-01/02` leave the deferred table and are checked across Tier A, B and C,
and `C-CASH-01` / `C-FORCE-02` are revised to match the arrears rule that shipped
in #599. The completeness top-up stays legal; a force stamp still overrides.

## Proof

### Registry

```text
$ python tools/check_market_constraints.py --check --print-summary
31 predicates, 29 with tiers, 2 deferred
```

No C-ARREARS ID is deferred. `C-CASH-01` reads: force, obligation and the wage
drain may go negative and surface as arrears at the next month tick.
`C-FORCE-02` names the arrears row (normal refuse, obligation refuse, force skip
plus an `arrears_override` stamp). Neither adds a `club_finance` column.

### Tier A — plants the oracle catches

```text
$ market_sim constraints --plant silent_red_cash
constraints: planted silent_red_cash -> C-ARREARS-01 caught
  detail: ENG-ARS1 holds -1860106 and reads in arrears false

$ market_sim constraints --plant arrears_admit_allowed
constraints: planted arrears_admit_allowed -> C-ARREARS-02 caught
  detail: ENG-ARS1 admitted an incoming registration in arrears
```

### Tier A — the live rule and its exemptions

`tests/test_market_arrears.gd` (shipped in #599) already pins:

```text
after a month tick that leaves a club negative: in_arrears = 1; every cash >= 0 club stays 0
a later tick restores cash >= 0: the flag clears
MarketRegistrationGate.admit -> code arrears while the flag is set, ok after it clears
completeness top-up fills the XI while in arrears (can_afford(0) bypassed)
an obligation conversion while in arrears is refused; under force it commits with
  exactly one deal_event reason = arrears_override
```

### Tier B — the seeded fuzz drives a red club

```text
$ tools/market_sim.sh fuzz --seed 7 --clubs 8 --days 30 --deals 40
fuzz: covered arrears_completeness, arrears_refuse, block, clearance_fail,
  clearance_pass, force, month_tick, obligation, wage_budget, wage_override, window_edge
fuzz: ok, 0 breaches (358 ms)
```

Both the refusal and the completeness exemption must appear, or the run fails.

### Tier C — Alloy declares the pair and catches a dropped flag fact

```text
$ python tools/check_market_constraints.py --check --alloy tools/formal/market/model.als
31 predicates, 29 with tiers, 2 deferred      (exit 0)

$ python tools/check_alloy.py --model tools/formal/market/model.als \
    --broken ... --broken arrears_ignored=tools/formal/market/broken/arrears_ignored.als
alloy: model.als clean and satisfiable; 5 broken variant(s) caught
```

`broken/arrears_ignored.als` removes the fact tying the flag to the cash; it must
(and does) yield a counterexample. The completeness exemption is modelled as
legal, so it produces no counterexample.

## Notes

- No player-facing change: arrears shipped in #599; this issue owns proof.
- `git diff --stat` over the two PRs shows no `club_finance` column and no FINANCES row.
- Wiki: `Market-constraints` carries C-ARREARS-* at `A B C` and the revised
  C-CASH-01 / C-FORCE-02 wording.
