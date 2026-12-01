# Substitutions constraints

The bench, change and window budget's named invariants. The machine view is
`data/substitutions_constraints.json`; the repo mirrors this page at
`data/substitutions_constraints.md`, so both move in the same change.

`MatchBenchRules` reads the competition rules and the round override; the match
engine holds the live counters. Drift between the two grants an illegal sixth
change or an extra-time change when extra time never began.

## The predicates

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | kickoff, full time, the extra-time grant and every keeper cover |
| C | Alloy model at `tools/formal/substitutions/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-SUB-01 | The named bench never exceeds the competition's named cap. | A |
| C-SUB-02 | Changes never exceed the change limit and `subs_left` is never negative. | A |
| C-SUB-03 | Windows never exceed the window limit; two changes at one stoppage share one window; half-time and extra-time breaks are free. | A, C |
| C-SUB-04 | An injury substitution spends one change and one window; with either exhausted the injured player leaves and the side plays short. | A |
| C-SUB-05 | The extra-time grant applies only when extra time begins and its size matches the competition block; emergency keeper spends a change not a window; no concussion extra. | A, C |
| C-SUB-06 | At kick-off and after every removal each side holds exactly one body in the keeper slot; a side is never left with an unguarded goal. | A, C |
| C-SUB-07 | A stand-in promotion spends neither a change nor a window and leaves both counters unchanged; a bench keeper coming on spends one change and no window. | A, C |

## Where the rules live

- What a knock costs and how it is replaced: [Injuries](injuries).
- The competition budgets: [Domestic cups and supercups](domestic-cups), [UEFA club competitions](uefa).
- Extra time and the bench: [Added time](added-time).

## For agents

- Registry: `data/substitutions_constraints.json`; mirror: this page.
- Checker: `python tools/check_substitutions_constraints.py --check`, `--plants`,
  `--oracle scripts/sim/match_engine/substitutions_constraints.gd`,
  `--alloy tools/formal/substitutions/model.als`.
- Domain id `substitutions`; family token `SUB`. Owns `C-SUB-01…07`. The XI
  domain cites the injury-window fact (`C-SUB-04`) and the keeper-slot facts
  (`C-SUB-06`, `C-SUB-07`).
