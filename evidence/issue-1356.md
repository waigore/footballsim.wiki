# Evidence — issue #1356 (player development and academies container)

- Issue: https://github.com/waigore/footballsim/issues/1356
- PRs: https://github.com/waigore/footballsim/pull/1395, https://github.com/waigore/footballsim/pull/1388, https://github.com/waigore/footballsim/pull/1418, https://github.com/waigore/footballsim/pull/1438, https://github.com/waigore/footballsim/pull/1449, https://github.com/waigore/footballsim/pull/1452
- Platform(s) exercised: Linux desktop + phone (touch) plus headless suites

## Expected

Every player grows and declines on a deterministic seeded monthly curve; youth
stage in a separate academy roster with club grades; the encyclopedia shows the
growth curve and the club page an Academy hub with a god `PROMOTE` door; the
`development` formal domain passes CI; the wiki and Design Record supersede
`DR-20261128-25`.

## Proof

Sub-issue evidence:

| Sub-issue | Page |
|-----------|------|
| #1357 Sim curve, monthly tick, schema | [issue-1357](evidence/issue-1357) |
| #1358 Academy roster, intake, promotion | [issue-1358](evidence/issue-1358) |
| #1359 Player growth curve UI | [issue-1359](evidence/issue-1359) |
| #1360 Club Academy hub UI | [issue-1360](evidence/issue-1360) |
| #1361 Wiki and Design Record supersession | [issue-1361](evidence/issue-1361) |
| #1362 Formal verification | [issue-1362](evidence/issue-1362) |

### Screenshots

Player `DEVELOPMENT` curve (desktop) and club `ACADEMY` hub (desktop, phone) are
in the sub-issue pages above; they render from real save data.

### Logs

```text
python3 tools/constraints/run_constraints_lint.py
All 27 domains and the cross-domain pass passed.

gd-tools test tests/test_development_tick.gd tests/test_development_constraints.gd
All 28 test(s) passed.

gd-tools test tests/test_academy_promotion.gd tests/test_academy_ui.gd tests/test_wiki_development.gd
All 27 test(s) passed.
```

## Notes

Every acceptance bullet is covered by a sub-issue page. Cards move up then down
for a fixed seed across multi-season saves (tick + fuzz suites). Academy players
stay out of senior selectors, 25 slots, wage bills and AI shortlists
(`C-DEV-05`). `DR-20261128-25` reads `superseded by DR-20261208-07`.

The container's acceptance is met. The only split-out item is the deferred
Tier C Alloy model (#1451), opened from the #1362 deferral; Tiers A+B already
pass CI.
