# Stamina constraints

A player's condition is one number per body. Inside a match it is spent by how
hard the body moves; between fixtures it is carried in the save and recovered a
little each day. The machine view is `data/stamina_constraints.json`; the repo
mirrors this page at `data/stamina_constraints.md`, so both move in the same
change. The full law lives on [Match](match#stamina); this page lists the named
invariants (`C-STAM-01..08`) and how each is proved.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-STAM-01 | Match stamina stays inside 0.25 to 1.0 every tick, and season condition stays inside 0 to 1. | A, B, C |
| C-STAM-02 | The XI and the bench open at their own carried condition clamped to 0.25 to 1.0, and a substitute enters at his own carried condition rather than fresh. | A, B |
| C-STAM-03 | Stamina only falls during play and only rises at the half-time break (plus 0.06) and the extra-time breaks (plus 0.03), each capped at 1.0. | A, C |
| C-STAM-04 | Equal exertion and equal stamina rating drain equally; a home body drains strictly less than an away body at the same exertion, and a neutral venue drains at the plain rate. | A, B, C |
| C-STAM-05 | Movement scales by 0.70 plus 0.30 times stamina, and the fatigue-injury chance reads 0.25 plus 0.55 times one minus stamina for the most fatigued outfielder. | A, B |
| C-STAM-06 | A player's end-of-match stamina becomes his carried condition, only a calendar day raises condition, and the season boundary resets it to 1.0. | A, B, C |
| C-STAM-07 | A fresher equal-overall player is never passed over for a place, and a body below 0.40 condition only starts when the side cannot field eleven. | A, C |
| C-STAM-08 | The auto path's assumed-exertion drain uses the same law form as the watched engine, so a body tires the same way whether or not the fixture is watched. | A, C |

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only (`StaminaConstraints.audit`) | in `tests/test_stamina_law.gd` |
| B | Seeded fuzz (`tests/test_stamina_fuzz.gd`) | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/stamina/` | CI tier 2, never the merge gate |

## Checker

```bash
python tools/check_stamina_constraints.py --check --print-summary
python tools/check_stamina_constraints.py --plants --print-summary
python tools/check_stamina_constraints.py --oracle scripts/sim/league/stamina_constraints.gd
python tools/check_stamina_constraints.py --alloy tools/formal/stamina/model.als
```
