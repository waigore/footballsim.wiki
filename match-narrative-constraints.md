# Match narrative constraints

The watched-match narrative layer's named invariants. The machine view is
`data/match_narrative_constraints.json`; this page mirrors the offline mirror
so both move in the same change.

The read-once Match Narrative Context loads the season's stakes once when the
briefing opens and the broadcast narrator reuses that snapshot without touching
SQLite or the match RNG.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-NARR-01 | For any match seed, the event stream's structural fields (type, team, player, minute, clock, position and card/goal flags), the goal sheet, both teams' stats, the final score, the shootout score and the final RNG state are identical with the narrative context attached or absent; only commentary text may differ. | A, B |
| C-NARR-02 | Every narrative claim (milestone count, provisional table place, aggregate state, shootout winner, club streak, ban trigger) equals the season ledger's own computation for the same state, and Half-Time never emits a settled claim. | A, B |
| C-NARR-03 | The stake priority is a total order: aggregate or knockout swing, then live-table swing, then season-goal milestone, then Golden Boot lead change, then former club, then manager lifeline, then ban-triggering booking; the chosen subplot line is the highest-priority applicable distinct stake and never repeats the News headline, a category, or a player. | A |
| C-NARR-04 | Standalone friendlies, season pre-season friendlies and abandoned matches emit no competitive narrative stakes, subplots, consequence takeaways or season commentary, and a live shootout emits no consequence line. | A, B |

## Checker

```bash
python tools/constraints/check.py --domain match-narrative --check --print-summary
python tools/constraints/check.py --domain match-narrative --oracle scripts/sim/commentary/commentary_constraints.gd
```

Tier A is the runtime oracle in `scripts/sim/commentary/commentary_constraints.gd`.
Tier B is the seeded sweep in the pre-match suite, which repeats the comparisons
across seeds and a pre-season friendly.
