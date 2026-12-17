# Evidence — issue #1919

- Issue: https://github.com/waigore/footballsim/issues/1919
- Sub-issues: https://github.com/waigore/footballsim/issues/1920 · https://github.com/waigore/footballsim/issues/1921
- PRs: https://github.com/waigore/footballsim/pull/1932 (data, merged) · https://github.com/waigore/footballsim/pull/1934 (UX, merged; replaces the feature-branch-only squash #1933)
- Platform(s) exercised: headless Linux tests plus live 1600×900 captures for league-hub and match-report; layout contracts also covered at 730×411 and 360×640.

## Expected
Today's Fixtures, Results and Match Report surface up to three whole-day headline cards and at most one sub-line storyline tag per qualifying row, Suggest Watches additively arms top picks from matchweek one, and every competitive Match Report shows a 1–2 line Match Story header; friendlies, forfeits and voids emit none. The pre-season window stays dark. Formal `storyline` checks (C-STORY-01..12) prove truthfulness, priority, headline bounds, determinism and pre-season exclusion; wiki and Design Record updated.

## Proof

### Screenshots
![league hub](images/ux-pr1934-league-hub.png)
![match report](images/ux-pr1934-match-report.png)

### Logs
```text
python tools/constraints/run_constraints_lint.py
All 33 domains and the cross-domain pass passed.
storyline: 12 predicates, 12 with tiers, 0 deferred

gd-tools test tests/test_match_storylines.gd tests/test_storyline_constraints.gd tests/test_matchday_storylines_ui.gd
[OK] All 20 test(s) passed.

gd-tools test (new + impacted data suites)
[OK] All 249 test(s) passed.

PR #1934 final CI on merged main state:
tests pass, e2e-smoke pass, ux-vlm pass, constraints-lint pass, static-lints pass, build pass.

lint_pr_size.py --estimate
data PR: 21 files, 2410 churn, 19 suites — under cap
UX PR: 23 files, 898 churn, 22 suites — under cap
```

## Notes
- Design Record: [DR-20261217-02](dr-20261217-02).
- Wiki updates: Season (`Matchday storylines`), UX — League season (`Storyline cues` plus Hub/Roundup/Report rows and Flow), Storyline constraints, Constraints registry, Design Records, Design Changelog.
- Data PR #1932 carries the scorer, shared derby catalogue (all verified pairs listed in the issue table), Suggest Watches upgrade and formal `storyline` domain. UX PR #1934 carries the headline strips, row tags, hint feedback and Match Story header; it also keeps the whole pre-season window dark and re-pins the seeded competition count for the Turkish seed.
- Existing saves work with no schema migration; all reads are on-demand from existing tables with per-day caching.
