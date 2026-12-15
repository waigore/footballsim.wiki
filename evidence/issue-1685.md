# Evidence — issue #1685

- Issue: https://github.com/waigore/footballsim/issues/1685
- Sub-issues: #1686 (CONTINUE resume fix), #1687 (tier-2 MUN + RMA August e2e)
- PR: https://github.com/waigore/footballsim/pull/1778 (merged, squash 25ce8f00)
- Platform(s) exercised: headless Linux (Godot 4.7.2); desktop UI suite on the shared doors path

## Expected

Every player CONTINUE from a resume screen advances the day loop — opens a
same-day watched fixture or leaves the stop screen — instead of stalling on
ToI News; internal auto steps still stop and wait on watched fixtures. A
tier-2 e2e follows ENG-MUN1 and ESP-RMA1 through the end of August with PL
and LL only, inside 15 minutes, and fails on that stall.

## Proof

### Logs

Tier-2 e2e (`godot --headless --path . --script res://tools/e2e/toi_august.gd`):

```text
TOI season created date=2026-08-15 horizon=2026-08-31 fixtures=760 seed=60 wall=16.5s
TOI continue 1 date=2026-08-15 mode=report watch=yes news=0 wall=19.1s
TOI continue 2 date=2026-08-15 mode=report watch=yes news=0 wall=19.6s
TOI continue 3 date=2026-08-19 mode=interest_news watch=no news=1 wall=28.5s
TOI continue 4 date=2026-08-20 mode=interest_news watch=no news=2 wall=30.0s
TOI continue 5 date=2026-08-22 mode=interest_news watch=no news=3 wall=33.8s
TOI continue 6 date=2026-08-22 mode=report watch=yes news=3 wall=37.3s
TOI continue 7 date=2026-08-22 mode=report watch=yes news=3 wall=38.0s
TOI continue 8 date=2026-08-27 mode=interest_news watch=no news=4 wall=47.4s
TOI continue 9 date=2026-08-28 mode=interest_news watch=no news=5 wall=49.5s
TOI continue 10 date=2026-08-29 mode=interest_news watch=no news=5 wall=51.3s
TOI continue 11 date=2026-08-29 mode=report watch=yes news=5 wall=54.8s
TOI continue 12 date=2026-08-29 mode=report watch=yes news=5 wall=55.4s
TOI continue 13 date=2026-08-30 mode=interest_news watch=no news=6 wall=57.4s
TOI continue 14 date=2026-08-31 mode=interest_news watch=no news=7 wall=59.9s
TOI OK start=2026-08-15 end=2026-08-31 horizon=2026-08-31 steps=14 news_stops=7 news_continues=7 watches=6 roundups=0 followed=ENG-MUN1,ESP-RMA1 wall=59.9s
```

Regression suite (`gd-tools test tests/test_league_auto_advance.gd`):

```text
[OK] All 16 test(s) passed.
```

Impacted suites (`tests/test_league_advance_date.gd`, `tests/test_league_auto_advance.gd`,
`tests/test_league_busy.gd`, `tests/test_league_interest_news.gd`,
`tests/test_league_surface.gd`, `tests/test_ui_league_drawer.gd`):

```text
[OK] All 155 test(s) passed.
```

PR #1778 required checks all passed (static-lints, constraints-lint, tests,
build, e2e-smoke, ux-vlm, ai-bench-report); auto-merge squash landed as
`25ce8f00`.

### Screenshot

![league hub](images/ux-pr1778-league-hub.png)

## Notes

- Unit regressions cover resume from hub, `interest_news`, `report`, `cups`,
  `cup`, `bracket`, `europe` and `conmebol`, plus the internal stop-and-wait
  path.
- The resume protocol is recorded in [DR-20261215-03](dr-20261215-03) and the
  Season Auto advance table.
