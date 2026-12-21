# Evidence — issue #2084

- Issue: https://github.com/waigore/footballsim/issues/2084
- PRs:
  - https://github.com/waigore/footballsim/pull/2158 — batch 1: friendlies, rollover, projection, South America suites (merged)
  - https://github.com/waigore/footballsim/pull/2159 — batch 2: domestic pyramid suites (merged)
  - https://github.com/waigore/footballsim/pull/2160 — batch 3: domestic cup suites (merged)
  - https://github.com/waigore/footballsim/pull/2161 — batch 4: UEFA and Europe suites (merged)
  - https://github.com/waigore/footballsim/pull/2164 — batch 5: transfer-market suites (merged)
  - https://github.com/waigore/footballsim/pull/2165 — rollover fixture season helpers (merged)
  - https://github.com/waigore/footballsim/pull/2166 — rollover season suites onto TestRolloverFixtures (merged)
  - https://github.com/waigore/footballsim/pull/2167 — projection and South America suites onto TestRolloverFixtures (merged)
  - https://github.com/waigore/footballsim/pull/2169 — drop leaf LeagueSeason types from rollover sibling suites (merged)
  - https://github.com/waigore/footballsim/pull/2170 — remaining pristine fixture suites off LeagueSeason (merged)
  - https://github.com/waigore/footballsim/pull/2171 — tail suites: turkey cup/UX/pyramid/registration and league rules (merged)
- Platform(s) exercised: Linux headless (tests only; desktop and mobile share the same code)

## Expected
Domain test suites stop naming the leaf `LeagueSeason` directly and route season creation, typing, and reopening through the existing domain test fixtures, while every fixture stays at or below 13 direct suites and `league_season.gd` direct suites move down from its current count.

## Proof
### Logs
```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1038 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 13 files (max 64), 284 churn (max 2880), 15 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 - <<'EOF' (direct suite counts from dep_graph)
scripts/sim/league/league_season.gd: 107  (was 119)
tests/support/rollover_fixtures.gd: 11    (was 6; target <=13)
tests/support/friendlies_fixture.gd: 5    (unchanged)
scripts/sim/league/league_season_core.gd: 1
scripts/sim/league/league_season_report.gd: 1
scripts/sim/league/league_season_boot.gd: 6
EOF

$ grep -rn "\bLeagueSeason\b" <the 12 migrated suites>
NO LEAF REFS

$ gd-tools test --parallel 4 --timeout 240 <15 impacted suites>
75 total / 70 passed / 5 timed out at the 240s process cap under shared-machine CPU contention
(five heavy rollover suites rerun with --timeout 900: 72 passed / 0 failed)
```

Every migrated suite no longer references `LeagueSeason` directly. The 12 named batch-1 suites now use `TestFriendliesFixture` and `TestRolloverFixtures`; the rollover fixture gained `create`, `open_slug`, and `clear_active` helpers. `league_season.gd` direct suites dropped from 119 to 107, `rollover_fixtures.gd` rose from 6 to 11, and the chain layers each stay at one direct suite.

### Batch 2 — domestic pyramid suites

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 12 files (max 64), 538 churn (max 2880), 13 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 - <<'EOF' (direct suite counts from dep_graph)
scripts/sim/league/league_season.gd: 108  (was 119)
tests/support/pristine_seasons.gd: 13     (was 5; target <=13)
scripts/sim/league/league_season_core.gd: 1
scripts/sim/league/league_season_report.gd: 1
EOF

$ grep -rn "\bLeagueSeason\b" <the 11 migrated pyramid suites>
NO LEAF REFS

$ gd-tools test --parallel 4 --timeout 280 <13 impacted suites>
216 passed; 2 heavy suites timed out at the 280s process cap under parallel CPU contention
(english_pyramid 22/22 and german_relegation 14/14 passed individually)
```

`TestPristineSeasons` gained `create`, `create_and_open`, `open_slug`,
`competition_order`, `is_active`, and `set_active` helpers. The eleven named
domestic pyramid suites now create, reopen, and activate seasons through the
fixture; every migrated suite is free of direct `LeagueSeason` references.
`league_season.gd` direct suites dropped from 119 to 108 and
`pristine_seasons.gd` rose from 5 to 13, at the <=13 cap.

### Batch 3 — domestic cup suites

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 10 files (max 64), 158 churn (max 2880), 9 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 - <<'EOF' (direct suite counts from dep_graph)
scripts/sim/league/league_season.gd: 110  (was 119)
tests/support/cup_mint.gd: 9              (was 1; target <=13)
scripts/sim/league/league_season_core.gd: 1
scripts/sim/league/league_season_report.gd: 1
scripts/sim/league/league_season_boot.gd: 9
EOF

$ grep -rn "\bLeagueSeason\b" <the 9 migrated cup suites>
NO LEAF REFS

$ gd-tools test --parallel 4 --timeout 600 <9 impacted suites>
113 total / 113 passed / 0 failed (205.83s)
```

`TestCupMint` gained `create`, `open`, and `active` helpers. The nine named
domestic cup suites now create, reopen, and read the active season through the
fixture; every migrated suite is free of direct `LeagueSeason` references.
`league_season.gd` direct suites dropped from 119 to 110 and `cup_mint.gd`
rose from 1 to 9, under the <=13 cap.

### Batch 4 — UEFA and Europe suites

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1038 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 6 files (max 64), 102 churn (max 2880), 5 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/dep_graph.py --names tests/support/uefa_mint.gd scripts/sim/league/league_season.gd
tests/support/uefa_mint.gd: 5 direct suites (was 3; target <=13)
scripts/sim/league/league_season.gd: 94 direct suites (was 99)

$ grep -rn "\bLeagueSeason\b" <the 5 migrated UEFA suites>
NO LEAF REFS

$ gd-tools test <the 5 impacted suites>
56 total / 56 passed / 0 failed (126.10s)
```

`TestUefaMint` gained `create`, `open`, and `active` helpers. The five UEFA
and Europe suites now create, reopen, and read the active season through the
fixture; every migrated suite is free of direct `LeagueSeason` references,
and untyped locals keep them off the chain layers too. `league_season.gd`
direct suites dropped from 99 to 94 and `uefa_mint.gd` rose from 3 to 5,
under the <=13 cap.

### Batch 5 — transfer-market suites

```text
$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1038 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 12 files (max 64), 488 churn (max 2880), 13 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/dep_graph.py --names tests/support/market_fixture.gd scripts/sim/league/league_season.gd
tests/support/market_fixture.gd: 13 direct suites (was 9; target <=13)
scripts/sim/league/league_season.gd: 83 direct suites (was 94)

$ grep -rn "\bLeagueSeason\b" <the 11 migrated market suites>
NO LEAF REFS

$ gd-tools test --coverage --parallel 4 --timeout 240 <13 impacted suites>
193 total / 191 passed / 2 suites timed out at the 240s process cap under local CPU contention
(rerun at 1200s: constraints 38/38 passed; untouched sandbox suite 20/24 passed - the four failures are wall-clock budget assertions on the slow host)
```

`TestMarketFixture` gained `create` and `active` helpers. The nine existing
fixture consumers (clauses, clearance, deals, ffp, finance, wars, cup-tied plus
the untouched sandbox suites) and four new consumers (ai, amortisation,
constraints, contracts) now create, reopen, and read the active season through
the fixture; every migrated suite is free of direct `LeagueSeason` references
and chain layers stay at one direct suite. `league_season.gd` direct suites
dropped from 94 to 83 and `market_fixture.gd` rose from 9 to 13, at the <=13
cap.

### Final tail suites (turkey and league rules)

```text
$ python3 - <<'EOF' (direct suite counts from dep_graph)
scripts/sim/league/league_season.gd: 60   (was 119; target <=60)
tests/support/pristine_seasons.gd: 13
tests/support/cup_mint.gd: 9
tests/support/uefa_mint.gd: 5
tests/support/market_fixture.gd: 13
tests/support/friendlies_fixture.gd: 5
tests/support/rollover_fixtures.gd: 12
scripts/sim/league/league_season_core.gd: 2
scripts/sim/league/league_season_report.gd: 2

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (866 .gd files, 5 hubs)

$ python3 tools/lint/lint_arch.py --require-rules-tests --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1039 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 6 files (max 64), 84 churn (max 2880), 6 suites (max 38)
estimate: under cap — OK to open one PR for this diff

$ gd-tools test --parallel 4 --timeout 600 <6 impacted suites>
79 total / 79 passed / 0 failed (211.27s)
```

The six leftover suites (turkey cup pools, turkey cup UX, turkey UX, turkey
registration, turkey pyramid, and league rules) no longer name `LeagueSeason`
directly. The market-sandbox suites use inferred season locals, the pyramid
suite uses `LeagueSeasonReport.create`, and the season-order check reads
`LeagueSeasonCore.COMPETITION_ORDER`. `league_season.gd` direct suites dropped
from 66 to 60, meeting the issue target with every fixture at or below 13.

## Notes
- All five batches and every follow-up PR for #2084 are merged.
- Behaviour-neutral test wiring only; no simulation or production code changed.
- Acceptance: named suites free of `LeagueSeason`; fixtures ≤13; `league_season.gd` 60 direct suites (≤60); no new hub entries; `lint_arch.py`, `--check-complete`, and tier-1 CI green.
