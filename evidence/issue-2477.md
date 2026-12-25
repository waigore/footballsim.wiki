# Evidence — issue #2477

- Issue: https://github.com/waigore/footballsim/issues/2477
- PRs: https://github.com/waigore/footballsim/pull/2501 (merged); https://github.com/waigore/footballsim/pull/2522 (merged; Poisson census recalibration follow-up); https://github.com/waigore/footballsim/pull/2633 (merged; tiered pressure release and final recalibration)
- Platform(s) exercised: macOS headless Godot 4.7.2 and GitHub ubuntu-latest Godot 4.7.2 (shared deterministic sim core; no UI or save-schema changes)

## Expected
- Open-play carriers move the ball cleanly before defenders are on top of them and do not dally for 5+ s through repeated missed tackles (including replaying seed `6584`, CHE v LEE).
- Unforced dribble runs keep targets inside the playable pitch.
- The 40-match pass-volume harness passes the new 1000–1400 envelope (`p10` 900–1200, `p50` 1000–1400, `p90` 1150–1600, at most 3 matches at 1600+).
- Duel survey (`12–25` tackles/side, `≤ 3.5 s` max duel, zero contact-oracle/recovery breaches), movement bands, and Poisson scoring smoke pass.
- Shared deterministic sim core works identically on desktop and mobile.
- Wiki updated for the envelope, cadence and pressure-release rules.

## Proof
### Return-to-todo revision — tiered pressure release (PR #2633)
The single `1.10` threshold was unreachable by one defender. PR #2633 makes single-defender pressure (`PRESSURE_RELEASE = 0.33`, one defender inside ~4 m) wake the carrier (`SINGLE_HOLD_CAP = 1.35 s`) and lower the pass bar (`PASS_SINGLE_MARGIN = 1.65` against `1.95` free play), while stacked hard pressure (`HARD_PRESSURE_RELEASE = 1.10`) keeps the original `0.35 s` / `0`-bar release. The surrounding calibration is tackle chance `0.073`, shot threshold `1.02`, shot xG weight `6.5`.

#### 40-match pass-volume harness (run [51830436697](https://github.com/waigore/footballsim/actions/runs/51830436697))
```text
finished 40 / 40
min 1141   p10 1195.8   p50 1265.5   p90 1357.1   max 1420   mean 1270.6
tail 1600+  0 of 40
p10 in 900..1200: PASS
p50 in 1000..1400: PASS
p90 in 1150..1600: PASS
```

#### Duel survey (6 seeds, same run)
```text
seed 101 combined 1277 goals 2-5 fouls  8-11 tackles 19-18 max-duel 3.50s max-xfer 3 recovery 0 PASS
seed 202 combined 1276 goals 3-3 fouls  7- 4 tackles 28-15 max-duel 3.50s max-xfer 4 recovery 0 PASS
seed 303 combined 1291 goals 4-2 fouls  7- 6 tackles 21-14 max-duel 3.50s max-xfer 3 recovery 0 PASS
seed 404 combined 1343 goals 1-2 fouls  4- 5 tackles 26-16 max-duel 3.50s max-xfer 3 recovery 0 PASS
seed 505 combined 1291 goals 2-2 fouls 10- 5 tackles 21-14 max-duel 3.50s max-xfer 5 recovery 0 PASS
seed 606 combined 1193 goals 2-2 fouls  5- 9 tackles 19-17 max-duel 3.50s max-xfer 5 recovery 0 PASS
Sample: worst duel 3.50s (cap 3.50s), mean tackles per side 19.0 (target 12..25),
mean combined passes 1278 (target 1000..1400), contact-oracle breaches 0, recovery 0.
```

#### Movement bands + Poisson scoring smoke (same run)
```text
windows 8  width_oop_avg 38.85 [28,42]  block_len_avg 33.41 [22,38]
runs_per_10min 15.0 [4,24]  active_runner_share 0.029 [0.01,0.85]
run_to_pass 0.154 [0.12,1.0]  offsides_per_game 1.25 [0,8]
end_stamina_avg 0.968 [0.35,1.0]  coupling_ok 0.893 (>=0.70)  rest_defence_share 1.0
hard gates: PASS (7 of 7 bands in range)
Poisson smoke: matches 6  goals_per_game 4.17  xg_per_game 4.86  shots_per_game 39.8
pooled goals gap 0.259 (tol 0.540)  goals_xg gap 0.142 (tol 0.407)
mci_ips: home gap 0.193 (tol 0.745), away gap 0.494 (tol 1.494)  PASS
mci_mci: home gap 0.289 (tol 1.009), away gap 0.750 (tol 1.080)  PASS
```

#### 32-match Poisson census + scoring smoke seeds (run [51827793656](https://github.com/waigore/footballsim/actions/runs/51827793656))
```text
CENSUS mci_ips n=32  goals 2.94-1.06 (λ 3.01-0.64)  var 2.45-0.90 (band 64%/76%,
  gap 19%/40%)  xG 3.61-0.94 (gap 19%/14%, band 26%/42%)  slowest 124312 ms
CENSUS mci_mci n=32  goals 2.41-2.03 (λ 1.51-1.30)  var 2.38-2.10 (band 67%/68%,
  gap 57%/61%)  xG 2.33-1.84 (gap 3%/10%, band 27%/34%)  slowest 125390 ms
CENSUS-POOLED n=128  goals 2.11  xG 2.18  gap 3.2% (band 20.3%)  high-xG blanks 7% of 59
Scoring-smoke seeds 7000/7013/7026: all anchor, pooled and goals-xG gates PASS.
```

### 40-match pass-volume harness
Full regulation matches over seeds `20000..20039` with the same fixture rotation as `tools/sim/pass_volume.gd` (run in parallel batches via `PassVolumeCalibration.play`):

```text
finished 40 / 40
min 1116   p10 1150.1   p50 1252.0   p90 1330.3   max 1363   mean 1245.2
tail 1600+  0 of 40
p10 in 900..1200: PASS
p50 in 1000..1400: PASS
p90 in 1150..1600: PASS
```

### Duel survey (6 seeds)
```text
seed 101 combined 1171 goals 3-3 fouls 9-6 tackles 20-21 max-duel 3.50s max-xfer 6 recovery 0 PASS
seed 202 combined 1151 goals 0-1 fouls 9-3 tackles 23-15 max-duel 3.50s max-xfer 4 recovery 0 PASS
seed 303 combined 1288 goals 1-1 fouls 15-4 tackles 20-8  max-duel 3.50s max-xfer 3 recovery 0 PASS
seed 404 combined 1257 goals 1-3 fouls 3-5 tackles 14-13 max-duel 3.50s max-xfer 4 recovery 0 PASS
seed 505 combined 1292 goals 1-2 fouls 6-4 tackles 17-17 max-duel 3.50s max-xfer 3 recovery 0 PASS
seed 606 combined 1170 goals 2-0 fouls 6-6 tackles 23-13 max-duel 3.50s max-xfer 6 recovery 0 PASS
Sample: worst duel 3.50s (cap 3.50s), mean tackles per side 17.0 (target 12..25),
mean combined passes 1222 (target 1000..1400), contact-oracle breaches 0.
```

### Movement bands
```text
windows 8  width_oop_avg 38.99 [28,42]  block_len_avg 33.52 [22,38]
runs_per_10min 14.06 [4,24]  active_runner_share 0.033 [0.01,0.85]
run_to_pass 0.156 [0.12,1.0]  offsides_per_game 0.625 [0,8]
end_stamina_avg 0.969 [0.35,1.0]  coupling_ok 0.873 (>=0.70)  rest_defence_share 1.0
hard gates: PASS (7 of 7 bands in range)
```

### Poisson scoring smoke (post-recalibration)
Recomputed from the 6 census rows on seeds `7000`, `7013`, `7026` (same seeds and checks as `tools/sim/scoring_smoke.gd`):
```text
matches 6  goals_per_game 4.17  xg_per_game 3.55  shots_per_game 40.3
pooled goals gap 0.259 (tol 0.540)  goals_xg gap 0.172 (tol 0.351)
mci_ips: home gap 0.241 (tol 0.745), away gap 0.518 (tol 1.494)  PASS
mci_mci: home gap 0.934 (tol 1.009), away gap 0.500 (tol 1.080)  PASS
high-xG blanks 0% of 5
```

### 32-match Poisson census (main `ee385583`, run [51703640971](https://github.com/waigore/footballsim/actions/runs/51703640971))
The first full census after #2501 failed (`mci_ips` home goals `2.19` were `30%` off displayed xG `3.11`, band `25%`). #2522 trimmed standard shot propensity (`SHOOT_THRESHOLD` `0.92` to `1.00`) and kept live on-target shot pricing keeper-only. The fresh full grid on `main` passes every dispersion, xG, blank-rate, and wall-clock gate:
```text
CENSUS mci_ips n=32  goals 2.94-0.88 (λ 3.01-0.64)  var 3.22-0.69 (band 64%/76%,
  gap 7%/8%)  xG 2.96-0.93 (gap 1%/6%, band 29%/40%)  slowest 126568 ms
CENSUS mci_mci n=32  goals 2.75-1.91 (λ 1.51-1.30)  var 1.94-1.25 (band 67%/68%,
  gap 28%/4%)  xG 2.26-1.96 (gap 22%/3%, band 33%/30%)  slowest 126338 ms
CENSUS-POOLED n=128  goals 2.12  xG 2.03  gap 4.4% (band 21.1%)  high-xG blanks 2% of 63
```
All 8 shards and the pooled assert passed (`slowest 126.6 s`, budget `150 s`).

### Incident window (seed 6584, CHE v LEE, 04:45–04:53)
```text
window_max_hold 0.03 s   window_holds_over_5s 0
events: claim 1, pass 1, dribble 0, tackle 0
```
The carrier releases the ball immediately in the reported incident window; the new open-play cadence also caps unpressed holds at 2.5 s.

### Constraints, lint and tests
```text
pass-volume: 6 predicates, 6 with tiers, 7 plants, 1 controls
constraints-lint: all 38 domains and cross-domain pass (419 facts, 0 pending)
covers: C-PASS-01/02 envelope and tail, C-PASS-05 tightened upper bound,
        C-PASS-06 no dead-zone and sustained-pressure carry cap,
        dribble target pitch-bounds unit check
impacted tests: 226 passed (test_attributes, test_engine_rules,
        test_match_ai_choices, test_match_contact_constraints,
        test_pass_volume_constraints)
```

## Notes
- Final calibration: tiered pressure release (`PRESSURE_RELEASE 0.33` single tier: `1.35 s` cap, `1.65` pass bar; `HARD_PRESSURE_RELEASE 1.10`: `0.35 s` cap, `0` pass bar; free-play pass bar `1.95`), open cadence scale `2.4` (bound `0.15–2.5 s`), dribble target inset `1.0 m`, tackle chance `0.073`, shot threshold `1.02`, shot xG weight `6.5`.
- Wiki follow-up updated on the Pass volume constraints page (single-defender tier, hard tier, C-PASS-06 mirror).
- C-PASS-06 covers both pressure tiers; 10 plants and 1 control pass (`python tools/constraints/check.py --domain pass-volume --check/--plants`).
- Impacted tests: 257 passed (test_attributes, test_engine_rules, test_match_ai_choices, test_match_contact_constraints, test_match_stats, test_pass_volume_constraints).
