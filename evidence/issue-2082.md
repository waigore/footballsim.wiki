# Evidence — issue #2082

- Issue: https://github.com/waigore/footballsim/issues/2082
- PRs: https://github.com/waigore/footballsim/pull/2118 (chain layers and leaf; open, split to chain-only)
- Platform(s) exercised: Linux headless (shared sim code; desktop and mobile use the same code)

## Expected
`LeagueSeason` becomes a six-layer inheritance chain (core, clock, state door, interest, report, thin leaf). Every non-leaf layer owns real production methods, the leaf keeps two public entry points, boot and the domain test fixtures accept/return `LeagueSeasonCore` (or a higher chain layer), all existing callers keep working, and a focused unit check proves the chain inheritance.

## Proof
### Logs
```text
$ gd-tools test --timeout 240 tests/test_league_season.gd
[OK] All 28 test(s) passed.

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1035 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words.

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 7 files (max 64), 533 churn (max 2880), 15 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gh pr view 2118 --json statusCheckRollup
static-lints pass · constraints-lint pass · build pass · ux-vlm pass · e2e-smoke pass
tests: 347 passed, 1 failed — test_season_rollover process timed out after 240s
```

## Notes
- The six chain files are `scripts/sim/league/league_season_core.gd`, `league_season_clock.gd`, `league_season_state_door.gd`, `league_season_interest.gd`, `league_season_report.gd`, and the thin leaf `league_season.gd`.
- The new season-suite check verifies `LeagueSeason.new()` is every layer, each layer constructs, and the shared `active` / `COMPETITION_ORDER` roots stay in sync.
- `fixtures_of()` is retired (it had no remaining callers).
- PR #2118 is scoped to the chain-only change (15 impacted suites, the same set as the earlier green #2092 PR). Boot widening and the #2119/#2120 domain-fixture widening are split out into follow-up PRs so tier-1 stays inside its 8-minute budget. The #2120 commit had not landed because its stacked base branch was deleted mid-stack; that change will be reopened against main after the chain lands.
- Tier-1 currently fails only on the pinned `test_season_rollover` suite exceeding the 240 s per-suite timeout (the other 347 tests pass, and a rerun showed the same timeout). Remaining tasks — boot + fixture widening follow-ups, green tier-1, merged PRs — are still open; the issue stays `todo`.
- Pages rest on the same shared sim code; no platform-specific paths changed.

## For agents
- Refs #2082; parent #2077. Current PR #2118 (chain-only). Follow-ups: boot widening (`scripts/sim/league/league_season_boot.gd`) and domain-fixture widening (`tests/support/friendlies_fixture.gd`, `market_fixture.gd`, `rollover_fixtures.gd`).
- Acceptance: six chain files ≤400 lines / ≤25 methods; leaf public methods 2; fixtures accept `LeagueSeasonCore` and return `LeagueSeasonReport` where callers infer season methods; `league_season.gd` hub pin untouched until #2085.
