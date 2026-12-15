# Evidence — issue #996

- Issue: https://github.com/waigore/footballsim/issues/996
- PRs: https://github.com/waigore/footballsim/pull/1785 (merged `c5848d80`)
- Platform(s) exercised: headless sim on macOS (desktop and mobile share the same match engine, restart hold, commentary renderer and added-time board)

## Expected

A late leading side with time-wasting active visibly holds a goal kick, corner or free kick past 2.4 s, triggers one plain-English referee-watch commentary cue and adds one credit to the 90:00 added-time board; routine short holds and already-credited stoppages add none.

## Proof

### Playable hold trace (seed 996, second half, 75:00, MUN leading 1-0, time-wasting 0.6)

```text
HOLD wait=4.50 credits=1 credited=true phase=play
EVENT restart_wait | MUN are still organising.
EVENT restart_delay | MUN drag out the goal kick — the referee taps his watch.
BOOKED_HOLD wait=3.60 credits=1 credited=true delay_cues=0
```

The goal kick held past 2.4 s and earned one credit plus one distinct delay cue; the booked foul's free kick held 3.6 s and earned no extra credit or cue.

### Formal verification

```text
added-time: 7 predicates, 7 with tiers, 0 deferred, 10 plants, 1 controls, 9 alloy maps
match-phase: 34 predicates, 34 with tiers, 0 deferred, 42 plants, 1 controls, 31 alloy maps
alloy: model.als clean and satisfiable; 9 broken variant(s) caught
constraints-lint: All 31 domains and the cross-domain pass passed.
```

### Tests and smoke

```text
gd-tools test (14 impacted suites): 635 passed, 0 failed
patch coverage: 85% vs 80% required (PASS)
e2e smoke: SMOKE OK ENG-MUN1 1-1 ENG-MCI1 seed=1000 ticks=338194 wall=41.6s
```

## Notes

- Code and tests: deliberate hold floor in `MatchRestarts.should_wait`, `significant_restart` crediting at 2.4 s with `restart["credited"]` guarded across card/injury/substitution and snapshots, and the `restart_delay` commentary cue.
- Wiki follow-ups finished: Added time, Restarts, Match, Added time constraints, Match phase constraints, plus `DR-20261215-04` and the design record index/changelog.
- Formal verification finished: `C-ADDED-07` oracle, plants, Alloy model and broken variants; `C-PHASE-26` oracle and predicate text updated.
- CI: all required checks passed; the `ai-bench-report` path filter was narrowed from `*ai*.gd` to `*_ai*.gd` because the old glob also matched `*constraints*.gd` files.
