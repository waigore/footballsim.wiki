# Dugout constraints

The dugout tactical loop's named invariants: change cap and patience floor,
no-op purity, momentum isolation, poll and event trigger sanity, one-hop
opponent reaction, and deterministic snapshot round-trips. The machine view is
`data/dugout_constraints.json`; the offline mirror is
`data/dugout_constraints.md`.

Momentum stays broadcast and summary only ([DR-20261125-01](dr-20261125-01),
[DR-20261214-01](dr-20261214-01)). The 120-second poll reads clock, score
margin, and active outfielder average stamina. Yellow cards never move the
tactics board. A clamped no-op never spends a change.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-DUG-01 | At most three changes per side; no change before 15' except `red_against`; patience gap (≥ 420 s) between changes. | A, B |
| C-DUG-02 | A no-op board write never increments `changes`, never updates `last_change`, never emits, and never triggers `react_to`. | A, B |
| C-DUG-03 | Mutating momentum alone never changes a dugout decision for the same seed and state. | A, B |
| C-DUG-04 | Poll inputs are clock, margin, and average outfield stamina; no yellow-card tactics; `goal_for` never drops mentality while trailing. | A, B |
| C-DUG-05 | `react_to` is one hop and never cascades. | A, B |
| C-DUG-06 | Same seed replays the same boards; snapshots keep `reason` on every decision. | A, B |

There is no tier C: the facts are guard inequalities, state-isolation checks
and single-step call contracts.

## Checker

```bash
python tools/constraints/check.py --domain dugout --check --print-summary
python tools/constraints/check.py --domain dugout --plants --print-summary
python tools/constraints/check.py --domain dugout --oracle scripts/sim/match_engine/dugout_constraints.gd
```

Tier A is `DugoutConstraints.audit`. Tier B is the plant corpus and seeded
replays in `tests/test_dugout_constraints.gd`.
