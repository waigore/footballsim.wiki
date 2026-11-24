# Evidence — issue #33

- Issue: https://github.com/waigore/footballsim/issues/33
- PRs: [#53](https://github.com/waigore/footballsim/pull/53) (perf pass), [#57](https://github.com/waigore/footballsim/pull/57) (sampling-aware band), [#68](https://github.com/waigore/footballsim/pull/68) (sharded census), [#70](https://github.com/waigore/footballsim/pull/70) (120 s budget), [#111](https://github.com/waigore/footballsim/pull/111) (finishing calibration)
- Records: [DR-20261124-02](dr-20261124-02) (gate), [DR-20261124-08](dr-20261124-08) (calibration)
- Platform(s) exercised: GitHub Actions 4-vCPU `ubuntu-latest` runners (Godot 4.7.2 headless); the same fixed grid replay locally on macOS arm64 (Godot 4.7.2)

## Expected

Both anchors pass the tier-2 dispersion gate, every full match stays inside the wall-clock
budget, and the existing match/finishing/laws suites stay green — with the engine's goal level
and strength gradient agreeing with the model, not just the dispersion.

## Proof

### The gate (pooled fixed grid, n = 32) — green

https://github.com/waigore/footballsim/actions/runs/45441515499 (on `main` after #111)

```text
CENSUS mci_ips n=32  goals 3.84-0.56 (λ 3.34-0.71)  var 3.36-0.58 (band 63%/75%, gap 1%/19%)  xG 3.56-0.50  slowest 79869 ms
CENSUS mci_mci n=32  goals 1.91-1.50 (λ 1.56-1.37)  var 1.57-0.90 (band 67%/68%, gap 1%/34%)  xG 1.64-1.30  slowest 79551 ms
```

Slowest full match 79.9 s against the 120 s budget.

### Big-n census (n = 96) — green on the current anchor too

https://github.com/waigore/footballsim/actions/runs/45444183029 (on `main` after #111, 2026-27 squads)

```text
CENSUS mci_ips n=96  goals 3.70-0.55 (λ 3.34-0.71)  var 3.08-0.48 (band 40%/47%, gap 8%/32%)  xG 3.62-0.43  slowest 79402 ms
CENSUS mci_mci n=96  goals 1.70-1.47 (λ 1.56-1.37)  var 1.64-1.22 (band 43%/43%, gap 5%/11%)  xG 1.53-1.36  slowest 80711 ms
```

The same grid on the previous rating-gap anchor (run
[45434476455](https://github.com/waigore/footballsim/actions/runs/45434476455), dispatched before the
2026-27 seed moved it, [DR-20261124-05](dr-20261124-05)):

```text
CENSUS mci_bur n=96  goals 3.45-0.55 (λ 3.67-0.58)  var 3.34-0.54 (band 40%/49%, gap 9%/6%)  xG 3.57-0.34  slowest 80078 ms
CENSUS mci_mci n=96  goals 1.70-1.49 (λ 1.58-1.38)  var 1.64-1.28 (band 43%/43%, gap 4%/7%)  xG 1.54-1.36  slowest 80617 ms
```

### What changed

Before the calibration (same n = 96 machinery, merged `main`):

```text
CENSUS mci_bur n=96  goals 3.43-0.77 (λ 3.67-0.58)  var 3.72-0.75 (band 40%/49%, gap 1%/29%)  xG 2.88-0.77
CENSUS mci_mci n=96  goals 2.02-1.84 (λ 1.58-1.38)  var 1.52-2.01 (band 43%/43%, gap 4%/45%)  xG 1.93-1.72
```

- **Even-strength level +30% → +8%.** 3.86 goals v λ 2.96 became 3.17 v 2.96 on `main`; the away
  cell that failed on a 33%-high mean now reads 1.47 v 1.37.
- **The gradient steepened.** The engine separates the anchors 1.09× before and 1.26× after
  (model 1.44×) — chance quality now tracks the ratings instead of only the position, which is
  what moves the flat per-shot model out of the way.
- **Goals track xG.** The xG column read 15–30% below the goals before (the finishing roll and
  the line save were separate dice); now the two agree to within a few percent, so the level is
  readable from either.
- **Dispersion stayed Poisson-shaped**: var/mean 0.86–0.98 on the big-n grid, so the gate is
  measuring the chance model rather than a save roll.

### Suites

`gd-tools test` on the calibration tree: 372 tests, 0 failures, including finishing, Poisson,
laws, contact, restart and manager suites. `python tools/lint_arch.py` OK, with the duel code
split into `match_engine_duels.gd` rather than adding a size-allowlist entry.

## Notes

The calibration is [DR-20261124-08](dr-20261124-08): positional xG × the side's share of the
model's own rating exponent × a venue premium, and one dice per chance. The agreement table on
[poisson-model](poisson-model) carries the current numbers. Means stay ungated per
[DR-20261124-02](dr-20261124-02); the big-n census is the level evidence.
