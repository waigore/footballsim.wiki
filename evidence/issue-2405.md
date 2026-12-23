# Evidence — issue #2405

- Issue: https://github.com/waigore/footballsim/issues/2405
- PRs: https://github.com/waigore/footballsim/pull/2408 (merged `b6193d21`, fixes the same root cause for #2397)
- Platform(s) exercised: Linux desktop, Godot 4.7.2, headless sim and tier-2 census.

## Expected

The `ai-bench-report` Poisson scoring smoke passes on `main`. Either finishing
tracks lambda and xG for the anchors, or the smoke sample is made large enough
that a data refresh cannot flip it.

## Proof

This issue reports the same regression as #2397: the Swedish seed rebuild
(#2383) strengthened the Ipswich and Man City ratings and the engine finishing
sat well under the model lambda. PR #2408 restored the documented
`MatchPricingSheet.XG_SCALE` 0.36 → 0.50 finishing level, so goals track xG and
lambda again. No smoke band, census tolerance or movement band was loosened.

- Post-fix tier-2 census (`n = 32` per anchor) passed all jobs and the assert
  job: https://github.com/waigore/footballsim/actions/runs/51403156258
- PR #2408 required checks all passed:
  https://github.com/waigore/footballsim/actions/runs/51403117344
- Verified on current `main` (`225aee6a`): `check_ai_bench_report.py --base
  origin/main` passes all seven movement bands and the Poisson scoring smoke.

Official scoring smoke on merged `main`:

```json
{"goals_per_game":4.33333333333333,"goals_xg_gap":0.217562755776145,"goals_xg_ok":true,"goals_xg_tol":0.382562541210932,"mci_ips_ok":true,"mci_mci_ok":true,"poisson_goals_gap":0.309794038237441,"poisson_goals_ok":true,"poisson_goals_side":2.16666666666667,"poisson_goals_tol":0.53991715904129,"poisson_lambda_side":1.65420409882328,"shots_per_game":40.3333333333333,"smoke_matches":6,"xg_per_game":3.55902257421714}
```

The smoke rows and census summary are recorded in
[evidence/issue-2397](evidence/issue-2397).

Gate score with the smoke and movement-window aggregate on current `main`:

```text
match_movement band-pass: PASS
  score   : 0.500354
  in_band : 7 / 7
  goals   : 4.33 per match (Poisson smoke, lambda/side 1.65 )
  xg      : 3.56 per match
  mci_ips: goals 3.33 - 1.0 vs lambda 3.07 - 0.66 | gaps 0.08 / 0.75 , 0.52 / 1.49
  mci_mci: goals 1.67 - 2.67 vs lambda 1.55 - 1.33 | gaps 0.07 / 1.01 , 1.0 / 1.08
Movement stays inside its frozen bands and hard gates.
```

Local live smoke timing note: on this shared host each full match took about
12 minutes (the post-fix census on GitHub runners took 125 s per match), so the
live smoke exceeds the evaluator's 900 s per-script timeout here. The official
smoke output above came from the merged-main run recorded for #2397, and the
aggregate was rescored through `check_ai_bench_report.py --metrics` on current
`main`.

## Notes

- The issue's alternative path (enlarge the smoke sample) was not needed once
  finishing was restored to lambda; increasing the six-match smoke would not fit
  the 900 s fast-gate budget on runners.
- The underlying code change, calibration tests and wiki Poisson page update
  live in #2408.
