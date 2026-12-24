# CONMEBOL access constraints

South America's continental field invariants: who enters the Copa Libertadores
and Copa Sudamericana, in what numbers, from which round, and how the group draw
is built. This page is the prose source of truth; the machine view is
`data/conmebol_access_constraints.json`, and the repo mirrors this page at
`data/conmebol_access_constraints.md`, so both move in the same change. The
checker `python tools/constraints/check.py --domain conmebol_access --check
--print-summary` fails when an ID is on one side and not the other, when an ID
repeats, when an entry has neither tiers nor a deferral, or when a tier is not
A, B or C.

This domain reads the field and proves it; it does not own the writers — the
entry regeneration ([CONMEBOL club competitions](conmebol)) and the cup pools
([Domestic cups and supercups](domestic-cups)) write the members, and this domain
proves their result.

## The predicates

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | sandbox and tests now; debug builds assert |
| B | Seeded property fuzz | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/conmebol_access/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-CONM-01 | Each association's base places equal the frozen 2026 statute (BRA 7 LIB + 6 SUD, ARG 6 LIB + 6 SUD, the other eight 4 LIB + 4 SUD each), rebuilt dynamically from active domestic tables and cup winners (inactive associations rebuild their authored order from the frozen ranking), and each Libertadores or Sudamericana title holder is seated first in an extra Libertadores group-stage berth for its association, so it never takes a domestic place and the group stage keeps 28 direct entrants. Brazil, Argentina, Colombia, Uruguay, Ecuador and Chile enter real seeded clubs; Bolivia, Paraguay, Peru and Venezuela enter authored stubs ([DR-20261222-05](dr-20261222-05)). | A, B, C |
| C-CONM-02 | Libertadores composes to exact stage fields: F1 = 6, F2 = 16, F3 = 8, Group Stage = 32 (28 direct + 4 F3 winners in 8 groups of 4), R16 = 16, and every qualifying and knockout round is even. | A, B, C |
| C-CONM-03 | Sudamericana composes to exact stage fields: F1 = 32 (4 per non-BRA/ARG nation, intra-country pairs), Group Stage = 32 (16 F1 winners + 6 BRA + 6 ARG + 4 LIB F3 losers in 8 groups of 4), KOPO = 16, R16 = 16. | A, B, C |
| C-CONM-04 | The group draw honours pot seeding (Libertadores title holder is Pot 1, Seed 1) and same-association group protection — no two clubs of one association in a group, except a Libertadores Stage 3 qualifier in Pot 4. | A, B |
| C-CONM-05 | Recopa Sudamericana pairs exactly the previous Libertadores champion against the previous Sudamericana champion — two distinct clubs, the Libertadores champion hosting leg 2. | A, C |
| C-CONM-06 | No active CONMEBOL association exceeds its seeded stub reserve, and no club is minted at runtime. The four non-playable associations (BOL, PAR, PER, VEN) carry nine seeded stubs each, 36 in all. | A, C |
| C-CONM-07 | Determinism: the same save seed and season index reproduce identical draws, groups and knockout brackets on reload. | A, B |
| C-CONM-08 | Projecting CONMEBOL with final standings and empty overrides matches `LeagueConmebolEntries.regenerate` identically across all ten associations, cup winners, title holders, and active/inactive subsets, and is strictly read-only. Six associations are playable (BRA, ARG, COL, URU, ECU, CHI). | A |
| C-CONM-09 | CONMEBOL prize payouts for Libertadores, Sudamericana, and Recopa match published `market_rules.json` tables and pay exactly once per club per round, group-stage win, and champion bonus per season. | A, B, C |
| C-CONM-10 | Live play advances every drawn CONMEBOL round: no round is drawn before its predecessor is complete, every completed round decides all its ties, and the following round is drawn (or the final names a champion). | A |

## Checker

```bash
python tools/constraints/check.py --domain conmebol_access --check --print-summary
python tools/constraints/check.py --domain conmebol_access --plants --print-summary
python tools/constraints/check.py --domain conmebol_access --alloy tools/formal/conmebol_access/model.als
python tools/formal/alloy_check.py --model tools/formal/conmebol_access/model.als \
  --broken-from data/conmebol_access_plants.json
```

Each plant in `data/conmebol_access_plants.json` injects a violation and names the
ID it must trip, plus one clean control that must stay green.

Decision: [DR-20261204-01](dr-20261204-01).

## For agents

- Registry: `data/conmebol_access_constraints.json`; mirror: this page.
- Domain id `conmebol-access`; family token `CONM`; owns `C-CONM-01..10`.
- One live entry per club per confederation is `C-GEOM-02` (owner
  `season-geometry`), cited here with the `drop:` exception.
- Do not carry IDs in `.gd` comments; the registry is the machine view.
