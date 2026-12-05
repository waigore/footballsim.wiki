# Evidence — issue #914

- Issue: https://github.com/waigore/footballsim/issues/914
- PRs: https://github.com/waigore/footballsim/pull/1187 (merged)
- Platform(s) exercised: macOS desktop at 1600x900 for the screenshots; the same sim core is shared with mobile, and no platform branch was added.

## Expected

A ball that crosses a touchline or goal line is clearly out, coasts up to about
3 m into the run-off (or stops sooner), then the correct throw-in, corner or
goal kick sets at the right spot for this half — never sliding along the
sideline paint and never snapping straight to the restart.

## Proof

### Screenshots

The dev capture drives one exit of each kind at match minute 00:01 and samples
the frame burst at 0.08 s.

| Touchline exit | Goal-line corner | Goal-line goal kick |
|----------------|------------------|---------------------|
| ![ball outside the bottom touchline, coasting](images/issue-914-throw-in-coast.png) | ![ball outside the right goal line near the corner](images/issue-914-corner-coast.png) | ![ball outside the right goal line at mid-width](images/issue-914-goal-kick-coast.png) |
| ![throw-in set on the bottom touchline](images/issue-914-throw-in-restart.png) | ![corner set at the top-right flag](images/issue-914-corner-restart.png) | ![goal kick set 5.5 m in at mid-width](images/issue-914-goal-kick-restart.png) |

Pixel readings for the frames above (1600x900, pitch 68 m across 600 px):
the bottom touchline sits at y=750 and the coasting ball sits at y=768 (about
2.0 m outside); the right goal line sits at x=1260 and the coasting ball sits
at x=1284 (about 3 m outside); the corner restart sits at the top-right flag
(1260,150); the goal-kick restart sits at (1212,450), 5.5 m in and central.

### Logs

A full seed-1000 match run through the real tick loop, watching every out from
crossing to restart:

```text
PROBE seed=1000 ticks=334959 outs=89 breaches=[]
KINDS {"corner":1,"goal_kick":16,"throw_in":72} BAD 0
```

`BAD 0` means no out was touched or claimed during the coast, no coast passed
3.0 m, and every coast lasted at least one tick. Seeds 2000 and 3000 also ran
clean after the run-off clamp (`outs=36` and `outs=73`, `breaches=[]`).

### Shipped checks

- `tests/test_match_laws.gd` — carried ball out, coast ordered before the snap,
  near-stop coast, corner spot, goal-kick spot, mid-coast snapshot.
- `tests/test_engine_rules.gd` — touchline/goal-line out, kind and side, spot.
- `tests/test_match_phase_constraints.gd` — `C-PHASE-17` to `C-PHASE-21`
  oracle facts: touch during the coast, claim during the coast, past 3 m,
  mid-coast snap, wrong kind, wrong spot.
- `tests/test_match_phase_fuzz.gd` — seeded coasts and corrupt restarts.
- `python tools/check_match_phase_constraints.py --check --plants` — 21
  predicates, 28 plants, 21 alloy maps.
- `python tools/check_alloy.py --model tools/formal/match_phase/model.als
  --broken-from data/match_phase_plants.json` — model clean and satisfiable;
  21 broken variants caught.

## Notes

The restart kind, side and spot are locked at the crossing and carried through
the coast as facts. The oracle recomputes them and the restart spot from those
facts, so a wrong kind, side, early snap or moved spot is caught at the restart
commit. The coast keeps the match clock running and does not credit added time.
