# Evidence — #185 Multi-league PL + La Liga (container)

| Field | Value |
|-------|-------|
| **Status** | merged — PR [#229](https://github.com/waigore/footballsim/pull/229), squash `888239e` |
| **Sub-issues** | #186, #187, #188, #189, #190, #191 |
| **Design** | [DR-20261126-10](dr-20261126-10), [DR-20261126-01](dr-20261126-01) |

## What ships

| Issue | Delivered |
|-------|-----------|
| #186 | La Liga snapshot from ESPN for the same 2026-27 window; one seed with PL and LL (20 clubs each, 380 fixtures each, 886 players); `LL-` club/fixture namespace; `seed`/`fetch --competition` on the snapshot tool; verify crosses competitions |
| #187 | Team picker filters by league chips and mixes home/away across leagues; pre-match and HUD name the fixture's own competition |
| #188 | `save_competition`, per-competition `league_rules`, `competition_id` on season tables; one shared date clock over every active league; old PL-only saves migrate to PL-active; advance mode editable mid-season |
| #189 | New League league toggles; hub groups fixtures by league and drops its side table; TABLES tabs per league; calendar league marks and grouped day; STATS league/month/team filters plus goals/assists leaders; load-list league badges; per-league podium sections |
| #190 | Competition-scoped encyclopedia hubs with an index riding on the hub; club/player pages link their competition (see [DR-20261126-01](dr-20261126-01)) |
| #191 | Wiki Season, UX League season, DR, changelog and evidence updated; repo docs and deferred/requirements now allow the shipped two-league snapshot |

## Snapshot proof

```
$ python tools/pl_snapshot.py verify
seed: 2 competitions, 40 clubs, 886 players, starters 440, metadata
{'schema_version': '2', 'db_version': '6', 'season_label': '2026-27',
 'snapshot_date': '2026-11-25', 'source': 'ESPN',
 'ratings_source': 'OVRBase FC 26 club ratings (MUN, MCI) and role-based estimates (2026-27 squads)',
 'league_name': 'Premier League', 'competition_ids': 'PL,LL', 'referee': 'M. Oliver'}
verify: OK
```

| Competition | Clubs | Fixtures |
|-------------|-------|----------|
| PL | 20 | 380 |
| LL | 20 | 380 |

## Merged

The branch predated the league-UI split on `main`, so the merge ports the feature
onto the newer modules: the hub groups a mixed day under a league heading and
keeps no side table (#189), the New League toggles live on `LeagueStartSheet`,
the table tabs ride `LeagueTableHead` / `LeagueTableSort`, the STATS doors stay
in `LeagueStatsActions` (a stats day opens through `LeagueSeasonDoors`), and the
podium reads one section per league with that league's own rules.

| Check | Result |
|-------|--------|
| Full suite (`gd-tools test`) | 796 passed |
| Patch coverage (`coverage diff --patch --base origin/main`) | 85% (gate 80%) |
| `e2e-smoke` | pass on CI |
| `build`, `arch-lint`, `docs-lint`, `skills-isolation`, `ai-bench-report` | pass |
| `tools/pl_snapshot.py verify` | 2 competitions, 40 clubs, 886 players, OK |

## Test proof

- Full suite: `gd-tools test` — 796 tests, 0 failed (merge head).
- `tests/test_multi_league.gd`: create both leagues, 760 fixtures, shared
  Continue, per-league tables/leaders, mid-season advance-mode change, complete
  gate, PL-only save, per-competition rules, old-save migration, mixed roundup
  headings, cross-league plan grouping.
- `tests/test_multi_ui.gd`: picker league chips and mixed-friendly selection.
- `tests/test_pl_competitions.gd`: two hubs, index chips, club link, scoped
  table and fixtures.
- `tests/test_team_data.gd`: both leagues carry 20 clubs, 11 starters, full
  benches, managers and distinct names.
- `tests/test_poisson_model.gd`: the scoring envelope still passes; the
  calibration samples the Premier League only.

## Architecture and docs

```
$ python tools/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05).

$ python tools/lint_docs_words.py
All 12 docs ≤ 500 words.
```

## Limits

- One save runs the shipped 2026-27 season only; a second season, cups and
  cross-league promotion stay out of scope (v1).
- La Liga ratings are role-based estimates from real squads (ESPN publishes no
  ratings); PL keeps its FC 26 club ratings.
- La Liga managers are a checked-in map because ESPN's roster payload carries
  no coach field.
