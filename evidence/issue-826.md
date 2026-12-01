# Evidence — issue #826 (match-phase constraint domain, container)

- Issue: https://github.com/waigore/footballsim/issues/826
- PRs: https://github.com/waigore/footballsim/pull/832 (registry, oracle,
  fuzz), https://github.com/waigore/footballsim/pull/838 (corpus guard),
  https://github.com/waigore/footballsim/pull/853 (model coverage: halves,
  possession, ordered events), https://github.com/waigore/footballsim/pull/846
  (offside law, the `C-PHASE-07..11` tiers A/B)
- Children: [#827](issue-827) registry, [#828](issue-828) Alloy model,
  [#829](issue-829) runtime oracle, [#830](issue-830) seeded fuzz
- Platform(s) exercised: Linux desktop, headless only (`gd-tools test`, Godot
  4.7.2; Java 21, Alloy 6.2.0) plus the tier-1 lint and tier-2 CI jobs. No
  player-visible change, so there is nothing to screenshot; desktop and mobile
  play are untouched.

## Expected (container theme)

- The model covers phases, halves, restart kinds, possession, score/events, the
  shootout and the offside sub-state.
- Tier-1 lint and the tier-2 Alloy job run in CI; every broken variant fails.
- `C-PHASE-01..06` are proved in all three tiers; `C-PHASE-07..11` are proved in
  the model, with tiers A and B landing in #806.
- Sub-issues cover the agreed workstreams.
- No gameplay change; desktop and mobile unaffected.

## Proof

### The model covers the whole machine

`tools/formal/match_phase/model.als` (on `main` at `9e45390`):

| Dimension | Signature |
|-----------|-----------|
| Phases | `Phase` (`Play, RestartP, GoalP, HalfT, ETBreak, ShootoutP, FullTime`) and `Transition` |
| Halves | `Half` with `HalfIndex` (`First, Second, FirstET, SecondET`), named by `Gate.closes` |
| Restarts | `Restart` with `RestartKind` and `Cause` |
| Possession | `Possession` (`owner`, `loose`, `origin` event) |
| Score/events | `Score`, and one ordered `Event` chain over `Goal`, `Restart`, `Kick`, `SentOff` |
| Shootout | `Gate` to `ShootoutP`, `Kick.countsForScore` |
| Offside | `Offside` (position, involvement, reset, restart exemption, one whistle) |

`C_PHASE_02` proves the event after a goal is the conceding side's kickoff (not
merely that the score moved). `C_PHASE_03` proves each gate closes the right
half and a shootout opens after the second half or the second extra period.
`C_PHASE_04` proves a restart's possession goes to the restart's side.
`C_PHASE_05` proves the score equals the goal-event count.

```text
asserts:        11 (C_PHASE_01 .. C_PHASE_11), one check each at an explicit scope
signatures:     Half, Transition, Gate, Event/Goal/Restart/Kick/SentOff,
                Score, Possession, Offside
sanity:         run { some Offside; some Possession with origin; some Goal with
                next; some Half } - satisfiable
```

### The model proves clean; every broken variant is caught

The pinned Alloy 6.2.0 jar (checksum matches the workflow) is the one CI uses:

```text
alloy.jar sha256  6b8c1cb5bc93bedfc7c61435c4e1ab6e688a242dc702a394628d9a9801edb78d

$ python tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/match_phase/model.als \
    --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 14 broken variant(s) caught

$ python tools/check_match_phase_constraints.py --check --plants \
    --oracle scripts/sim/match_engine/match_phase_constraints.gd \
    --alloy tools/formal/match_phase/model.als --print-summary
11 predicates, 11 with tiers, 0 deferred, 15 plants, 1 controls, 14 alloy maps   (exit 0)
```

14 broken variants, one per fact plus the three the container review added
(`half_gate`, `kickoff_not_next`, `possession_wrong_side`), each caught by its
own single `C_PHASE_*` assert. The whole harness ran in 136 s against the 600 s
tier-2 budget.

### All eleven predicates are proved in all three tiers

#806 landed the offside law, so `C-PHASE-07..11` are now tier `A,B,C` in the
registry rather than model-only. The proof of each tier is on the child pages:

| Tier | Proof | Child page |
|------|-------|------------|
| A | Runtime oracle `MatchPhaseConstraints` + `MatchPhaseOffside` | [#829](issue-829) |
| B | Seeded fuzz `tests/test_match_phase_fuzz.gd` | [#830](issue-830) |
| C | Alloy model `tools/formal/match_phase/` | [#828](issue-828) |

The two suites that carry tiers A and B:

```text
$ gd-tools test --timeout 300 \
    tests/test_match_phase_constraints.gd tests/test_match_phase_fuzz.gd
Total 19 · Passed 19 · Failed 0 · Skipped 0 · 1.93s
[OK] All 19 test(s) passed.
```

### The sub-issues cover the agreed workstreams

#827 registry, #828 Alloy model, #829 runtime oracle, #830 seeded fuzz — each
with its own evidence page, all merged.

### No gameplay change

The container's diffs touch `data/`, `docs/`, `scripts/sim/match_engine/`,
`tests/`, `tools/` and the workflows. No `scenes/`, `ui/` or `assets/` file
changed. The oracle additions are check-only and run only when a test enables
them, so the tick cost and the displayed match are unchanged on desktop and
mobile.

## Notes

| Container acceptance | Proof |
|----------------------|-------|
| Model covers phases, halves, restarts, possession, score/events, shootout, offside | signature table above; #853 added `Half`, `Possession` and the ordered event chain |
| Tier-1 lint and tier-2 Alloy jobs run in CI; every broken variant fails | `match-phase-constraints-lint` and `alloy (match_phase)` green; 14/14 variants caught |
| `C-PHASE-01..06` in all three tiers; `C-PHASE-07..11` in the model with A/B in #806 | registry tiers `A,B,C`; suites 19/19; #846 promoted the offside tiers |
| Sub-issues cover the workstreams | #827, #828, #829, #830 |
| No gameplay change | file list above; no scene/UI/asset file |

This page closes the container review on #826: the earlier gap (no `Half`, no
`Possession`, unordered events) is closed by #853, and the offside tiers A/B
landed with the offside law in #806.
