# Foul constraints

A foul is a failed challenge. Its geometry decides whether it denied a
goalscoring opportunity, and geometry plus where it landed decides the restart
and the card. The machine view is `data/fouls_constraints.json`; the repo mirrors
this page at `data/fouls_constraints.md`, so both move in the same change.

The engine's `_award_foul` builds the record and the oracle judges it: a last-man
foul outside the box must be a straight red and a free kick, the same geometry
inside the box must be booked (yellow, or a second-yellow red) with a penalty,
the keeper counts in the covering count, and an ordinary foul never takes the
straight-red path.

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only (`FoulConstraints`) | on every awarded foul |
| B | Seeded fuzz (`tests/test_fouls_fuzz.gd`) | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/fouls/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-FOUL-01 | A last-man foul outside the defender's own box always writes a straight red and a free kick, never a no-card outcome. | A, B, C |
| C-FOUL-02 | A last-man foul inside the defender's own box always books at least a yellow and awards a penalty; a prior yellow becomes a second-yellow red and a send-off. | A, B, C |
| C-FOUL-03 | The covering count for a last-man foul includes the goalkeeper; more than one opponent between the victim and the goal line is never a last-man foul. | A, B, C |
| C-FOUL-04 | A foul that is not a last-man foul never takes the straight-red path; it keeps the ordinary yellow and second-yellow band only. | A, B, C |

## Where the rules live

- The geometry, the card table and the restart: [Open play](open-play).
- What the card costs: [Suspensions](suspensions).
- The decision: [DR-20261201-12](dr-20261201-12).

## For agents

- Registry: `data/fouls_constraints.json`; mirror: `data/fouls_constraints.md`.
- Checker: `python tools/check_fouls_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/match_engine/fouls_constraints.gd`,
  `--alloy tools/formal/fouls/model.als`.
- Domain id `fouls`; family token `FOUL`. Owns `C-FOUL-01…04`. It cites none of
  the season facts and keeps a separate registry.
