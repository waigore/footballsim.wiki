# Development constraints

The player-development and academy invariants. The machine view is
`data/development_constraints.json`; this page is mirrored in the repo at
`data/development_constraints.md`, so both move together. Checker:
`python tools/constraints/check.py --domain development --check --print-summary`.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-DEV-01 | Given identical save state, seed and month key the monthly development tick produces byte-identical sub-stats, face bars and overall, and re-running the same month key is a no-op. | A, B, C |
| C-DEV-02 | After every tick all 34 sub-stats are integers in 1..99, outfield gloves are untouched, and no upward tick passes the stored sub_ceiling. | A, B, C |
| C-DEV-03 | After every tick each player's stored face bars and overall equal `FCRatings.card(subs, role, intl_rep)`. | A, B |
| C-DEV-04 | Every peak age sits in 23..33 for outfielders or 25..35 for keepers, every club grade is 1..5, and all 34 sub-stats map to exactly one of the five stat families. | A, B, C |
| C-DEV-05 | No academy player appears in a matchday XI, senior squad query, senior registration, senior 25 slot tally, active senior contract or AI shortlist. | A, B, C |
| C-DEV-06 | Promotion flips roster from academy to senior atomically once per action, writes a senior contract and a valid domestic registration, and refuses a second promotion of an already-senior player. | A, B, C |
| C-DEV-07 | Youth intake always writes roster academy, squad academy, homegrown provenance at the generating club, a development row, and no senior registration or contract. | A, B, C |
| C-DEV-08 | For every archetype key, the deterministic archetype example generator returns identical curves across repeated calls, uses valid peak-age (23..33 outfield) and club-grade (1..5) inputs, keeps every point's 34 sub-stats integers in 1..99 with outfield gloves frozen and no sub-stat above its archetype ceiling, and matches `FCRatings.card` for every plotted OVR. | A, B |

## Dispatch

`DevelopmentTick.month` scans `tick` and `promote` after every month;
`ConstraintOracles` runs the `world` scope (including the archetype examples)
on `rollover`. The `archetypes` scope checks the four examples directly and the
seeded corpus is `data/development_plants.json`, including a must-miss control.

## Tier C: the Alloy model

`tools/formal/development/model.als` declares every tier-C ID and checks it at a
finite scope: a directed `Tick` graph over state, seed and month, a `Club` with
its roster and grade, a `Player` with its sub-stats, peak and family membership,
and the `Promotion` and `Intake` steps, so the structural facts can be checked.
Each file under `broken/` removes one fact (`non_idempotent_tick`,
`sub_over_ceiling`, `two_families`, `academy_in_xi`, `double_promotion`,
`intake_wrong_home`) and must produce a counterexample; the model must also be
satisfiable. C-DEV-03 and C-DEV-08 stay on Tiers A + B: both are numeric
identities over `FCRatings.card`, not structural facts. C-DEV-08's Alloy
unblocker is an `ArchetypeExample` signature if the generator is modelled
later. It runs on CI tier 2 against a pinned Alloy 6.2.0 jar, never during
gameplay. Run
`python tools/formal/alloy_check.py --model tools/formal/development/model.als
--broken-from data/development_plants.json`.

See [Player development](player-development) for the rules these guard.
