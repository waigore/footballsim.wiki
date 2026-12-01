# Evidence — issue #829 (match-phase runtime oracle)

- Issue: https://github.com/waigore/footballsim/issues/829
- Parent: [#826](https://github.com/waigore/footballsim/issues/826)
- PRs: https://github.com/waigore/footballsim/pull/832 (merged, `0c774fb`)
- Platform(s) exercised: Linux desktop, headless checks only (`gd-tools test`
  and `godot --headless`). No player-visible change, so desktop and mobile play
  are untouched and there is nothing to screenshot; the proof is logs and
  engine-oracle output, as for [#827](evidence/issue-827).

## Expected

`scripts/sim/match_engine/match_phase_constraints.gd` checks the engine at
every natural commit — kickoff, restart, goal, half-time, extra time, full
time, shootout, play — and reports a named breach for `C-PHASE-01..06`:

- the oracle's DEFERRED table matches the registry;
- planted illegal transitions trip the named IDs;
- no check runs in the game loop;
- no player-visible change.

## Proof

### The DEFERRED table matches the registry

```text
$ python tools/check_match_phase_constraints.py --check --plants \
    --oracle scripts/sim/match_engine/match_phase_constraints.gd --print-summary
11 predicates, 11 with tiers, 0 deferred, 12 plants, 1 controls, 11 alloy maps

$ python tools/check_match_phase_constraints.py --oracle \
    scripts/sim/match_engine/match_phase_constraints.gd
(exit 0)
```

The oracle declares `const DEFERRED := []` and the registry defers nothing, so
they agree. Tier A owns `C-PHASE-01..06`; `C-PHASE-07..11` are tier C only in
the registry because the engine has no offside phase until #806, so the oracle
is not expected to carry them yet.

### Planted illegal transitions trip the named IDs

Each plant from `data/match_phase_plants.json` was driven through the real
engine and then through `MatchPhaseConstraints.audit()`, headless, at the same
break points the suite uses. Every plant tripped exactly its own ID, and the
`miss` control stayed silent:

```text
plant=illegal_phase_transition expected=C-PHASE-01  tripped=["C-PHASE-01"]
plant=goal_wrong_kickoff       expected=C-PHASE-02  tripped=["C-PHASE-02"]
plant=open_period_gate         expected=C-PHASE-03  tripped=["C-PHASE-03"]
plant=restart_wrong_cause      expected=C-PHASE-04  tripped=["C-PHASE-04"]
plant=score_drift              expected=C-PHASE-05  tripped=["C-PHASE-05"]
plant=sendoff_returns          expected=C-PHASE-06  tripped=["C-PHASE-06"]
plant=control_noop             expected=none        tripped=[]
```

The planted states: a `full_time -> play` transition, a kickoff for the side
that just conceded, extra time with no required winner, a throw-in to the side
that last touched, a score with no goal event, and a sent-off player back on
the pitch.

The committed suite covers the same ground and the clean path:

```text
$ gd-tools test --timeout 180 tests/test_match_phase_constraints.gd
Total 10 · Passed 10 · Failed 0 · Skipped 0 · 0.34s

passed  test_the_registry_reads_eleven_predicates
passed  test_the_engine_commits_stay_clean
passed  test_the_shootout_commits_stay_clean
passed  test_an_illegal_transition_trips_the_first_fact
passed  test_a_kickoff_for_the_wrong_side_trips_the_goal_fact
passed  test_extra_time_without_a_winner_trips_the_gate_fact
passed  test_a_throw_in_for_the_wrong_side_trips_the_restart_fact
passed  test_a_score_without_goals_trips_the_score_fact
passed  test_a_returning_sent_off_player_trips_the_send_off_fact
passed  test_the_oracle_stays_off_unless_enabled
```

### The oracle listens at the engine's commit points

```text
scripts/sim/match_engine/match_engine_clock.gd:93      audit("kickoff")
scripts/sim/match_engine/match_engine_restarts.gd:54   audit("restart")
scripts/sim/match_engine/match_engine_restarts.gd:173  audit("play")
scripts/sim/match_engine/match_engine_restarts.gd:183  audit("play")
scripts/sim/match_engine/match_engine_rules.gd:141     audit("goal")
scripts/sim/match_engine/match_engine_clock.gd:168     audit("half_time")
scripts/sim/match_engine/match_engine_decider.gd:21    audit("et_break")
scripts/sim/match_engine/match_engine_decider.gd:65    audit("et_break")
scripts/sim/match_engine/match_engine_clock.gd:204     audit("full_time")
scripts/sim/match_engine/match_engine_shootout.gd:29   audit("shootout")
```

### No check runs in the game loop

`MatchPhaseConstraints.enabled` is `false` by default and `audit()` returns
`{"ok": true, "skipped": true, …}` without touching the engine. The only
assignments of `enabled = true` in the tree are in `tests/`:

```text
$ grep -rn "MatchPhaseConstraints.enabled" --include=*.gd .
tests/test_match_phase_constraints.gd:6    enabled = true
tests/test_match_phase_constraints.gd:26   enabled = true
tests/test_match_phase_constraints.gd:181  enabled = true
(no hit under scripts/, scenes/, ui/ or autoload/)
```

The suite pins that: `test_the_oracle_stays_off_unless_enabled` audits a
mangled score with the oracle off and asserts the report is `skipped` and no
breach is logged.

### No player-visible change

PR #832 touched `data/`, `docs/`, `scripts/sim/match_engine/`, `tests/`,
`tools/` and the two workflows; no `scenes/`, `ui/` or `assets/` file changed.
The engine edits add an `audit()` call at each commit point and nothing else,
and that call is a no-op unless a test enables it, so the tick cost and the
displayed match are unchanged.

### The CI gate ran green

`match-phase-constraints-lint` in `ci.yml` on the merge commit of #832 passed,
including the oracle step:

```text
job 142357871775  match-phase-constraints-lint: success (7 steps)
  4 Prove the checker catches its samples: success
  5 Check the registry against the prose mirror: success
  6 Check the plant corpus against the registry: success
  7 Check the oracle's deferred table: success
  8 Check the Alloy model declares every tier-C id: success
https://github.com/waigore/footballsim/actions/runs/46563880471
```

`main` has moved past `0c774fb` since (UI-only commits); the oracle file is
unchanged, and the same job re-runs whenever the domain paths move.

## Notes

Acceptance mapped one-to-one:

| Issue acceptance | Proof |
|------------------|-------|
| DEFERRED table matches the registry | `--oracle` exits 0; 0 deferred on both sides |
| Planted illegal transitions trip the named IDs | live probe table + six trip tests |
| No check runs in the game loop | `enabled` false by default, tests-only assignment, `skipped` report test |
| No player-visible change | PR file list has no scene/UI file; audit is a no-op when off |

Formal verification for this issue (tier A of the match-phase domain) is the
oracle itself: the registry lists the predicates, the prose mirror matches
(`--check` green), and the resolver proves them in the documented harness above
and in the tier-1 lint job. The Alloy half of the domain is [#828](evidence/issue-828);
`C-PHASE-07..11` tier A lands with the offside engine in #806.
