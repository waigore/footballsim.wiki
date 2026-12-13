# Evidence — issue #1639

- Issue: https://github.com/waigore/footballsim/issues/1639
- PRs: #1649 (merged)
- Platform(s): desktop + phone layout suites

## Expected

Right-aligned `YOU ARE SEEING THIS` band on Hub, Results, ToI News and
Transfers whenever Auto advance is effective; club-grouped reasons with flags
and clickable Team Wiki links; truthful post-`STOP` and manual-visit copy.

## Proof

```text
gd-tools test tests/test_league_reason.gd
6 passed: visibility rule, hub club, stopped copy, news grouping, manual
fallback, pill toggle + club door hit.
```
