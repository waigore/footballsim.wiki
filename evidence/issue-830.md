# Evidence — issue #830 (match-phase seeded fuzz)

- Issue: https://github.com/waigore/footballsim/issues/830
- Parent: [#826](https://github.com/waigore/footballsim/issues/826)
- PRs: https://github.com/waigore/footballsim/pull/832 (merged, `0c774fb`),
  https://github.com/waigore/footballsim/pull/838 (the corpus guard)
- Platform(s) exercised: Linux desktop, headless only (`gd-tools test`, Godot
  4.7.2) plus the tier-2 CI job. No player-visible change, so there is nothing to
  screenshot; desktop and mobile play are untouched.

## Expected

From the issue:

- the fuzz catches each planted breach it owns;
- a clean run has no false positives;
- it runs in ≤2 min on tier 2;
- no player-visible change;
- formal verification: the registry lists the predicates, the prose mirror
  matches, and the resolver proves the invariant in the documented harness.

## Proof

### The suite, the plants and the clean corpus

```text
$ gd-tools test --timeout 300 tests/test_match_phase_fuzz.gd
Total 4 · Passed 4 · Failed 0 · Skipped 0 · 0.18s

passed  test_generated_sequences_keep_the_phase_facts     200 seeds
passed  test_every_planted_breach_is_caught                6 plants + clean sequence
passed  test_every_tiered_corpus_plant_is_driven_here       corpus vs registry
passed  test_a_clean_sequence_over_extra_time_and_shootout_stays_green
```

`tests/impact_map.toml` gives the suite a narrow domain, so a fuzz or
plant-corpus edit stays inside tier 1.

### Every planted breach the fuzz owns is caught

Each plant from `data/match_phase_plants.json` whose predicate owns tier A or B
was driven through `MatchPhaseConstraints.replay()` headless, and the reported
breach ID compared with the plant's `expected`:

```text
plant=illegal_phase_transition expected=C-PHASE-01 tripped=["C-PHASE-01"] caught=true
plant=goal_wrong_kickoff       expected=C-PHASE-02 tripped=["C-PHASE-02"] caught=true
plant=open_period_gate         expected=C-PHASE-03 tripped=["C-PHASE-03"] caught=true
plant=restart_wrong_cause      expected=C-PHASE-04 tripped=["C-PHASE-04"] caught=true
plant=score_drift              expected=C-PHASE-05 tripped=["C-PHASE-05"] caught=true
plant=sendoff_returns          expected=C-PHASE-06 tripped=["C-PHASE-06"] caught=true
plant=control_noop             expected=none        tripped=[]        caught=true
plant=control_extra_time_shootout expected=none    tripped=[]        caught=true
```

Every plant tripped exactly its own ID; the `miss` control and the clean
extra-time / shootout sequence stayed silent.

The other five corpus entries (`offside_misplaced`, `offside_position_only`,
`offside_reset_missed`, `offside_from_restart`, `two_whistles`) name
`C-PHASE-07..11`, which the registry tiers as **C only** until the offside engine
lands in [#806](https://github.com/waigore/footballsim/issues/806). They are
proved by the Alloy model — see [evidence/issue-828](issue-828). PR #838 turned
that split into a checked guard rather than a hand-kept list: the suite now reads
the corpus and the registry and fails when a plant whose predicate owns tier A or
B is not driven here.

### The clean sweep has no false positives

```text
probe sweep seeds=200 steps=4966 failures=0
  phases=["full_time","goal","half_time","play","restart"]
```

200 seeded sequences (4966 replayed steps, each with random restarts of all five
kinds, goals, and the half-time/full-time gates) reported zero breaches. Extra
time and the shootout are covered by the dedicated clean sequence above, because
the generated corpus stops at full time.

### It fits the tier-2 budget

```text
run 46573596412  workflow_dispatch  main @ 2618b42
  match-phase-fuzz  success  04:08:39Z -> 04:09:20Z  (41 s wall clock)
https://github.com/waigore/footballsim/actions/runs/46573596412
```

41 seconds against the 120-second acceptance and the job's 10-minute timeout. Locally
the same command takes ~50 s end to end, of which 0.18 s is the suites and the rest
is Godot start-up and project import.

### The registry and the prose mirror agree

```text
$ python tools/check_match_phase_constraints.py --check --plants \
    --oracle scripts/sim/match_engine/match_phase_constraints.gd \
    --alloy tools/formal/match_phase/model.als --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 11 alloy maps   (exit 0)

$ python tools/check_match_phase_constraints.py --self-test
self-test: the match-phase registry, plant, oracle and model shapes were caught  (exit 0)
```

### No player-visible change

PR #832 touched `data/`, `docs/`, `scripts/sim/match_engine/`, `tests/`, `tools/`
and the two workflows; **no** `scenes/`, `ui/` or `assets/` file changed. PR #838
touches `tests/test_match_phase_fuzz.gd` only. The engine edit is an oracle call
that does nothing unless a test enables it.

## Notes

| Issue acceptance | Proof |
|------------------|-------|
| Fuzz catches each planted breach | per-plant table, 6 of 6 tier A/B plants; corpus guard in #838 |
| Clean run has no false positives | 200 seeds / 4966 steps, 0 failures; extra-time + shootout sequence green |
| Runs in ≤2 min on tier 2 | CI job 41 s; local suite 0.18 s |
| No player-visible change | file list above; no scene, UI or asset file |
| Registry lists the predicates; prose mirror matches | `--check` exit 0; `--self-test` exit 0 |

The tier-C half of the domain (`C-PHASE-07..11`, the offside sub-state) is
recorded on [evidence/issue-828](issue-828); its tiers A and B are deferred to
#806 by the registry, as the issue states.
