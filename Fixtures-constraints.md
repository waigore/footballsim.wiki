# Fixtures constraints

Schedule integrity's named invariants. The machine view is
`data/fixtures_constraints.json`; the repo mirrors this page at
`data/fixtures_constraints.md`, so both move in the same change.

`C-FIX-02` is save-wide: every fixture in every active competition, not one
competition at a time. The `league_fixture` table is keyed by `id` alone, so the
schema does not enforce either fact; the oracle does, after a fixture install or
a cup draw. A double-booking is recorded, never an abort.

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | after install and after a draw |
| C | Alloy model at `tools/formal/fixtures/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-FIX-01 | A fixture key is unique on (competition, home, away, matchday). | A, C |
| C-FIX-02 | No club appears in two fixtures on the same date across all active competitions, with no exception. | A, C |

## Where the rules live

- The season's fixtures: [Season](season).
- Cup and UEFA draws: [Domestic cups and supercups](domestic-cups), [UEFA club competitions](uefa).

## For agents

- Registry: `data/fixtures_constraints.json`; mirror: this page.
- Checker: `python tools/check_fixtures_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/league/fixtures_constraints.gd`,
  `--alloy tools/formal/fixtures/model.als`.
- Domain id `fixtures`; family token `FIX`. `C-FIX-02` is save-wide.
