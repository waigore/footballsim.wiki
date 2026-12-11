# Evidence — issue #1542

- Issue: https://github.com/waigore/footballsim/issues/1542
- PRs: https://github.com/waigore/footballsim/pull/1586 (open, squash auto-merge armed)
- Platform(s) exercised: macOS headless (Godot 4.7.2), GitHub Actions

## Expected

The scheduled tier-2 gate is green on `main`: four full-suite shards, the merged
90% coverage gate, census, movement-final, ux-vlm-catalogue, the Tier B fuzzers
and the Tier C Alloy checks.

## Failing runs

Two scheduled runs named the same jobs: 48550413294 (head `75be2603`) and
48740254776 (head `ab83dbbc`).

| Job | Assert |
|-----|--------|
| `tests-full shard 3/4` | `test_league_rules.test_a_single_row_rules_table_is_lifted_per_competition` — "the migration invented a second competition" |
| `tests-full shard 4/4` | `test_shots_catalogue.test_catalogue_lists_every_former_theme` — catalogue holds 91 themes, the former drivers 89 |
| `census / matches` (all shards) | `C-SUB-04` substitution breach: "a missing job group forced the side short while an unused outfielder sat on the bench" |
| `census / assert dispersion + budget` | mci_mci home goals 1.38 are 34% off displayed xG 2.09 (band 33%); pooled gap 24.8% (band 22.7%) |

The league-rules failure is already gone on `main`: the stored-rules and test-hub
splits (#1565–#1567, #1570) landed after the failing run. The current branch
touches the other three.

## Cause and fix

- **Census drift.** The injury law (#1495) stopped ticking the injury clock out of
  play. That removed random rolls the engine used to make, so every later event in
  a match changed. On the same seeds, mci_ips home goals fell from 4.03 to 2.88.
  The clock now ticks on the restart and open-play paths again, while a fatigue
  knock is applied only in open play. The rule stays open-play-only and the random
  stream stays in step with earlier builds.
- **C-SUB-04 false positive.** The check fired when all three windows were spent
  but changes remained, which is a legal reason to play short. It now also needs a
  legal replacement (a change plus a window or free break). The prose mirror and
  the Alloy model follow.
- **Shots catalogue.** `dugout_shots` (#1546) and `injury_change_shots` (#1495)
  were added to the catalogue without former-name rows. Their shot names are now
  recorded in `tools/shots/shot_names.json`.

## Proof

Full census grid on the branch, n=32 per anchor:

```text
CENSUS mci_ips n=32  goals 3.38-0.56 (λ 3.49-0.60)  xG 3.78-0.38 (gap 11%/46%, band 23%/77%)
CENSUS mci_mci n=32  goals 1.75-0.91 (λ 1.54-1.32)  xG 1.85-0.89 (gap 6%/2%, band 29%/41%)
CENSUS-POOLED n=128  goals 1.65  xG 1.73  gap 4.5% (band 20.6%)  high-xG blanks 7% of 44
```

Both anchors and the pooled gate pass.

Focused suites:

```text
tests/test_shots_catalogue.gd
tests/test_substitutions_constraints.gd
tests/test_injury_replacement.gd
tests/test_league_rules.gd
tests/test_match_engine_fuzz.gd
  147 total | 147 passed | 0 failed

16 impacted suites
  616 total | 616 passed | 0 failed
```

Constraint and lint checks:

```text
python3 tools/constraints/check.py --domain substitutions --check    pass
python3 tools/constraints/check.py --domain substitutions --plants   pass
python3 tools/constraints/check.py --domain substitutions --oracle   pass
python3 tools/lint/lint_docs_words.py                                pass
python3 tools/lint/lint_arch.py                                     pass
python3 tools/ci/select_impacted_tests.py --check-complete          pass
```

## Notes

The fix is code, rules text and fixtures only. The scheduled tier-2 run after
the squash merge is the final confirmation.
