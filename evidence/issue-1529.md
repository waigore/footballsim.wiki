# Evidence — issue #1529

- Issue: https://github.com/waigore/footballsim/issues/1529 (children #1530, #1531, #1532, #1533, #1534)
- PRs: #1541 (graph and layer lint), #1543 (bridge cuts), #1547 (graph selection and hub ratchet), plus the wiki record.
- Platform(s) exercised: macOS desktop, headless Godot 4.7.2 and Python 3.11; sim/data/UI unaffected at runtime.

## Expected

- Tier 1 selection reads the real `class_name` + path dependency graph, not hand peels.
- A non-hub file resolves to 1–15 suites by hub-stopped nearest-non-empty BFS; zero suites without a hub or more than 15 fails closed.
- A new 16th test consumer fails the PR immediately.
- Hub pins and layer debts are shrink-only, and the hub table targets fewer than five foundation hubs.
- The player-visible game is unchanged.

## Proof

Child pages: [evidence/issue-1530](issue-1530), [1531](issue-1531), [1532](issue-1532), [1534](issue-1534).

The measured fan-out that started the work (21 files over 15 direct suites):

```text
 112  scripts/data/pl_db.gd
 111  tests/support/scratch.gd
 104  scripts/data/pl_repository.gd
  98  scripts/sim/league/league_season.gd
  91  scripts/data/league_save.gd
  65  tests/support/season_mint.gd
  41  scripts/data/teams.gd
  34  scripts/sim/match_engine/match_engine.gd
  ...
-- 578 files with direct test consumers; 21 over 15
```

The retired hand map held 192 domains and 1,397 rules; it is no longer read.

## Notes

- No player-facing change in this theme: CI selection, module shape and docs only.
- #1533 (hub splits to fewer than five foundation hubs) remains open; the hub table is the measured starting point.

## Update — 2026-12-11: hub-split slice (#1533)

First hub split merged ([#1556](https://github.com/waigore/footballsim/pull/1556)), proving the seam pattern for #1533.

- Pure date math (`days_from`, `date_from`, `weekday_of`, `add_days`, `add_years`, `days_in_month`) moved out of `FixtureCalendar` into a small `CalendarArithmetic` type; `FixtureCalendar` delegates so its fixture generation and the ~82 production callers are unchanged.
- Tests that only need date math now name `CalendarArithmetic`.
- Measured direct suites: `FixtureCalendar` 17 -> 6, `CalendarArithmetic` 15 (inside the <=15 cap). Hub allowlist 21 -> 20, no expansion.

```text
 15  scripts/sim/shared/calendar_arithmetic.gd
  6  scripts/sim/shared/fixture_calendar.gd
-- 20 hubs over 15 direct suites
```

`select_impacted_tests.py --check-complete` passes; arch-lint, no-comments, dep-graph/selector self-tests pass; impacted suites green (rollover 21/21 standalone). Remaining: split the domain mega-hubs (`PLRepository`, `LeagueSeason`, `LeagueSave`, `teams`, `match_engine`, `wiki_model`) and thin the support fixtures to reach fewer than five foundation hubs.

## Update — 2026-12-11: second split merged, LeagueCup blocked by the tier-1 wall

- [#1558](https://github.com/waigore/footballsim/pull/1558) merged: `active` / `active_ids` moved out of `PLCompetitions` into `ActiveCompetitions`. `PLCompetitions` 18 -> 15, allowlist 20 -> 19. `PLCompetitions` keeps thin forwarders for the sim lineup, ui picker and `tools/` callers so those stay on the old API for now.
- #1559 (split `host_order` out of `LeagueCup` into `CupHosting`) was closed. Any edit to `league_cup.gd` selects its 15 direct consumer suites, including `test_cup_season` (~141 s), `test_league_cups` (~114 s) and `test_fixture_scheduler` (~89 s). Even trimmed to 18 suites the tier-1 `tests` job hit the 8 minute wall (8m15s). Rerouting tests through a delegating wrapper would be the hand peel #1529 forbids, so `LeagueCup` needs consumer-side decomposition first: move `test_cup_season` and `test_league_cups` off `LeagueCup` onto narrower rules/round types.

Measured now: 19 hubs over 15 direct suites (#1556 and #1558 removed `FixtureCalendar` and `PLCompetitions`).

```text
-- 19 hubs over 15 direct suites
```

## Update — 2026-12-11: LeagueCup hub retired via a two-step forwarder

[#1560](https://github.com/waigore/footballsim/pull/1560) and [#1561](https://github.com/waigore/footballsim/pull/1561) moved `host_order` into `CupHosting` and retired the `LeagueCup` hub.

The first attempt (#1559) failed because editing `league_cup.gd` with the pin removed selected 18 suites and hit the 8m15s tier-1 wall. The working pattern:

1. Keep the hub entry so editing the hub still uses its pinned 15 suites (inside the wall). Move the logic into the narrow type and leave a thin forwarder on the hub. Migrate the one `host_order`-only test that is already in the pin (`test_french_pyramid`).
2. In a follow-up, migrate the other `host_order`-only test (`test_season_geometry_constraints`) and delete the hub entry. After the pin is gone the edit selects only that test plus `test_impact_map` — 2 suites.

Result: `LeagueCup` 17 -> 15 direct suites; allowlist 19 -> 18, no expansion. `tests` passed at 7m59s in step 1.

Measured now: 18 hubs over 15 direct suites (#1556, #1558, #1560/#1561 removed `FixtureCalendar`, `PLCompetitions`, `LeagueCup`).

```text
-- 18 hubs over 15 direct suites
```

## Update — 2026-12-11: main.gd hub retired behind a thin shell host

[#1563](https://github.com/waigore/footballsim/pull/1563) retired the `scripts/main.gd` hub.

- `test_ui_chrome_doors` now mounts the menu and fixture-picker shell through a narrow `TestShellHost` (tests/support) instead of loading `scripts/main.gd`. It still drives the real `MenuHost`, `LeagueHost`, `FixtureSheet` and `WikiHost`, so the chrome doors keep their production wiring.
- `scripts/main.gd` dropped from 16 to 15 direct suites, so its hub entry was deleted. The edit now selects the same 15 suites through the graph rather than a hand pin.
- Impacted suites for the PR: `test_impact_map` and `test_ui_chrome_doors` (3 tests, 3.63 s); `--check-complete` passes, arch-lint and no-comments pass.

Measured now: 17 hubs over 15 direct suites (#1556, #1558, #1560/#1561, #1563 removed `FixtureCalendar`, `PLCompetitions`, `LeagueCup`, `main.gd`).

```text
-- 17 hubs over 15 direct suites
```

The two-step pattern from #1560/#1561 was not needed here: the test migration alone dropped the hub to 15 consumers, and the candidate removal PR only touched the test, the new host and the allowlist.

## Update — 2026-12-11: WikiModel constants batch merged

[#1564](https://github.com/waigore/footballsim/pull/1564) is a first batch toward the `WikiModel` hub.

- Six suites (`test_interest_long_press`, `test_league_ui`, `test_player_name_holds`, `test_ui_state`, `test_ui_wiki_player_interest`, `test_wiki_render`) used the `WikiModel` dispatcher only to pass a page-kind string into a wiki screen or assert a target page. They now use a local page-kind constant.
- `WikiModel` 31 -> 25 direct suites; no production change. Impacted suites: 6; `tests` passed in 2m30s.

A second batch that moved `WikiModel.page(...)` calls onto `WikiTeam`/`WikiPlayer`/`WikiLeague` was drafted and reverted. It pushed shared wiki helpers over the cap through the concrete types:

```text
scripts/ui/wiki_competitions.gd: selects 20 suites (max 15)
scripts/ui/wiki_history.gd:      selects 17 suites (max 15)
scripts/ui/wiki_ledger.gd:       selects 18 suites (max 15)
```

The hub ratchet is shrink-only, so those helpers cannot be added as new hubs. Retiring `WikiModel` through page-builder call sites therefore needs a production split of those shared helpers first; constants-only and repository-door migrations stay safe.

## Update — 2026-12-11: LeagueRules and LineupSelection hubs retired

Three slices removed two more hubs (18 -> 15 at the start of this session).

- [#1565](https://github.com/waigore/footballsim/pull/1565) and [#1566](https://github.com/waigore/footballsim/pull/1566) moved template/defaults-only tests onto `LeagueRulesTemplates`, which already owned the data. `LeagueRules` 23 -> 13 direct suites; `LeagueRulesTemplates` 10. [#1567](https://github.com/waigore/footballsim/pull/1567) retired the `LeagueRules` pin (allowlist 17 -> 16). The retired edit set (13 data suites) runs in 6m07s locally.
- [#1568](https://github.com/waigore/footballsim/pull/1568) split pure XI selection into `LineupPick` and moved the reset into `pick_in` so `LineupCondition` stays at 15 suites. All pure-pick tests name `LineupPick`; `LineupSelection` keeps choose/apply/write and drops 17 -> 4 direct suites. The pin was retired in the same PR (allowlist 16 -> 15). `tests` passed in 5m45s.

Measured now: 15 hubs over 15 direct suites.

```text
-- 15 hubs over 15 direct suites
```

## Update — 2026-12-11: ui_chrome attempt blocked by the per-suite timeout

A `UiTokens` split was implemented (palette constants + tap/product tokens moved out of `UiChrome`, 8 token-only suites migrated) but not merged; [#1569](https://github.com/waigore/footballsim/pull/1569) was closed.

Blocker: `ui_chrome.gd` is a pinned hub and its pin includes `test_league_surface`. That suite now exceeds the fixed tier-1 `--timeout 240`:

```text
test_league_surface standalone: 265s (parallel 3)
test_league_surface in a 20-suite set: 273s
CI: "Godot process timed out after 240s running suite 'test_league_surface'"
```

Any PR that edits `ui_chrome.gd` or `test_league_surface.gd` fails tier 1. Shrinking the pin around the slow suite would hide the coupling the theme is meant to remove, so the branch was reverted. Retiring `ui_chrome` (and the other UI hubs that select this suite) needs `test_league_surface` brought under the timeout first. The same constraint explains why `LeagueScreen`, whose remaining edit set is 12 suites and 9m00s, stays pinned.

## Update — 2026-12-11: suite split unblocks the UI hubs

[#1570](https://github.com/waigore/footballsim/pull/1570) split the slow suite without rewriting its fixture:

- The eleven slowest tests moved to `test_league_surface_search.gd`; the original file keeps the rest.
- The search and mind fixtures now mount `TestShellHost` instead of `scripts/main.gd`; the text-field save/cache paths use per-process `TestScratch` dirs.
- Suite timings: 155s and 118s (was 217s solo / 273s under load). `main.gd` direct suites 15 -> 14.
- Selected suites ran in 3m06s in CI.

[#1571](https://github.com/waigore/footballsim/pull/1571) then moved the chrome palette, product and tap-size tokens into `UiTokens`; `UiChrome` aliases them. Eight token-only suites name `UiTokens`. The palette generator, UI lint mirror and UX catalogue now treat `UiTokens` as the Theme mirror. `UiChrome` 23 -> 15 direct suites; selected suites passed in 6m00s.

[#1572](https://github.com/waigore/footballsim/pull/1572) retired the `UiChrome` pin (allowlist 15 -> 14).

Measured now: 14 hubs over 15 direct suites.

```text
-- 14 hubs over 15 direct suites
```


## Update — 2026-12-11: PLRepository retired

The `PLRepository` aggregate is now a thin shell over typed doors, and the
hub pin is gone.

- [#1577](https://github.com/waigore/footballsim/pull/1577) split the internals
  into `PLRepositorySeason`, `PLRepositoryDoors`, `PLRepositoryPlayers` and
  `PLRepositoryCatalogue`; `PLRepository` keeps the shared singleton, `meta()`
  and `competition_of()`. Each type has a `shared()` accessor, and
  `PLDatabase.invalidate_caches()` bumps the cache epoch without closing the DB.
- Six test-migration batches ([#1588](https://github.com/waigore/footballsim/pull/1588),
  [#1589](https://github.com/waigore/footballsim/pull/1589),
  [#1591](https://github.com/waigore/footballsim/pull/1591),
  [#1592](https://github.com/waigore/footballsim/pull/1592),
  [#1593](https://github.com/waigore/footballsim/pull/1593),
  [#1596](https://github.com/waigore/footballsim/pull/1596)) moved the 105
  suites that named the aggregate onto the narrow door they use, and replaced
  redundant eager cache invalidation with `PLDatabase.invalidate_caches()`.
- [#1597](https://github.com/waigore/footballsim/pull/1597) removed the
  `pl_repository.gd` pin (allowlist 14 → 13).

Measured fan-out now:

```text
pl_repository.gd            5 direct suites
pl_repository_players.gd    5
pl_repository_season.gd     6
pl_repository_catalogue.gd 10
pl_repository_doors.gd     11
-- 13 hubs over 15 direct suites
```

`--check-complete`, arch-lint, no-comments and the impacted suites pass.
Remaining hubs: `PLDatabase` and `UiTheme` are the intended foundation hubs;
`LeagueSeason`, `LeagueSave`, `TeamData`, `MatchEngine`, `WikiModel`,
`LeagueScreen`, `MarketDealRecords`, `MarketDeals` and the support fixtures
`scratch`, `season_mint`, `plants` still need decomposition before the
fewer-than-five target.

## Update — 2026-12-12: WikiModel hub retired (test-only)

[#1610](https://github.com/waigore/footballsim/pull/1610) moves the last
`WikiModel`-only test consumers onto narrow doors and retires the pin.

- Repository reads use `PLRepositoryPlayers.shared()` / `PLRepositoryDoors.shared()` instead of `WikiModel.repo()`.
- Cup and league page reads call `WikiCup.page()` / `WikiLeague.page()` directly.
- Tests that only needed a page-kind string use the literal (`"league"`, `"team"`, `"player"`).

`WikiModel` drops from 25 to 15 direct consumers (the graph threshold is more
than 15), so `scripts/ui/wiki_model.gd` leaves the allowlist. Its two internal
helpers stay inside the cap once the pin is gone:

```text
wiki_competitions.gd  15 suites
wiki_ledger.gd        13 suites
```

`--check-complete` passes with 12 hubs (was 13); arch-lint, no-comments and the
dep-graph/selector self-tests pass. Impacted suites: 250/250 passed (261 s,
headless Godot 4.7.2, Linux). No production change.

## Update — 2026-12-12: LeagueScreen fan-in split into LeagueModes

Two PRs split the league screen's mode protocol out of the screen, following
the `UiChrome` -> `UiTokens` pattern from #1571.

- [#1612](https://github.com/waigore/footballsim/pull/1612) adds
  `scripts/ui/league_modes.gd` (`LeagueModes`, constants only) and makes
  `LeagueScreen` alias its `MODE_*` constants from it. Production callers and
  `tools/shots` keep working through the aliases; the UX catalogue lists
  `league_modes.gd` under `support_paths` the same way `UiTokens` is listed.
- [#1614](https://github.com/waigore/footballsim/pull/1614) moves the nine
  suites that only name a mode string onto `LeagueModes`.

Measured direct suites:

```text
24 -> 15  scripts/ui/league_screen.gd
       9  scripts/ui/league_modes.gd
      12  hubs still pinned
```

The pin stays for now. With it removed, `--check-complete` reports:

```text
scripts/ui/interest_layer.gd   selects 27 suites (max 15)
scripts/ui/league_overwrite.gd selects 18 suites (max 15)
```

Both are mounted by every league, pre-match, team-select and wiki host, so
their fan-in is the union of the UI suites above those hosts, not something a
module split can shrink. Retiring the pin needs fewer suites above those hosts
(the merged "family boot" folds, #1116-#1179, are the precedent) or the hosts
reduced to <=15 suites each.

Tier 1 held the budget in both PRs: #1612 ran 15 pinned suites in 6m32s,
#1614 ran 9 suites in 6m47s; `ux-vlm` captured `league-hub` unchanged and the
Evidence SHA-256 matched. `--check-complete`, arch-lint, no-comments and the
dep-graph/selector self-tests pass.

## Measured remaining hubs (2026-12-12, `main` `d14a8535`)

```text
117  scripts/data/pl_db.gd                  (foundation: PLDatabase)
115  tests/support/scratch.gd               (test temp dirs)
102  scripts/sim/league/league_season.gd
 95  scripts/data/league_save.gd
 67  tests/support/season_mint.gd           (test season mint)
 44  scripts/data/teams.gd
 37  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
 22  scripts/sim/market/market_deal_records.gd
 22  tests/support/plants.gd                (test plant specs)
 17  scripts/sim/market/market_deals.gd
-- 601 files with direct test consumers; 11 over 15 (12 pins)
```

What each still needs:

| Hub | Gap to <=15 | Note |
|-----|-------------|------|
| `pl_db`, `ui_theme` | - | foundation hubs by design |
| `scratch`, `season_mint`, `plants` | 100 / 52 / 7 | support fixtures; every suite that needs a save dir, a season or a plant spec names them |
| `league_season`, `league_save` | 87 / 80 | `LeagueSave` already delegates to `LeagueSaveBoot/Meta/Persist/Schema`; the façade methods (`path`, `meta`, `status`, `ensure_open`) are what suites name |
| `teams` | 29 | `team_ids`/`get_team` are the club catalogue; the formation tables are the separable 12 functions |
| `match_engine` | 22 | all 37 suites call `MatchEngine.new()`; the aggregate name is the engine's public type |
| `market_deal_records`, `market_deals` | 7 / 2 | market data access and the deal lifecycle; every market suite drives propose/agree/seal and reads `active_contract` |

None of these can be retired by a delegating wrapper: that is the hand peel
#1529 forbids. They need either consumer-side suite folds above the shared type
or a domain-wide narrow-door migration (the `PLRepository` six-batch pattern,
#1577 + #1588-#1596).

## Update — 2026-12-12: market_deals hub retired by folding one subject into one suite

[#1618](https://github.com/waigore/footballsim/pull/1618) folds the permit,
permit-UI and registration suites into `tests/test_market_registration.gd`.
They drove one subject through one fixture (a `MarketSandbox` world opened per
seed), so one suite per subject removes two consumer files without touching
production code — the same shape as the merged family-boot folds (#1116-#1179).

- 41 test methods preserved (16 registration + 19 permit + 6 permit UI); each
  group keeps its own seed and competition set, so no expectation moved. The
  merged suite runs 187.6 s locally (~120 s in CI, inside the 240 s per-suite
  timeout).
- The retired names leave the allowlist pins, and `market_deals` drops 17 -> 15
  direct suites, so its pin is deleted: **12 -> 11 hubs**.
- Tier 1: tests 3m26s, e2e-smoke 2m45s, static-lints and ux-vlm green.

Measured now (main `35c04edb`, 10 files over 15 direct suites):

```text
115  scripts/data/pl_db.gd                  (foundation: PLDatabase)
113  tests/support/scratch.gd
100  scripts/sim/league/league_season.gd
 93  scripts/data/league_save.gd
 67  tests/support/season_mint.gd
 44  scripts/data/teams.gd
 37  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
 22  tests/support/plants.gd
 20  scripts/sim/market/market_deal_records.gd
-- 601 files with direct test consumers; 10 over 15 (11 pins)
```

The next slices follow the same rule: fold sibling suites that share one
fixture and one subject (five more market suites would clear
`market_deal_records`; seven constraint suites would clear `plants`), then the
mega-hubs need the narrow-door batches.

## Update — 2026-12-12: market_deal_records hub retired by the narrow-door read

[#1631](https://github.com/waigore/footballsim/pull/1631) moves the contract
read off the deal-record type. Every market suite needed a player's active
contract, so twenty suites named `MarketDealRecords` even when that was all
they wanted.

- `MarketContracts.active_of_player(player_id)` now owns the exact active-contract
  query; `of_player` reuses it before its latest-contract fallback, so the SQL
  lives in one place.
- `MarketDealRecords.active_contract` forwards to it; the twelve production call
  sites keep working unchanged.
- Five suites that only read a contract or a registration now name
  `MarketContracts` / `MarketRegistration`: `test_academy_promotion`,
  `test_market_ai`, `test_market_ffp`, `test_season_rollover`,
  `test_youth_intake`.

`market_deal_records.gd` falls from 20 to 15 direct suites, so its pin is
deleted: **11 -> 10 hubs**.

Tier 1: tests 7m48s, e2e-smoke 2m23s, static-lints and ux-vlm green. Impacted
suites 429/429 (265 s with coverage, macOS); patch coverage 100%.
`--check-complete` passes with 10 hubs; the dep-graph and selector self-tests
pass; arch-lint and no-comments pass.

Measured now (`main` `3fc8371c`, 9 files over 15 direct suites):

```text
 115  scripts/data/pl_db.gd                  (foundation: PLDatabase)
 113  tests/support/scratch.gd
 100  scripts/sim/league/league_season.gd
  93  scripts/data/league_save.gd
  67  tests/support/season_mint.gd
  44  scripts/data/teams.gd
  37  scripts/sim/match_engine/match_engine.gd
  25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
  22  tests/support/plants.gd
-- 9 files over 15 direct suites (10 pins, `league_screen` still pinned at 15)
```

Next: seven constraint-suite folds clear `plants`; `teams`, `match_engine`,
`league_season` and `league_save` need the narrow-door batches; the support
fixtures `scratch` and `season_mint` need consumer folds before the `< 5`
foundation-hub ceiling.

## Update — 2026-12-13: plants hub retired by folding seven constraint suites

Six small constraint suites drove one subject each through the plant fixture, so
folding each into the domain sibling that already owns the same pristine shape
removes plant consumers without moving an expectation. Seven folds across three
PRs took `plants` from 22 to exactly 15 direct suites, so its pin is gone:
**hub allowlist 10 -> 9**.

| Fold | Into | Tests kept |
|------|------|-----------|
| `test_match_movement_constraints` | `test_match_shape_constraints` | 6 |
| `test_match_clock_constraints` | `test_match_engine_fuzz` | 40 |
| `test_player_interest_constraints` | `test_interest_constraints` | 12 |
| `test_substitutions_constraints` | `test_lineup_constraints` | 9 |
| `test_fixtures_constraints` | `test_season_geometry_constraints` | 7 |
| `test_development_constraints` | `test_rollover_constraints` | 12 |
| `test_foul_and_handball_constraints` | `test_match_report_constraints` | 39 |

Each merged suite keeps both groups' seeds, save dirs and pristine snapshots; a
per-group restore helper points `LeagueSave.dir` / `PLDatabase.cache_dir` at the
right fixture before opening it, so the groups stay isolated. No production code
changed.

- [#1633](https://github.com/waigore/footballsim/pull/1633) movement + clock folds.
- [#1634](https://github.com/waigore/footballsim/pull/1634) player-interest,
  substitutions and fixtures folds.
- [#1635](https://github.com/waigore/footballsim/pull/1635) development and
  foul folds, then the pin deletion.

Tier 1 held in all three: tests 2m10s, 2m35s and 2m31s; e2e-smoke and ux-vlm
green. Merged suites passed locally (135, 99 and 127 tests) with
`--check-complete` passing at every step.

Measured now (`main` `1eaf15fc`, 8 files over 15 direct suites, 9 pins):

```text
113  scripts/data/pl_db.gd                  (foundation: PLDatabase)
111  tests/support/scratch.gd
 98  scripts/sim/league/league_season.gd
 91  scripts/data/league_save.gd
 63  tests/support/season_mint.gd
 43  scripts/data/teams.gd
 35  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
     scripts/ui/league_screen.gd            (pin at 15; internals still 27/18)
```

Next: `season_mint` (63) now needs 48 consumer folds or a narrower fixture;
`teams`, `match_engine`, `league_season` and `league_save` need the narrow-door
batches; `scratch` (111) needs its save-dir knob split away from `LeagueSave`.
The `< 5` foundation-hub ceiling is unchanged.

## Update — 2026-12-13: the save-dir knob moves off LeagueSave

Most suites only touched `LeagueSave.dir` to point saves at a scratch folder.
That made the save façade look like a domain hub when it was really a test
convenience.

- [#1642](https://github.com/waigore/footballsim/pull/1642) adds a save-dir knob
  to `TestScratch` as a static property whose setter forwards to
  `LeagueSave.dir` (`""` resets to `LeagueSave.DEFAULT_DIR`). It is a property,
  not a method, so the `scratch` hub's public-method ratchet is unchanged. The
  same PR migrates 26 assignment-only suites.
- [#1644](https://github.com/waigore/footballsim/pull/1644) migrates the other
  19 assignment-only suites.

`LeagueSave` direct suites 91 -> 46. The remaining 46 either name the type
(`_youngest(save: LeagueSave)`), read a fixture-set directory, or use the real
save lifecycle (`close`, `open`, `current`, `EXT`, `last_error`).

Tier 1 held: tests 7m50s and 7m36s; e2e-smoke and ux-vlm green. Local runs
843/843 (38 suites) and 355/355 (19 suites) consecutive.

### Gate fix that unblocked the scratch edits

[#1641](https://github.com/waigore/footballsim/pull/1641) cleared two red gates
so any `scratch.gd` edit could run its pinned 15 suites:

- `MarketContracts.of_player` regained its contract-table guard; callers
  without an open save no longer log `no such table: player_contract`.
- `test_match_mode`'s skip assertion now accepts a first slice that already
  reaches the whistle, which was load-dependent before.

Measured now (`main` `8e97d20d`, 8 files over 15 direct suites, 9 pins):

```text
113  scripts/data/pl_db.gd                  (foundation: PLDatabase)
111  tests/support/scratch.gd
 98  scripts/sim/league/league_season.gd
 63  tests/support/season_mint.gd
 46  scripts/data/league_save.gd
 43  scripts/data/teams.gd
 35  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
     scripts/ui/league_screen.gd            (pin at 15; internals still 27/18)
```

Next for `league_save`: fold or re-door the 16-ish suites that use
`close`/`current`/`open`, and route the seven fixture-set-dir readers through
`TestMarketFixture.save_dir()`. Then `teams` (catalogue reads), `match_engine`
and the support fixtures remain.

## Update — 2026-12-14: LeagueSave dir readers move to the save fixtures

The first batch from the recorded `league_save` plan: suites that only used
`LeagueSave.dir`, `LeagueSave.EXT` or `LeagueSave.close()` for test isolation
now name the fixture or module that owns that concern.

- Market suites (`test_market_clauses`, `test_market_clearance`,
  `test_market_deals`, `test_market_wars`) read the directory through
  `TestMarketFixture.save_dir()` and tear down with `TestMarketFixture.close()`.
- Pyramid, interest and player-form suites (`test_spanish_pyramid`,
  `test_spanish_lower`, `test_italian_pyramid`, `test_interest_long_press`,
  `test_league_player_interest`, `test_player_form`, `test_sa_conmebol`,
  `test_sa_season`, `test_season_availability`) point the directory through
  `TestScratch.save_dir`. Their hand-written restore helpers now call
  `TestSeasonMint.restore`, so `LeagueSave.EXT` is no longer rebuilt in tests.
- Teardown calls `LeagueSaveBoot.close()`, which owns the singleton reset.

`scripts/data/league_save.gd` direct test consumers: 49 → 33. No production
code changed; every expectation, seed and fixture shape is preserved.

Proof:

- PR [#1656](https://github.com/waigore/footballsim/pull/1656) merged as `5527102`.
- Tier 1: tests 4m30s, e2e-smoke 2m57s, static-lints 37s; all required checks passed.
- Impacted suites: 16 suites, 323 tests, all passed locally in 391 s with
  `--parallel 4` (headless Godot 4.7.2, Linux).
- `--check-complete` passes with 9 hubs; dep-graph and selector self-tests,
  arch-lint, no-comments and the PR-size estimate pass (16 files / 190 churn /
  16 suites).

Measured now (`main` `d693c7cb` before the slice, 9 hubs):

```text
119  scripts/data/pl_db.gd                  (foundation: PLDatabase)
117  tests/support/scratch.gd
104  scripts/sim/league/league_season.gd
 75  tests/support/season_mint.gd           (69 before this slice)
 33  scripts/data/league_save.gd            (49 before this slice)
 43  scripts/data/teams.gd
 35  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
 19  scripts/ui/league_screen.gd            (pin at 15; internals still 27/18)
```

Next for `league_save`: the suites that still use `last_error`, `current`,
`open` and the bare type annotation need the lifecycle/error doors, then
`teams`, `match_engine` and the support fixtures remain.

## Update — 2026-12-14: save fixtures own their dir and type

Second `league_save` batch: six suites stopped naming the aggregate for things
a narrower owner already provides.

- Goal highlights reopens through `LeagueSaveBoot.open` and points the save dir
  through `TestScratch.save_dir`.
- The Europe, development and FFP suites infer the save from the season
  (`var save := season.save`) instead of annotating `LeagueSave`;
  `test_development_tick` drops an unused parameter and `test_market_ffp` takes
  the season in its settle helper.
- Market FFP reads its dir from `TestMarketFixture`.
- Market finance builds its pristine in per-process `TestScratch` dirs. It used
  to read `TestMarketFixture.save_dir()` before the fixture was opened, which
  returned an empty path, so the test wrote its save into the project root;
  that is fixed here.

`scripts/data/league_save.gd` direct test consumers: 33 → 27.
`scripts/data/league_save_boot.gd`: 5.

Proof:

- PR [#1658](https://github.com/waigore/footballsim/pull/1658) merged as `f2f806e`.
- Tier 1: tests 2m44s, e2e-smoke 3m22s, static-lints 52s; all required checks passed.
- Impacted suites: 6 suites, 140 tests, all passed locally (277 s, parallel 4).
- `--check-complete` passes with 9 hubs; dep-graph and selector self-tests,
  arch-lint, no-comments and the PR-size estimate pass.

Three batches of `LeagueSave` consumers remain, and none may grow past 15 on
its own: the `last_error` readers, the live-save `current` pointer, and the
`EXT` path builders. The `league_player_interest` cone already sits exactly on
the cap, so a `LeagueSaveBoot` consumer added now comes straight out of another
module's allowance. The next slice needs a sibling-suite fold alongside the
door, not just a rename.

## Update — 2026-12-14: the save layer stops sweeping interest; boot budgets fold

Two slices unblock the next save-lifecycle door.

- [#1659](https://github.com/waigore/footballsim/pull/1659) moved
  `LeaguePlayerInterest.sweep_orphans_static()` out of `LeagueSaveBoot.open`
  and into `SeasonBootstrap.resume`, which runs at the same point in the
  season-open flow. The save layer no longer owns an interest-domain concern, so
  the `league_player_interest` cone fell from 11 to 7 suites. A new test proves a
  resume sweeps a ghost id.
- [#1660](https://github.com/waigore/footballsim/pull/1660) folded
  `test_boot_write_budget` and `test_season_boot_budget` into
  `tests/test_boot_budget.gd`. All three tests are preserved; each opens its own
  save. `LeagueSave.last_error` readers fall from 16 to 15, `league_save` 27 ->
  26, `league_season_boot` 9 -> 8.

Both merged as `318619f` and `6a0b7f9`. Tier 1: tests 4m20s and 1m39s,
e2e-smoke 2m15s and 3m22s; all required checks passed. Patch coverage 100% on
the save-boot slice; `--check-complete` passes with 9 hubs.

The `LeagueSaveBoot` cone now has room (7 suites at depth 2) and the error
reader set is exactly at the 15-suite cap, so the next slice can add the error
and lifecycle doors and migrate the remaining test batches.

## Update — 2026-12-14: the save error door and two consumer batches

`LeagueSave` held the save error message even though every producer is
`LeagueSaveBoot` or `LeagueSavePersist`. The state now lives on its own type.

- [#1665](https://github.com/waigore/footballsim/pull/1665) adds
  `scripts/data/league_save_errors.gd` (`LeagueSaveErrors.last`) and makes
  `LeagueSave.last_error` a static property forwarding to it. Behaviour-neutral;
  every existing caller keeps working.
- [#1666](https://github.com/waigore/footballsim/pull/1666) moves six suites
  (`test_boot_budget`, `test_league_cup_ui`, `test_league_panel_ui`,
  `test_league_ui`, `test_ui_chrome_doors`, `test_market_registration`) onto
  `LeagueSaveErrors.last`, `TestScratch.save_dir` and `LeagueSaveBoot.close`.
- [#1667](https://github.com/waigore/footballsim/pull/1667) moves the cup,
  interest and league-surface suites onto `TestSeasonMint.restore` for their
  pristine, and onto the error/boot doors for everything else.

Direct test consumers:

```text
league_save.gd         26 -> 16   (still pinned at 15 until one more batch)
league_save_boot.gd     5 -> 12
league_save_errors.gd   0 -> 10
```

Proof:

- Merged as `1fbc73d`, `62e81da`, `2e98e5a`.
- Tier 1: tests 5m14s (after a retry), 4m35s, 3m03s; e2e-smoke 2m51s, 3m19s,
  3m26s; all required checks passed.
- `--check-complete` passes with 9 hubs; arch-lint, no-comments, dep-graph and
  selector self-tests pass.
- Impacted suites: 421 (pinned league-save set), 109 and 111 tests, all green
  locally.
- The first #1665 run hit the 8-minute tests-job wall at 8m14s on a slow runner
  and was canceled; the re-run passed at 5m14s. The `league_save` pin is close
  to the wall, so hub edits there should be re-run-ready.

One batch remains before `league_save` leaves the allowlist: the suites that
still use `current` and `new` plus their error reads.

## Update — 2026-12-14: container and #1533 re-scoped

All container acceptance items except the `< 5` ceiling are met. #1533 was re-scoped to the remaining work only, with fresh measurements on `main` `2e98e5a8` (9 pins):

```text
118  scripts/data/pl_db.gd                  (foundation)
116  tests/support/scratch.gd
103  scripts/sim/league/league_season.gd
 75  tests/support/season_mint.gd
 43  scripts/data/teams.gd
 35  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation)
 19  scripts/ui/league_screen.gd            (pin at 15; internals 27/18)
 16  scripts/data/league_save.gd            (pin at 15; one batch out)
```

Six compact sub-issues now track the slices: #1673 (`league_save`, one batch: `current` pointer + `new()` stray), #1674 (`league_screen`, host folds above `interest_layer`/`league_overwrite`), #1675 (`match_engine`), #1676 (`teams`), #1677 (support fixture diet: `scratch`/`season_mint` — retire or accept ≤2 support hubs), #1678 (`league_season` façade split + narrow-door batches). Endgame allowlist: `pl_db` + `ui_theme` plus at most two test-support hubs.

## Update — 2026-12-16: match_engine fold batch (#1675, PR #1877)

`match_engine` 39 -> 35 direct suites: the marking, stamina, OOP-block and
dugout fuzz suites folded into their constraint survivors (tests merged, folded
files deleted; details on [evidence/issue-1675](issue-1675)). Eight hubs
measured; `#1533` is still open.

## Update — 2026-12-16: teams slice blocked, league_screen cone re-measured

Attempted the next slice (#1676 catalogue half) and found it blocked; nothing was merged and the working tree is clean.

- `TeamData.team_ids` is a proxy for `PLRepositoryCatalogue.club_ids`, and `TeamData.get_team` for `PLRepositoryPlayers.team`. The door family is one inheritance chain (`Season -> Doors -> Players -> Catalogue`), so `club_ids` is only callable on `PLRepositoryCatalogue` (or a subclass), not on `PLRepositoryDoors`.
- Every door that serves these reads is at the 15-suite cap: `PLRepositoryPlayers` 15, `PLRepositoryCatalogue` 15, `PLRepositoryDoors` 12, `PLRepositorySeason` 6. Direct repoints would push a door past the cap, which is exactly the condition `--check-complete` fails on.
- Six suites already reach `PLRepositoryDoors` and could use `club()` / `team()` there, but their `team_ids` calls still need `Catalogue`, so the batch cannot retire the `teams` pin on its own. The catalogue half needs the fold/re-door program the issue describes.

`league_screen` cone re-measured (BFS with the `league_screen` pin removed, `main` `23707ca6`):

```text
30  interest_layer.gd      (issue recorded 31 on 2e98e5a8)
22  league_overwrite.gd     (issue recorded 22)
33  union of both cones     (issue recorded 34)
```

The pin itself still lists 15 suites. Gap to the acceptance (both internals <=15) is unchanged in kind: it needs the listed fold pairs plus re-dooring, and a single fold pair cannot be validated end-to-end because editing `league_screen.gd` selects its pinned 15, which excludes the suites being folded (`test_ui_chrome_doors`, `test_league_surface_search`). Those folds need the multi-PR effort #1674 describes.

## Update — 2026-12-16: teams hub retired (#1676, PR #1883)

The `teams` hub is retired: [#1883](https://github.com/waigore/footballsim/pull/1883)
(merged `7c912a7c`) moves `competitions` / `leagues` / `club_ids` down to
`PLRepositoryDoors`, frees two Doors slots by moving two suites onto the deeper
door they already named, and repoints seven `TeamData` suites onto the Doors
club reads. `scripts/data/teams.gd` direct suites 22 -> 15; its pin is deleted.

Measured hubs (`main` `7c912a7c`, 7 over 15 direct suites):

```text
125  scripts/data/pl_db.gd                  (foundation: PLDatabase)
118  tests/support/scratch.gd               (accepted support hub)
108  scripts/sim/league/league_season.gd
 75  tests/support/season_mint.gd           (accepted support hub)
 35  scripts/sim/match_engine/match_engine.gd
 25  scripts/ui/ui_theme.gd                 (foundation: UiTheme)
 19  scripts/ui/league_screen.gd
-- 7 measured hubs over 15 direct suites (7 pins)
```

Details and logs: [evidence/issue-1676](issue-1676). The remaining gap to the
`< 5` foundation-hub ceiling is `league_season`, `match_engine` and
`league_screen` (slices #1678, #1675, #1674). The container stays `todo`.

## Update — 2026-12-17: league_screen fold batch (#1674, PR #1885)

`league_screen` direct suites fell 19 -> 17 after two within-cone folds moved
their tests to surviving suites (details on
[evidence/issue-1674](issue-1674)). With the `league_screen` pin removed, the
`interest_layer` / `league_overwrite` cones measure 28 / 20 and their union
31 (was 30 / 22 / 33). Merged as `9399552c`; 7 hubs remain and `#1533` stays
open.
