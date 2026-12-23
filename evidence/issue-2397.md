# Evidence — issue #2397

- Issue: https://github.com/waigore/footballsim/issues/2397
- PRs: https://github.com/waigore/footballsim/pull/2408 (merged `b6193d21`)
- Platform(s) exercised: Linux desktop, Godot 4.7.2, headless sim suite and census.

## Expected

The `ai-bench-report` Poisson scoring smoke passes on the current seed with
goals near the model lambda and displayed xG, the tier-2 Poisson census bands
still pass, calibration tests cover the change, and no band or tolerance is
loosened.

## Proof

### Calibration change

`MatchPricingSheet.XG_SCALE` 0.36 → 0.50, restoring the DR-20261126-08 finishing
level. No smoke band, census tolerance or movement band changed.

### Scoring smoke rows (fixed 6-seed grid)

Rows from `CensusLib.run_match` on the exact six smoke seeds (MCI v IPS and MCI v MCI, seeds 7000/7013/7026):

```json
{"anchor":"mci_ips","away_goals":1,"home_goals":5,"lambda_away":0.681428244376805,"lambda_home":3.17975755470029,"ms":740431,"ot_away":2,"ot_home":6,"saves_away":2,"saves_home":0,"seed":7000,"shots_away":8,"shots_home":24,"weather":"clear","xg_away":0.613876622295078,"xg_home":3.31228609783352}
{"anchor":"mci_ips","away_goals":2,"home_goals":3,"lambda_away":0.620099702382893,"lambda_home":2.89357937477726,"ms":738458,"ot_away":4,"ot_home":4,"saves_away":1,"saves_home":0,"seed":7013,"shots_away":15,"shots_home":27,"weather":"wind","xg_away":0.860119463117809,"xg_home":1.84061801620423}
{"anchor":"mci_ips","away_goals":0,"home_goals":2,"lambda_away":0.674613961933037,"lambda_home":3.14795997915329,"ms":739566,"ot_away":1,"ot_home":7,"saves_away":2,"saves_home":0,"seed":7026,"shots_away":12,"shots_home":26,"weather":"cloudy","xg_away":1.06992808803465,"xg_home":2.36082573085798}
{"anchor":"mci_mci","away_goals":2,"home_goals":2,"lambda_away":1.37896579578578,"lambda_home":1.60483088302655,"ms":720407,"ot_away":3,"ot_home":4,"saves_away":0,"saves_home":0,"seed":7000,"shots_away":29,"shots_home":19,"weather":"clear","xg_away":1.83744067796307,"xg_home":1.84497925977842}
{"anchor":"mci_mci","away_goals":3,"home_goals":0,"lambda_away":1.25485887416506,"lambda_home":1.46039610355416,"ms":742756,"ot_away":4,"ot_home":1,"saves_away":0,"saves_home":1,"seed":7013,"shots_away":23,"shots_home":17,"weather":"wind","xg_away":1.72883607778442,"xg_home":1.07957913565022}
{"anchor":"mci_mci","away_goals":3,"home_goals":3,"lambda_away":1.36517613782792,"lambda_home":1.58878257419628,"ms":736670,"ot_away":3,"ot_home":5,"saves_away":2,"saves_home":0,"seed":7026,"shots_away":22,"shots_home":20,"weather":"cloudy","xg_away":2.51501277790418,"xg_home":2.29063349787929}
```

Pooled result:

```text
POOLED goals_side=2.167 lam_side=1.654 gap=0.310 tol=0.540 ok=True
ANCHOR mci_ips  goals=3.333-1.000 lam=3.074-0.659 gap=0.084/0.518 tol=0.745/1.494 ok=True
ANCHOR mci_mci  goals=1.667-2.667 lam=1.551-1.333 gap=0.074/1.000 tol=1.009/1.080 ok=True
XGBRIDGE goals=2.167 xg=1.780 gap=0.218 tol=0.383 ok=True
```

Extra six seeds (7039/7052/7065 per anchor) also pass:

```json
{"anchor":"mci_ips","away_goals":1,"home_goals":3,"lambda_away":0.572399725276516,"lambda_home":2.67099634594824,"ms":1402211,"ot_away":2,"ot_home":6,"saves_away":3,"saves_home":0,"seed":7039,"shots_away":10,"shots_home":23,"weather":"snow","xg_away":0.525379665124442,"xg_home":3.77174466078204}
{"anchor":"mci_ips","away_goals":1,"home_goals":2,"lambda_away":0.640542549714197,"lambda_home":2.98897210141827,"ms":1449665,"ot_away":1,"ot_home":4,"saves_away":1,"saves_home":0,"seed":7052,"shots_away":10,"shots_home":27,"weather":"rain","xg_away":1.81175443012729,"xg_home":2.45585697552186}
{"anchor":"mci_ips","away_goals":1,"home_goals":2,"lambda_away":0.681428244376805,"lambda_home":3.17975755470029,"ms":1446918,"ot_away":5,"ot_home":4,"saves_away":0,"saves_home":2,"seed":7065,"shots_away":10,"shots_home":34,"weather":"clear","xg_away":0.61090629196012,"xg_home":2.64465895434552}
{"anchor":"mci_mci","away_goals":1,"home_goals":1,"lambda_away":1.15833126846005,"lambda_home":1.3480579417423,"ms":1450037,"ot_away":1,"ot_home":0,"saves_away":0,"saves_home":1,"seed":7039,"shots_away":7,"shots_home":14,"weather":"snow","xg_away":0.416264497642794,"xg_home":0.892302682991511}
{"anchor":"mci_mci","away_goals":1,"home_goals":2,"lambda_away":1.29622784803863,"lambda_home":1.50854103004496,"ms":1442756,"ot_away":3,"ot_home":2,"saves_away":1,"saves_home":1,"seed":7052,"shots_away":9,"shots_home":17,"weather":"rain","xg_away":0.757585801429747,"xg_home":1.12448018068419}
{"anchor":"mci_mci","away_goals":1,"home_goals":2,"lambda_away":1.37896579578578,"lambda_home":1.60483088302655,"ms":1457858,"ot_away":2,"ot_home":4,"saves_away":0,"saves_home":0,"seed":7065,"shots_away":20,"shots_home":22,"weather":"clear","xg_away":1.68042494018321,"xg_home":1.70722597955046}
```

```text
POOLED goals_side=1.500 lam_side=1.586 gap=0.054 tol=0.549 ok=True
ANCHOR mci_ips  goals=2.333-1.000 lam=2.947-0.631 gap=0.208/0.584 tol=0.759/1.524 ok=True
ANCHOR mci_mci  goals=1.667-1.000 lam=1.487-1.278 gap=0.121/0.217 tol=1.028/1.101 ok=True
XGBRIDGE goals=1.500 xg=1.533 gap=0.022 tol=0.322 ok=True
```

### Movement window bank

```text
MOVEMENT_WINDOW {"active_runner_share":0.0338888888888889,"block_len_avg":33.3605215392448,"coupling_ok":0.872667542706965,"end_stamina_avg":0.968549686827798,"hard_ok":true,"offsides_per_game":1.625,"rest_defence_share":1.0,"run_to_pass":0.139136904761905,"runs_per_10min":16.875,"shots_per_game":1.375,"width_oop_avg":39.1248569022026,"windows":8,"xg_per_game":0.0649995030901056}
```

### Impacted tests

```text
A new version of gd-tools is available: 1.0.0 (you have 0.10.0).
Run `pip install --upgrade gd-tools-cli` to update.
                  Test Results                  
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│   281 │    281 │      0 │       0 │   34.34s │
└───────┴────────┴────────┴─────────┴──────────┘
Run artifacts: 
/home/waigore/footballsim/h/.orc/worktrees/resolve-issue-agent-1-20261223T140336
735992Z/.gd-tools/artifacts/c7aa2fa29db04727991bcac85561ea9f/artifacts.json
[OK] All 281 test(s) passed.
```

### Tier-2 census dispatch (`n = 32` per anchor)

All eight shard jobs and the assert job passed (run https://github.com/waigore/footballsim/actions/runs/51403156258):

```text
CENSUS mci_ips n=32  goals 2.16-0.62 (λ 3.01-0.64)  var 1.43-0.50 (band 64%/76%, gap 53%/22%)  xG 2.79-0.64 (gap 23%/2%, band 24%/47%)  slowest 125198 ms
CENSUS mci_mci n=32  goals 1.50-1.69 (λ 1.51-1.30)  var 1.48-1.51 (band 67%/68%, gap 2%/16%)  xG 1.80-1.59 (gap 16%/6%, band 27%/33%)  slowest 125443 ms
CENSUS-POOLED n=128  goals 1.49  xG 1.70  gap 12.4% (band 20.1%)  high-xG blanks 10% of 50
```

### Official scoring smoke on merged main

`godot --headless --path . --script res://tools/sim/scoring_smoke.gd` on merged
`main` (exit 0):

```json
{"goals_per_game":4.33333333333333,"goals_xg_gap":0.217562755776145,"goals_xg_ok":true,"goals_xg_tol":0.382562541210932,"mci_ips_ok":true,"mci_mci_ok":true,"poisson_goals_gap":0.309794038237441,"poisson_goals_ok":true,"poisson_goals_side":2.16666666666667,"poisson_goals_tol":0.53991715904129,"poisson_lambda_side":1.65420409882328,"shots_per_game":40.3333333333333,"smoke_matches":6,"xg_per_game":3.55902257421714}
```

The combined smoke + movement-window aggregate scored through the official gate
(`python tools/ci/check_ai_bench_report.py --base origin/main --metrics <combined>`):

```text
match_movement band-pass: PASS
  score   : 0.500354
  in_band : 7 / 7
  width   : 39.1 m
  block   : 33.4 m
  runs/10m: 16.9
  goals   : 4.33 per match (Poisson smoke, lambda/side 1.65 )
  xg      : 3.56 per match
  mci_ips: goals 3.33 - 1.0 vs lambda 3.07 - 0.66 | gaps 0.08 / 0.75 , 0.52 / 1.49
  mci_mci: goals 1.67 - 2.67 vs lambda 1.55 - 1.33 | gaps 0.07 / 1.01 , 1.0 / 1.08
Movement stays inside its frozen bands and hard gates.
```

### CI

- PR #2408 required checks: all passed (`tests`, `e2e-smoke`, `build`, `static-lints`, `constraints-lint`, `ux-vlm`, `automerge`) — https://github.com/waigore/footballsim/actions/runs/51403117344
- `ai-bench-report` on PR #2408 no-opped because the path filter does not list `scripts/sim/match_engine/pricing_sheet/**`. A live local `check_ai_bench_report.py --base origin/main` exceeded the evaluator's 900 s per-script smoke timeout on this shared host (each match took ~8.7 min here vs CI census slowest 125 s/match), not a metric failure; the official smoke output and the `--metrics` aggregate above both pass, and the tier-2 census on GitHub runners is green.

## Notes

- `tests/test_match_engine_fuzz.gd` updates the canonical-chance expectations
  to the calibrated level (`even 11 m` 0.064, `even 12 m` 0.055, `strong 12 m`
  0.079) and samples 600 recorded shots for a stable on-target assertion.
- Wiki Poisson page already documents `XG_SCALE` 0.50 (DR-20261126-08); the
  restoration note is added under its retune history.
