# Evidence — issue #1358 (academy roster, intake, promotion, eligibility)

- Issue: https://github.com/waigore/footballsim/issues/1358
- PRs: https://github.com/waigore/footballsim/pull/1418
- Platform(s) exercised: Linux desktop (headless suite)

## Expected

Season 0 saves boot with academy cohorts; rollover intake stays in
`roster = 'academy'` scoped to the finishing hemisphere; academy players never
reach a senior XI, squad, registration, 25 slot, wage bill, shortlist or free
agent pool; promotion (AI 17 / god 16) flips atomically once with a contract and
registration and keeps `homegrown_club_id`; unpromoted 21-year-olds graduate to
free agency.

## Proof

### Logs

```text
gd-tools test tests/test_academy_promotion.gd tests/test_academy_ui.gd
All 27 test(s) passed.

python3 tools/constraints/check.py --domain development --check --plants
7 predicates, 7 with tiers, 0 deferred, 10 plants, 1 controls, 0 alloy maps
```

Every senior-facing query filters `roster = 'senior'`; `PLRepository.academy`
reads the youth pool; `LineupSelection.write` and `LineupEligibility` never touch
academy rows; a deal or loan on an academy player refuses with `academy_player`.

## Notes

The Academy hub screenshot in [issue-1360](evidence/issue-1360) shows the youth
table rendering live from this roster.
