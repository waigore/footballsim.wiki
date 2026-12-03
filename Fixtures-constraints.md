# Fixtures constraints

Schedule integrity's named invariants. The machine view is
`data/fixtures_constraints.json`; the repo mirrors this page at
`data/fixtures_constraints.md`, so both move in the same change.

`C-FIX-02` covers the schedule ahead: every scheduled fixture in every active
competition, not one competition at a time. Played fixtures are history and
post-season `TIE` report rows are not calendar fixtures, so neither is in scope.
The `league_fixture` table is keyed by `id` alone, so the schema does not
enforce either fact; the oracle does.

A season-scoped scheduler runs after every league, cup and UEFA install and on
open. Cup, UEFA and one-off dates are fixed; a colliding unplayed league
fixture is postponed to the first free midweek in its league window, then to any
free date, moving forward only and keeping its matchday label. A
fixed-vs-fixed collision is a calendar authoring error: the scheduler surfaces
it and never moves a fixed tie. If no free date exists the game shows a
schedule conflict, and the clock never plays two fixtures for one club. A
double-booking is recorded, never an abort. See [DR-20261203-03](dr-20261203-03).

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | after install and after a draw |
| C | Alloy model at `tools/formal/fixtures/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-FIX-01 | A fixture key is unique on (competition, home, away, matchday). | A, C |
| C-FIX-02 | No club appears in two scheduled fixtures on the same date across all active competitions, with no exception. Played fixtures and post-season `TIE` report rows are outside the schedule. | A, C |

## Where the rules live

- The season's fixtures: [Season](season).
- Cup and UEFA draws: [Domestic cups and supercups](domestic-cups), [UEFA club competitions](uefa).

## For agents

- Registry: `data/fixtures_constraints.json`; mirror: this page.
- Checker: `python tools/check_fixtures_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/league/fixtures_constraints.gd`,
  `--alloy tools/formal/fixtures/model.als`.
- Domain id `fixtures`; family token `FIX`. `C-FIX-02` is save-wide over the
  schedule: `FixtureScheduler.apply` postpones a colliding league fixture, then
  the scan reads the scheduled rows.
