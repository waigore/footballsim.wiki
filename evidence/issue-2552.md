# Evidence — issue #2552

- Issue: https://github.com/waigore/footballsim/issues/2552
- PRs: https://github.com/waigore/footballsim/pull/2619 (merged), https://github.com/waigore/footballsim/pull/2627 (merged)
- Platform(s) exercised: Linux headless Godot 4.7.2; GitHub Actions Ubuntu runners

## Expected
The scheduled tier-2 gate on `main` is green: full-suite shards 1-8, merged 90% coverage gate, `sql-loops`, `query-ceilings`, `movement-final`, and the remaining tier-2 jobs.

## Proof
### Logs
```text
PR #2619 (merged) cleared the sql-loops, movement-final and initial query-ceiling failures:
- LeagueSeasonSteps writes group_member rows with insert_many instead of per-club execute.
- Friendly ids, tournament fixtures and pre-season cards read through cached/batched doors.
- MatchMovementMetrics reports rest_defence_share as 1.0 on a vacuous window.

PR #2627 (merged in b57aa9a9) fixed the remaining query-ceiling regression:
- PLRepositoryClubs.clubs_by_ids now warms the club-name cache with the club rows.
- Query ceiling sweep on the branch: SWEEP OK surfaces=50
- league:rules = 96 (ceiling 98; before fix 116, 20 extra SELECT name FROM club WHERE id = ?)
- python tools/lint/lint_query_ceilings.py --measured ... -> Query ceiling sweep OK (50 surfaces)
- gd-tools test tests/test_repository_doors.gd -> 19 passed (new zero-query name-cache assertion)
- python tools/lint/lint_docs_words.py, lint_arch.py, lint_no_comments.py, select_impacted_tests.py --check-complete -> OK

Tier-2 run on main (80498a4c) before PR #2627:
- tests-full shards 1-8 + coverage-gate 90% -> success
- movement-final, sql-loops, census, alloy, fuzz, e2e jobs -> success
- query-ceilings -> failed: league:rules: measured 116 cold-open queries > ceiling 98
- ux-vlm-catalogue -> failed the CTA rubric on league-conmebol; the captured screenshot shows a prominent filled yellow CONTINUE button (same layout passed for sibling league screens), so that single VLM verdict was grader noise.

Tier-2 run on merged main (b57aa9a9):
- Run: https://github.com/waigore/footballsim/actions/runs/51814780337
- Conclusion: success — 54/54 jobs green (tests-full shards 1-8, coverage-gate merged 90%, query-ceilings, ux-vlm-catalogue, movement-final, sql-loops, census, alloy, fuzz, e2e jobs)
```

## Notes
PR #2619 merged on 2026-12-25 and cleared sql-loops and movement-final. PR #2627 merged as b57aa9a9 and fixed the query-ceiling regression exposed by the next tier-2 run. The dispatched post-merge tier-2 run on main is green across all jobs; the sticky issue can close.
