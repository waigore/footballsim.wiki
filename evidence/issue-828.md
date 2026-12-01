# Evidence — issue #828 (match-phase Alloy model)

- Issue: https://github.com/waigore/footballsim/issues/828
- Parent: [#826](https://github.com/waigore/footballsim/issues/826)
- PRs: https://github.com/waigore/footballsim/pull/832 (merged, `0c774fb`)
- Platform(s) exercised: Linux desktop (Java 21, Alloy 6.2.0) plus the tier-2 CI
  job. Headless only; no player-visible change.

## Expected

- the model declares every tier-C ID and the registry drift gate passes;
- `check_alloy.py` proves the model at the declared scopes;
- every broken variant yields a counterexample;
- the tier-2 job runs in ≤10 min;
- no player-visible change.

## Proof

### The model declares every tier-C ID

```text
$ python tools/check_match_phase_constraints.py --check --plants \
    --alloy tools/formal/match_phase/model.als --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 11 alloy maps   (exit 0)
```

`tools/formal/match_phase/model.als`: 11 asserts `C_PHASE_01..11`, one `check`
each at an explicit scope, and one `run sanity` that requires a satisfiable fact
base:

```text
asserts:       11   (C_PHASE_01 .. C_PHASE_11)
scopes:        1-2 of each signature per check, 3 Team, 8 Int
sanity:        run sanity { some Offside } for 1 Transition, 1 Goal, 1 Gate,
               1 Restart, 1 Score, 1 Kick, 1 SentOff, 2 Offside, 3 Team, 8 Int
```

Phases, restart kinds and causes are modelled as one-signature extensions of
`Phase`, `RestartKind` and `Cause`, so an illegal transition or a wrong restart
kind has to be written down as a transition or a `Restart` row rather than
smuggled in as string data. The offside sub-state carries position, involvement,
deliberate play, deflection, save, restart kind and the whistle count.

### The model is clean and every broken variant is caught

The pinned jar (Alloy 6.2.0) is the one CI downloads; the checksum matched the
workflow's `ALLOY_SHA256`.

```text
alloy.jar sha256  6b8c1cb5bc93bedfc7c61435c4e1ab6e688a242dc702a394628d9a9801edb78d

$ python tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/match_phase/model.als \
    --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 11 broken variant(s) caught
```

Per-variant run, one solver call each (`-c C_*` for the model, default run for a
variant); `instances` is Alloy's counterexample count:

```text
variant                            fact        instances  verdict          secs
model.als                          C_* (11 asserts)      0  clean             6.8
model.als                          sanity (facts)        1  satisfiable       2.9
broken/illegal_transition.als      C-PHASE-01            1  counterexample    2.1
broken/goal_wrong_kickoff.als      C-PHASE-02            1  counterexample    2.2
broken/open_gate.als               C-PHASE-03            1  counterexample    1.7
broken/restart_cause.als           C-PHASE-04            1  counterexample    1.7
broken/score_drift.als             C-PHASE-05            1  counterexample    2.7
broken/sendoff_return.als          C-PHASE-06            1  counterexample    1.7
broken/offside_position.als        C-PHASE-07            1  counterexample    1.6
broken/offside_involvement.als     C-PHASE-08            1  counterexample    1.8
broken/offside_reset.als           C-PHASE-09            1  counterexample    1.7
broken/offside_restart.als         C-PHASE-10            1  counterexample    1.8
broken/two_whistles.als            C-PHASE-11            1  counterexample    2.0
total variants: 11   wall clock 30.7 s for all 13 runs
```

Every variant drops or inverts its own fact and is caught; no variant is caught by
someone else's fact, because each file asserts a single `C_PHASE_*`.

`C_PHASE_11` (one whistle per phase) and `C_PHASE_09` (deliberate play resets) are
abstract orderings over the offside row, not geometry: the metre margins stay in
unit tests, as the issue scopes them.

### It fits the tier-2 budget

```text
run 46573596412  workflow_dispatch  main @ 2618b42
  alloy (match_phase)  success  04:09:10Z -> 04:09:29Z  (19 s wall clock)
    Download and verify the pinned Alloy jar   success
    Drift gate                                 success
    Prove the model and every broken variant    success
https://github.com/waigore/footballsim/actions/runs/46573596412
```

19 seconds against the 600-second acceptance, so the job sits well inside its
`timeout-minutes: 10`. It is a tier-2 only job: Alloy never gates a PR merge.

### No player-visible change

PR #832 changed `data/`, `docs/`, `scripts/sim/match_engine/`, `tests/`, `tools/`
and the two workflows. No `scenes/`, `ui/` or `assets/` file is in the diff.

## Notes

| Issue acceptance | Proof |
|------------------|-------|
| The model declares every tier-C ID; `--alloy` passes | `--check --alloy` exit 0; 11 asserts, 11 `check`s |
| `check_alloy.py` proves the model at the declared scopes | `check_alloy.py` exit 0; per-assert scopes listed above |
| Every broken variant yields a counterexample | 11 of 11, one per fact |
| The tier-2 job runs in ≤10 min | 19 s in CI |
| No player-visible change | file list above |

The model is deliberately abstract on the two places the engine is: phase and
restart identity are signatures, not strings, and offside position is an ordering
of booleans rather than metres. The container's remaining model gaps are recorded
on [#826](https://github.com/waigore/footballsim/issues/826).
