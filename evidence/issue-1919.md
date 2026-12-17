# Evidence — issue #1919

- Issue: https://github.com/waigore/footballsim/issues/1919
- Sub-issues: https://github.com/waigore/footballsim/issues/1920 · https://github.com/waigore/footballsim/issues/1921
- PRs: https://github.com/waigore/footballsim/pull/1932 (data) · https://github.com/waigore/footballsim/pull/1933 (UX, stacked)
- Platform(s) exercised: headless Linux test runs; layout contracts covered at 1600×900, 730×411 and 360×640 in unit layouts (no live screenshots captured in this run).

## Expected
Today's Fixtures, Results and Match Report surface up to three whole-day headline cards and at most one sub-line storyline tag per qualifying row, Suggest Watches additively arms top picks from matchweek one, and every competitive Match Report shows a 1–2 line Match Story header; friendlies, forfeits and voids emit none. Formal `storyline` checks (C-STORY-01..12) prove truthfulness, priority, headline bounds, determinism and friendly exclusion; wiki and Design Record updated.

## Proof

### Logs
```text
python tools/constraints/run_constraints_lint.py
All 33 domains and the cross-domain pass passed.
storyline: 12 predicates, 12 with tiers, 0 deferred

gd-tools test tests/test_match_storylines.gd tests/test_storyline_constraints.gd tests/test_matchday_storylines_ui.gd
[OK] All 20 test(s) passed.

gd-tools test (new + impacted data suites)
[OK] All 249 test(s) passed.

gd-tools test (new + impacted UI suites)
[OK] All 288 test(s) passed.

python tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

lint_pr_size.py --estimate
data PR: 21 files, 2410 churn, 19 suites — under cap
UX PR: 23 files, 873 churn, 27 suites — under cap

Other gates: fn-size, SQL-loop, query-ceiling, entity-doors, UI palette/canvas,
no-comments, docs-word, sticky-head, data-id, market-row and UX catalogue pass.
```

## Notes
- Design Record: [DR-20261217-01](dr-20261217-01).
- Wiki updates: Season (`Matchday storylines`), UX — League season (`Storyline cues` plus Hub/Roundup/Report rows and Flow), Storyline constraints, Constraints registry, Design Records, Design Changelog.
- Data PR #1932 carries the scorer, shared derby catalogue (46 verified pairs listed in the issue table), Suggest Watches upgrade and formal `storyline` domain. UX PR #1933 carries the headline strips, row tags, hint feedback and Match Story header.
