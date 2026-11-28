# Evidence — issue #449

- Issue: https://github.com/waigore/footballsim/issues/449
- PR: https://github.com/waigore/footballsim/pull/563 (merged)
- Platforms exercised: desktop 1600x900 and phone pose 913x411 (touch layout),
  both captured in-engine by `tools/ffp_shots.gd`
- Wiki SoT: [Finances](finances) · [Transfers](transfers)
- Design Record: [DR-20261128-41](dr-20261128-41)

## Expected

A domestic rolling three-year football-earnings rule with an embargo and a
points-deduction sanction. Season one is monitored only; a non-compliant club is
refused an incoming registration; the booked points are applied once at the next
table start; the finance sheet's headroom is the value the commit check uses.

## Proof

### The measure, embargo and deduction in isolation

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- ffp --inject none
ffp: ENG-ARS1 opens season 0 … state monitored
  revenue       523,171,353
  wages         276,232,320
  amortisation   30,000,000
  agent                   0
  measure       216,939,033
  allowed       105,000,000
  headroom      321,939,033
ffp: inject 'none' -> {"ok":true,"season_one_monitored":true,"terms_ok":true}
```

| `--inject` | Outcome |
|-----------|---------|
| `none` | the three terms add up and season one is monitored |
| `embargo` | a non-compliant club is refused an incoming registration with `ffp` |
| `deduction` | the booked points are applied once at the next table start |

### Tests

```text
$ gd-tools test tests/test_market_ffp.gd
[OK] All 10 test(s) passed.
```

Covers each term on its own, season-one monitoring, the embargo, the apply-once
deduction, the sheet/commit headroom parity and force logging `ffp_override`,
the domestic-only threshold, the month tick, and the sandbox verb.

### Screenshots

The FINANCES block's rolling headroom, matching the commit check:

![ffp desktop](images/issue-449-ffp-desktop.png)

Phone pose:

![ffp phone](images/issue-449-ffp-phone.png)

## Notes

- `MarketFinance.ffp_headroom` is `MarketFFP.headroom`, so the sheet and the
  commit check cannot drift.
- The deduction is booked for the following season and applied once at its table
  start; every recompute keeps it.
- A god force skips consent, cash and FFP (logged `ffp_override`) but not the
  window or the list.
