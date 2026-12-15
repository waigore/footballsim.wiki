# Added time constraints

Added time credits the named delays a referee measures after 2022 — goal
celebrations, injuries, cards, substitutions and significant restart delays —
once per interruption. Routine throw-ins, corners, free kicks, goal kicks and
kick-offs never credit. The machine view is `data/added_time_constraints.json`;
the repo mirrors this page at `data/added_time_constraints.md`, so both move in
the same change.

The engine credits through one path, `_credit_stoppage`, called from goals,
cards, injuries and substitutions; plain restarts pass through it and earn
nothing. Each half builds its board from that half's own credit count.

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only (`AddedTimeConstraints`) | on every credit and each half board |
| B | Seeded fuzz (`tests/test_added_time_fuzz.gd`) | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/added_time/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-ADDED-01 | Every stoppage credit comes from the post-2022 catalog (goal celebrations, injuries, cards, substitutions and significant restart delays); routine throw-ins, corners, free kicks, goal kicks and kick-offs never credit on their own. | A, B, C |
| C-ADDED-02 | A booked foul (card plus free kick or penalty) awards exactly one credit for that interruption. | A, B, C |
| C-ADDED-03 | Every injury that removes or replaces a player awards exactly one credit. | A, B, C |
| C-ADDED-04 | A goal awards one credit and the following kick-off awards none. | A, B, C |
| C-ADDED-05 | A substitution that delays play awards exactly one credit and does not double-count the same interruption's card or injury credit. | A, B, C |
| C-ADDED-06 | Each half's board uses that half's credit count with the published base, random band and cap; the tally resets at half-time. | A, B, C |
| C-ADDED-07 | A held throw-in, goal kick, corner or free kick earns exactly one significant-restart credit if and only if, before that half's board is posted, its hold reaches 2.4 s and the stoppage has not already earned a catalog credit; sub-threshold holds, already-credited stoppages, post-board or extra-time holds, kick-offs and penalties earn none, and no restart credits more than once. | A, B, C |

## Where the rules live

- The catalog, formulas and caps: [Added time](added-time).
- The restart kinds and the one-whistle rule: [Match](match), [Restarts](restarts).
- The injury path: [Injuries](injuries).

## For agents

- Registry: `data/added_time_constraints.json`; mirror: `data/added_time_constraints.md`.
- Checker: `python tools/constraints/check.py --domain added-time --check`,
  `--plants`, `--oracle scripts/sim/match_engine/added_time_constraints.gd`,
  `--alloy tools/formal/added_time/model.als`.
- Domain id `added-time`; family token `ADDED`. Owns `C-ADDED-01…07`. It cites
  none of the season facts and keeps a separate registry.
