# Evidence — issue #908

- Issue: https://github.com/waigore/footballsim/issues/908
- PRs: https://github.com/waigore/footballsim/pull/1260 (merged)
- Platform(s) exercised: desktop + mobile share the same match engine; the
  proof below is headless engine/sim (no platform-specific path).

## Expected

A keeper uses his hands only where the law allows. Inside his own area never on
a teammate's deliberate kick or direct throw-in, never a re-handle after his own
release, and not for more than eight seconds; outside his area he is an ordinary
handball. Each offence lands as the real restart (direct free kick outside,
indirect free kick inside, an eight-second corner at the nearer flag). The
keeper AI plays the legal option first, so a back pass and a teammate throw-in
are played with his feet, a legal shot or cross can still be held or parried and
then kicked after the short hold, and a held catch is never stripped.

## Proof

### Tests

`gd-tools test tests/test_keeper_hands.gd` — 20 pass:

```text
┌───────┬────────┬────────┬─────────┬──────────┐
│ Total │ Passed │ Failed │ Skipped │ Duration │
│    20 │     20 │      0 │       0 │    0.5s  │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 20 test(s) passed.
```

The suite covers each rule and the player-visible checks:

- a legal shot inside the box is still held (and starts the hand clock)
- a back pass and a teammate throw-in are indirect free kicks, never saves
- handling outside the box is a direct free kick
- a re-handle after release is an indirect free kick
- holding past eight seconds is a corner at the nearer flag
- a held catch is never stripped
- a caught ball is released after the short hold
- a back pass is played with the feet (AI avoid)
- the short kick needs every gate (possession > 0.58, pressure < 0.9, roll, outlet)

`gd-tools test` over the impacted suites — 461 pass, patch coverage 88% (gate 80%).

### Formal verification

`C-PHASE-27..33` in the match-phase domain, proved across all tiers:

```text
python tools/check_match_phase_constraints.py --check  →  33 predicates, 0 deferred
python tools/check_match_phase_constraints.py --plants →  41 plants, 30 alloy maps, 1 control
python tools/check_alloy.py --model tools/formal/match_phase/model.als
  --broken-from data/match_phase_plants.json
  →  alloy: model.als clean and satisfiable; 30 broken variant(s) caught
```

### Engine smoke

The sim-only e2e match runs to full time with the new handling path:

```text
SMOKE OK ENG-MUN1 1-2 ENG-MCI1 seed=1000 ticks=335321 wall=45.1s
```

## Notes

Wiki follow-ups done in the same run: Open play (goalkeeping), Match AI, Handball,
Match phase constraints, plus DR-20261206-04 with the index and changelog. The
restart kinds, the mark and the keeper exemption for a legal catch in his own
area stay as already settled; this work only adds the Law 12 handling bans, the
eight-second corner and the AI avoid path.
