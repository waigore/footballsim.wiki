# Evidence — issue #1637

- Issue: https://github.com/waigore/footballsim/issues/1637
- PRs: pending
- Platform(s): desktop + phone layout suites

## Expected

CREATE SEASON opens one setup step before Today's Fixtures; nation/league
browse, quick search, multi-select, per-club alerts, Auto advance toggle,
`START SEASON`/`SKIP`, and `BACK` abandon confirm. `setup_done` re-opens the
step once after a force-quit.

## Proof

```text
gd-tools test tests/test_league_setup.gd
6 passed: entry/start, browse filters, alerts persist, abandon confirm,
phone tabs, mid-save Interest toggle.
```
