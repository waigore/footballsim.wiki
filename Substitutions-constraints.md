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
| A | Runtime oracle, check only | kickoff, full time, the extra-time grant, keeper cover, tired legs and manager batches |
| B | Planted-bug corpus (`data/substitutions_plants.json`) | constraints-lint |
| C | Alloy model at `tools/formal/substitutions/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-SUB-01 | The named bench never exceeds the competition's named cap. | A |
| C-SUB-02 | Changes never exceed the change limit and `subs_left` is never negative. | A |
| C-SUB-03 | Windows never exceed the window limit; multiple changes at one stoppage share one window even on the side's final window; half-time and extra-time breaks are free; every distinct stoppage (restart, goal, open-play red card, open-play injury) advances its stoppage token so prior windows are never reused. | A, C |
| C-SUB-04 | An injury substitution spends one change and one window only when a body actually comes on; each open-play knock consumes its own stoppage; a missing job group never forces playing short while an outfielder is unused; an injured keeper uses the window-exempt keeper cover path. | A |
| C-SUB-05 | The extra-time grant applies only when extra time begins and its size matches the competition block; emergency keeper spends a change not a window; no concussion extra. | A, C |
| C-SUB-06 | At kick-off and after every removal each side holds exactly one body in the keeper slot; a side is never left with an unguarded goal. | A, C |
| C-SUB-07 | A stand-in promotion spends neither a change nor a window and leaves both counters unchanged; a bench keeper coming on spends one change and no window. | A, C |
| C-SUB-08 | A bench pick is the highest condition-adjusted unused body in the injured player's job group, or the highest-scoring unused outfield body when that group is empty; ties break by lower shirt number then earlier named-bench order; nobody who already appeared is selected again. | A, B, C |
| C-SUB-09 | A fatigue injury rolls only in open play and never selects the keeper slot; a foul injury targets the fouled player. | A, B, C |
| C-SUB-10 | Every substitute enters at his own carried condition clamped to 0.25–1.0, and never at 1.0 unless that carried condition is 1.0. | A, B, C |
| C-SUB-11 | A tired-legs change takes off the outfielder with the highest need (`1 − stamina`, plus 0.22 for a defender while chasing past 65 minutes, plus 0.06 when booked); a side whose best need is at or below 0.10 makes no tired-legs change. | A, B, C |
| C-SUB-12 | No tired-legs change fires before 2700 s of clock or at a new stoppage within 200 s of the side's last substitution stoppage (two changes at one stoppage share one, and breaks are exempt); the trigger roll is `(0.02 + need × 0.12) × (0.60 + sub_style × 0.80) + urgency`, and trigger and follow-on rolls stay capped at 0.85. | A, B, C |
| C-SUB-13 | The named bench holds only eligible, available non-starters: a side starting with seven to ten bodies names an empty bench, and no ineligible or unavailable body ever enters as a substitute. | A, B, C |
| C-SUB-14 | Ordinary manager batches make at most 3 changes per stoppage or break, every follow-on change meets the 0.24 need floor, and before 4800 s of clock ordinary manager changes always leave at least 1 substitution in reserve (injury and emergency-keeper changes exempt). | A, B, C |

## Where the rules live

- What a knock costs and how it is replaced: [Injuries](injuries).
- The competition budgets: [Domestic cups and supercups](domestic-cups), [UEFA club competitions](uefa).
- Extra time and the bench: [Added time](added-time).

## For agents

- Registry: `data/substitutions_constraints.json`; mirror: this page.
- Checker: `python tools/constraints/check.py --domain substitutions --check
  --plants`, `--oracle scripts/sim/match_engine/substitutions_constraints.gd`,
  `--alloy tools/formal/substitutions/model.als`.
- Domain id `substitutions`; family token `SUB`. Owns `C-SUB-01…14`. The XI
  domain cites the injury-window fact (`C-SUB-04`) and the keeper-slot facts
  (`C-SUB-06`, `C-SUB-07`).
