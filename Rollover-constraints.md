# Rollover constraints

The season boundary's named invariants. The machine view is
`data/rollover_constraints.json`; the repo mirrors this page at
`data/rollover_constraints.md`, so both move in the same change.

The rollover runs one declared sequence. The order lives in the registry's
`steps` array, and a real rollover writes one row per step under
`save_meta['rollover_trace']`. `RolloverConstraints` compares the trace to the
order, so the boundary stops being three different lists (code, wiki, issue).

The rollover does not own the boundary outcome. It cites the facts another
domain owns and must not restate them:

| Cited ids | Owner | What it says |
|-----------|-------|--------------|
| C-AVAIL-05, C-ELIG-09 | availability, market | suspensions survive with their matches left, injuries clear, discipline empties; a new season clears cup-ties |

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | after every rollover; the seam records a breach |
| C | Alloy model at `tools/formal/rollover/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-ROLL-01 | On a single-continent save `season_index` and `season_label` move together by exactly one; on a multi-cycle save (Europe, South America, Norwegian calendar year, Australian winter-to-autumn cycle, Korean calendar year) the finishing cycle's pair moves by one while every other cycle's pair is unchanged, and `current_date` never moves backward. | A, C |
| C-ROLL-02 | Every declared step runs exactly once, in the declared order, and the trace holds one row per step. On a two-continent save each step runs scoped to the finishing hemisphere's competitions and clubs, and mutates nothing in the other hemisphere. | A, C |

## Where the rules live

- The boundary outcome: [Multi-season](multi-season) and [Suspensions](suspensions).
- Cup-ties clearing: [Registration and associations](registration).
- The cup pools and European entries the order rebuilds: [Domestic cups and supercups](domestic-cups), [UEFA club competitions](uefa).

## For agents

- Registry: `data/rollover_constraints.json`; mirror: this page.
- Checker: `python tools/check_rollover_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/league/rollover_constraints.gd`,
  `--alloy tools/formal/rollover/model.als`.
- Domain id `rollover`; family token `ROLL`. Owns `C-ROLL-01/02`; cites
  `C-AVAIL-05` and `C-ELIG-09`.
