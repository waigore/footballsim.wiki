# Evidence — issue #2450

- Issue: https://github.com/waigore/footballsim/issues/2450 — Live AFC table bands are not restored when a save is reloaded.
- PR (merged): [#2457](https://github.com/waigore/footballsim/pull/2457) — persist the synced `afc` band with the `league_rules` row and read it back on reload.
- Platform(s) exercised: Linux, Godot 4.7.2 headless (save/load logic shared by desktop and mobile).

## Expected

Reloading a save with the AFC toggle on keeps the same live ACL Elite / ACL Two
qualification bands on the J1 League, K League 1 and A-League Men tables as
before saving, without waiting for the next draw or day tick.

## Proof

### Tests

| Check | Result |
|-------|--------|
| `gd-tools test tests/test_afc_projection.gd` | 6/6 passed, including `test_live_bands_survive_a_reload`: the `league_rules.afc` row carries the live places, and both `save.reload()` and `LeagueSeasonState.build()` keep ACLE 4 / ACLE PS 1 with no stale `ACLE PO` |
| 8 impacted suites | 60/60 passed |
| `gd-tools test tests/test_afc_core.gd` | 11/11 passed |
| `python3 tools/lint/lint_arch.py` | green (RUB-P3-01…05, RUB-P1-01/05/08) |
| `python3 tools/lint/lint_no_comments.py` | green: all 1299 in-scope .gd files comment-free |
| `python3 tools/lint/lint_pr_size.py --base origin/main --estimate` | 4 files / 45 churn / 9 suites — under cap |
| CI on PR #2457 | green at merge (commit `2f833104`): static-lints, constraints-lint, tests-plan, build, ai-bench-report, ux-vlm, e2e-smoke, tests shard 1/1, tests |

Log:

```text
test_afc_projection: 6 passed, 0 failed
All 60 test(s) passed.
test_afc_core: 11 passed, 0 failed
```

## Notes

- `CompetitionProjectionAfcLive.sync_bands` now writes the synced `afc` bands
  through `LeagueRules.write`, and `LeagueRulesStore.normalize` reads the new
  `afc` column back as a dictionary. `LeagueRulesMigrate` and
  `LeagueSaveMigrate.ensure` add the column on fresh and existing saves.
- Formal verification is N/A for this persistence-only fix; the AFC access rules
  stay covered by `afc-access`.
