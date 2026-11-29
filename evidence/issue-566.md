# Evidence — issue #566

- Issue: https://github.com/waigore/footballsim/issues/566
- PRs: https://github.com/waigore/footballsim/pull/611 and https://github.com/waigore/footballsim/pull/612
- Platform(s) exercised: headless Linux (desktop logic); the same engine and HUD paths are shared by Android/iOS.

## Expected

A level cup/UEFA tie that reaches extra time uses that competition's named bench size and grants (DFB-Pokal stays at five changes with a fourth stoppage; FA Cup / UEFA gain a sixth change and fourth stoppage). Both extra-time breaks are free dugout moments; the manager card reads the match's own allowance; no fourth live-tactics board change.

## Proof

### Logs

```text
[OK] All 21 test(s) passed in test_extra_time.gd
test_fa_cup_style_extra_time_grants_a_sixth_change_and_fourth_stoppage  PASS
test_dfb_pokal_style_extra_time_keeps_five_changes_and_adds_a_stoppage  PASS
test_an_extra_time_break_is_a_free_change_window                        PASS
test_match_bench_rules_read_competition_and_round                       PASS
```

Seed `bench` blocks (db_version 20):

```text
FAC   named 9  changes 5  stoppages 3  et +1/+1
DFBP  named 9  changes 5  stoppages 3  et +0/+1
EFLC  named 9  changes 5  stoppages 3  et +1/+1 (only rounds that play ET)
UCL   named 12 changes 5  stoppages 3  et +1/+1 (deciding leg)
```

## Notes

- Wiki: [Substitutions](substitutions), [Match AI](match-ai), [Match](match); record [DR-20261129-01](dr-20261129-01).
- Live-tactics board cap stays three.
