# Evidence — issue #360

- Issue: https://github.com/waigore/footballsim/issues/360
- Sub-issues: [#361](https://github.com/waigore/footballsim/issues/361) (calibrate
  + CI band), [#362](https://github.com/waigore/footballsim/issues/362) (residual
  on-target threat), [#363](https://github.com/waigore/footballsim/issues/363) (wiki)
- PR: [#367](https://github.com/waigore/footballsim/pull/367)
- Design record: [DR-20261127-08](dr-20261127-08)
- Platform(s) exercised: macOS arm64, Godot 4.7.2 headless. The change is in the
  shared sim (`scripts/sim/`); no scene, HUD or platform code was touched, so the
  desktop and mobile builds run the same match engine. The HUD reads the same
  `stats` dictionary it already read.

## Expected

- **Mean goals ≈ mean displayed xG** (±10% target) per team over the agreed
  fixtures/seeds, asserted in automated tests and **enforced in CI**.
- One xG and one shot per chance; awarded finishes (penalties) nearly always
  score.
- Non-converted on-target shots are **not** systematically forced into the
  keeper: they can still be scored or saved through normal rules.
- High-xG blanks are uncommon and do not show a wall of scripted saves.
- Wiki defines xG and on-target for the physics match, and states the CI band.

## Proof

### Before (origin/main, 6 matches per anchor)

Every on-target shot the finishing roll priced out was aimed at the keeper with
`planned_save`, so the goal line always saved it:

```text
MCI v IPS  goals 2.83-0.83  xG 2.75-0.42  shots 24.7-5.0  on target 13.2-2.2  (53%)
MCI v MCI  goals 1.17-1.00  xG 1.37-1.12  shots 14.8-12.2 on target 10.5-7.2  (71%)
blank (xG > 1.5 at 0 goals)  17% of the even anchor's matches
```

A penalty added its own conversion xG and its own shot on top of the shot
`shoot_ball` had already recorded: two shots and two xG entries for one chance.

### After (the fixed grid, n = 32 per anchor, seeds `7000 + 13·i`)

Played locally through `CensusLib.run_shard` (the census shard driver) on this
host, then pooled and asserted with `CENSUS_REQUIRE=1`:

```text
CENSUS mci_ips n=32  goals 3.09-0.41 (λ 2.46-0.63)  var 3.18-0.25 (band 64%/76%, gap 29%/60%)  xG 2.77-0.53 (gap 12%/24%, band 27%/42%)  slowest 100384 ms
CENSUS mci_mci n=32  goals 1.09-1.22 (λ 1.29-1.11)  var 0.93-1.21 (band 68%/70%, gap 28%/9%)  xG 1.20-1.13 (gap 9%/8%, band 36%/40%)  slowest 101461 ms
CENSUS-POOLED n=128  goals 1.45  xG 1.41  gap 3.2% (band 22.2%)  high-xG blanks 3% of 33
```

Reading:

| Claim | Measured |
|-------|----------|
| mean goals inside the ±10%-target band of displayed xG | **all four cells pass** here (+12% / −24%, −9% / +8% against bands of 27–42%; pooled **+3.2%** against ±22%) and again on the CI runners (+16% / −10%, +5% / +6%; pooled **+9.5%** against ±24.1%) |
| dispersion vs λ still inside its gate | 3.18 – 0.25 vs 2.46 – 0.63 (±64% / ±76%); 0.93 – 1.21 vs 1.29 – 1.11 (±68% / ±70%) |
| high-xG blanks uncommon | **1 of 33** sides with xG ≥ 2 was blanked (3%; Poisson-implied ~8%) |
| on-target is not a wall of scripted saves | 46–47% of shots (was 53% / 71%); saves are keeper saves, credited only when the line roll beat the shot |
| match budget not worse | slowest full match **101 s** against the 120 s budget, with eight shards running concurrently on a 10-core host |
| penalties nearly always score | conversion unchanged at `0.76 + 0.0018 · SHO` ≈ 0.90 for a striker, and now priced once |

The `CENSUS_REQUIRE=1` assert run against those rows (the same test the CI assert
job runs):

```text
Test Results
 Total  Passed  Failed  Skipped
     1       1       0        0
[OK] All 1 test(s) passed.
```

### Automated tests

The band and the shot split are pinned in tier 1 as well, so a PR cannot move
them silently:

- `tests/test_finishing.gd` — `_shot_split` is priced at the displayed xG for
  every (xg, save) pair; one xG and one shot per chance; a penalty counts one
  shot and one xG and nearly always scores; an on-target shot beats a keeper
  caught out of position and is saved by one on the line; unconverted shots are
  not steered back at the keeper.
- `tests/test_census_stats.gd` — the goals↔xG tolerance carries the 10% target
  and the sampling allowance, the pooled read covers every side, and the blank
  rate on high-xG sides.
- `playtests/census/test_census_aggregate.gd` — the tier-2 asserts, per side and
  pooled.

```text
gd-tools test --coverage over the impacted suites
 Total  Passed  Failed  Skipped
   205     205       0        0
[OK] All 205 test(s) passed.

godot --headless --path . --script res://tools/e2e_smoke.gd
SMOKE full time MUN 0-3 MCI clock=90:00 +04:16
SMOKE OK MUN 0-3 MCI seed=1000 ticks=339414 wall=41.2s
```

### CI enforcement (which job)

**CI run on `main` after the merge**
([run 46034081330](https://github.com/waigore/footballsim/actions/runs/46034081330),
the whole `census` workflow, all eight shards plus the assert job: **success**):

```text
CENSUS mci_ips n=32  goals 3.22-0.50 (λ 2.46-0.63)  var 3.53-0.32 (band 64%/76%, gap 43%/49%)  xG 2.76-0.56 (gap 16%/10%, band 30%/43%)  slowest 76206 ms
CENSUS mci_mci n=32  goals 1.22-1.12 (λ 1.29-1.11)  var 1.47-1.21 (band 68%/70%, gap 14%/9%)  xG 1.16-1.06 (gap 5%/6%, band 45%/40%)  slowest 65924 ms
CENSUS-POOLED n=128  goals 1.52  xG 1.38  gap 9.5% (band 24.1%)  high-xG blanks 6% of 35
[OK] All 1 test(s) passed.
```

Every cell is inside its band on the CI runners too, and the pooled figure
(+9.5% against a ±24.1% band) is a second independent draw of the same grid —
the goals↔xG gap moves with the seeds, which is why the band carries a sampling
allowance at all. Slowest full match 76 s against the 120 s budget.

The band is enforced by the **`assert pooled dispersion + budget` job** in
`.github/workflows/census.yml`, which tier 2 (`tier2.yml`) calls as its `census`
job. `test_census_aggregate.gd` runs there with `CENSUS_REQUIRE=1` and now
asserts, for both anchors and for the pooled grid:

- mean goals within `CensusLib.goals_tolerance(xg, sd, n)` of mean displayed xG
  (10% target + two-sided 95% sampling allowance), per side and pooled;
- the share of sides with `xG ≥ 2` that were blanked ≤ 25%;
- the existing dispersion-vs-λ and per-match wall-clock asserts.

A breach fails that job, so the ±10% calibration band is not a manual check.

### Files

- [CI census run (all eight shards + assert, success)](https://github.com/waigore/footballsim/actions/runs/46034081330)
- [Census rows, all 64 matches](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-360-census-grid.tsv)
- [Pooled summary, n = 32 grid](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-360-census-summary.txt)

## Notes

- #361 (calibrate + CI band), #362 (residual threat) and #363 (wiki) are all done
  in this pass: the code and the census gate are in PR #367, and the wiki pages
  ([Open play](open-play), [Poisson outcome model](poisson-model),
  [Simulation rules](simulation-rules), [DR-20261127-08](dr-20261127-08)) landed
  with it.
- Team xG is now the sum of its chances' xG — expected goals — and Poisson λ is
  unchanged and still the fixture-level model.
- Saves are lower than before on the rating-gap anchor because the shots that
  used to be scripted saves are now real saves or real goals; the columns read
  honestly rather than showing a wall of keeper stops.
