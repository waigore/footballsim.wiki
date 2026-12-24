# Evidence — issue #2450

- Issue: https://github.com/waigore/footballsim/issues/2450 — Live AFC table bands are not restored when a save is reloaded.
- PRs:
  - [#2457](https://github.com/waigore/footballsim/pull/2457) (merged) — persist the synced `afc` band with the `league_rules` row and read it back on reload.
  - [#2465](https://github.com/waigore/footballsim/pull/2465) (merged `b70009b6`) — keep full league rules while syncing bands, refresh the loaded season rules, and cover reloading an older save across all three leagues.
- Platform(s) exercised: Linux, Godot 4.7.2 headless (save/load logic shared by desktop and mobile).

## Expected

Reloading a save with the AFC toggle on keeps the same live ACL Elite / ACL Two
qualification bands on the J1 League, K League 1 and A-League Men tables as
before saving, without waiting for the next draw or day tick. Opening an older
save must also preserve each league's non-column rules and show the rebuilt
bands in the active season rules straight away.

## Proof

### Tests

| Check | Result |
|-------|--------|
| `gd-tools test tests/test_afc_projection.gd` | 7/7 passed, including `test_older_save_reload_keeps_all_three_leagues_live`: an older save reopened for J1, K League 1 and A-League Men rebuilds ACLE / ACLE PS / ACL2 bands, persists them to `league_rules.afc`, keeps winter break, split settings, finals, closed and cycle rules, refreshes `season.rules` before reload, and rebuilds the table state |
| New test with both fixes reverted | failed on dropped J1 winter break/tiebreaks, KL1 split settings, ALM finals/closed/cycle and stale active ALM bands — the test catches both regressions |
| 5 key impacted suites (`test_japan_calendar`, `test_korea_season`, `test_multi_league`, `test_league_season`, `test_boot_budget`) | 80/80 passed |
| `python3 tools/lint/lint_arch.py` | green (RUB-P3-01…05, RUB-P1-01/05/08) |
| `python3 tools/lint/lint_no_comments.py` | green: all 1306 in-scope .gd files comment-free |
| `python3 tools/lint/lint_pr_size.py --base origin/main --estimate` | 3 files / 79 churn / 16 suites — under cap |
| CI on PR #2465 | green at merge (commit `b70009b6`): static-lints, constraints-lint, tests-plan, build, ai-bench-report, ux-vlm, e2e-smoke, tests shard 1/2, tests shard 2/2, tests |

Log:

```text
test_afc_projection: 7 passed, 0 failed
All 80 test(s) passed.
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
All 1306 in-scope .gd files are comment-free.
```

## Notes

- `CompetitionProjectionAfcLive.sync_bands` sets `competition_id` before
  normalizing, so template-only league rules survive in memory; `LeagueSeasonBoot.open`
  refreshes `season.rules_by` and `season.rules` after `LeagueAfcState.start`.
- Formal verification is N/A for this persistence-only fix; the AFC access rules
  stay covered by `afc-access`.
