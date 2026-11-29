# Evidence — issue #566

- Issue: https://github.com/waigore/footballsim/issues/566
- PRs: (this run) feat/566-extra-time-bench
- Platform(s) exercised: headless Linux (desktop logic); the same engine and HUD paths are shared by Android/iOS.

## Expected

A level cup/UEFA tie that reaches extra time uses its competition's own named bench size and bench budget:
the DFB-Pokal keeps five changes but gains a fourth stoppage; the FA Cup and UEFA ties gain a sixth change and a
fourth stoppage. Both extra-time breaks are free dugout moments, the manager card reads the match's own allowance,
and no fourth live-tactics board change is added.

## Proof

### Logs

The laws suite pins the grants, the no-grant case and the free breaks:

```text
[OK] All 23 test(s) passed.
test_extra_time.test_extra_time_grants_the_cup_bench            PASS
test_extra_time.test_the_dfb_pokal_keeps_five_changes_but_earns_a_stoppage  PASS
test_extra_time.test_the_carabao_early_rounds_play_no_extra_time PASS
test_extra_time.test_a_two_legged_tie_waits_for_the_second_leg  PASS
test_extra_time.test_both_extra_time_breaks_are_free_dugout_moments PASS
test_extra_time.test_a_uefa_league_phase_match_plays_no_extra_time PASS
test_extra_time.test_the_manager_card_reads_the_match_allowance PASS
```

The seed carries the rules read by `MatchBenchRules.for_fixture`:

```text
FAC   named 9  changes 5  stoppages 3  et +1 change / +1 stoppage
DFBP  named 9  changes 5  stoppages 3  et +0 change / +1 stoppage
CDR   named 12 changes 5  stoppages 3  et +1 change / +1 stoppage
UCL   named 12 changes 5  stoppages 3  et +1 change / +1 stoppage
PL    (default) named 9 changes 5 stoppages 3 no extra time
```

A watched UCL Q1 second leg now requires a winner; the league UI suite that watches it finishes at 90 with a
decisive score and still saves the result (`test_league_ui.gd`, 37/37).

### Related suites

```text
test_extra_time, test_managers, test_match_laws, test_engine_rules, test_commentary, test_hud_chrome  146/146
test_pl_seed, test_pl_competitions, test_league_cups, test_league_season, test_match_input            73/73
test_hud_layout, test_match_mode, test_league_ui, test_league_cup_ui                                  90/90
```

## Notes

- Wiki updated: [Substitutions](substitutions), [Match AI](match-ai), [Match](match).
- Design record: [DR-20261129-01](dr-20261129-01).
- Named bench is the competition cap; a squad that fields fewer keeps the men it has. The live-tactics board still allows three changes.
