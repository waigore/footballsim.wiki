# Evidence — issue #33

- Issue: https://github.com/waigore/footballsim/issues/33
- PRs: [#53](https://github.com/waigore/footballsim/pull/53) (perf pass), [#57](https://github.com/waigore/footballsim/pull/57) (sampling-aware band), [#68](https://github.com/waigore/footballsim/pull/68) (sharded census), [#70](https://github.com/waigore/footballsim/pull/70) (120 s budget)
- Record: [DR-20261124-02](dr-20261124-02)
- Platform(s) exercised: GitHub Actions 4-vCPU `ubuntu-latest` runners, Godot 4.7.2 headless

## Expected

Both anchors pass the tier-2 dispersion gate, every full match stays inside the wall-clock
budget, and the existing match/finishing/laws suites stay green.

## Proof

### The gate never produced a verdict before this work

Every scheduled tier-2 run failed on the census step with a 40-minute timeout — two suites of 32
matches each inside one step — so no number was ever printed (runs 45252679254, 45354943321). The
census now runs as 8 shard jobs plus an assert, and the assert prints the pooled numbers.

### The gate (pooled fixed grid, n = 32) — green

https://github.com/waigore/footballsim/actions/runs/45383894123

```text
CENSUS mci_bur n=32  goals 3.56-0.75 (λ 3.67-0.58)  var 2.58-0.52 (band 63%/77%, gap 30%/11%)  xG 2.92-0.75  slowest 80123 ms
CENSUS mci_mci n=32  goals 2.00-2.00 (λ 1.58-1.38)  var 1.87-2.19 (band 67%/68%, gap 19%/58%)  xG 1.76-1.97  slowest 79421 ms
```

Slowest full match 80.1 s against the 120 s budget (measured range 40–80 s on these runners), and
the match/finishing/laws suites are green on the same tree.

### Big-n census (n = 96) — where the engine still disagrees

`census.yml` dispatched with `n = 96` (24 matches per shard, same seeds):
https://github.com/waigore/footballsim/actions/runs/45385942350 — all 8 shards passed, the assert
failed on one cell.

```text
CENSUS mci_bur n=96  goals 3.43-0.77 (λ 3.67-0.58)  var 3.72-0.75 (band 40%/49%, gap 1%/29%)  xG 2.88-0.77  slowest 80050 ms
CENSUS mci_mci n=96  goals 2.02-1.84 (λ 1.58-1.38)  var 1.52-2.01 (band 43%/43%, gap 4%/45%)  xG 1.93-1.72  slowest 79666 ms
```

### What the numbers say

- **Dispersion is near Poisson; the level is not.** var/mean at n = 96 runs 0.75–1.08, so the goal
  counts are close to Poisson-shaped. The failing cell (MCI v MCI away) fails on level: mean 1.84
  v λ 1.38 (+33%), which carries the variance gap with it.
- **Even-strength totals are ~30% high** (3.86 v 2.96) while the rating-gap total is right
  (4.20 v 4.25) — stable across censuses (n = 40 read +25% / +32%).
- **The strength gradient is too flat.** Model separates the anchors 1.44×, engine 1.09×.
  `MatchEngine.expected_goals` is positional only (distance, angle, aim), so defensive quality
  moves *where* chances happen, not how good a chance is.

This is why the retune was not attempted blindly against n = 32 readings: those readings move by
tens of points run to run (n = 40 read Δ var −22% / +26% and +38% / +40%; n = 32 read −30% / −10%
and +19% / +58%), which is the same size as the effect being chased.

## Notes

Gate half of #33 is done and verified on CI. The engine calibration (re-level even strength, then
steepen how chance quality tracks the ratings) is still open, with the sharded census as its
feedback loop: one `census.yml` dispatch at n = 96 costs ~33 runner-minutes and gives a ±43% band.
Means and xG stay ungated per [DR-20261123-02](dr-20261123-02); the level gap is recorded on
[poisson-model](poisson-model).
