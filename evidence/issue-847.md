# Evidence — issue #847

- Issue: https://github.com/waigore/footballsim/issues/847
- PRs: https://github.com/waigore/footballsim/pull/862 (merged)
- Platform(s) exercised: headless sim (desktop and mobile share one engine), plus the
  tier-1 constraint lints. No player-visible change, so there is nothing to screenshot.

## Expected

From the issue: `C-PHASE-07..11` stop being model-only. Tier A checks the offside
predicates (or the observe-only note goes away), tier B fuzz covers the offside
plants, and the registry rows keep `A`/`B` with no model-ahead deferral.

## Proof

### The switch that was the gap

The registry said `A, B, C` since #806, but `MatchPhaseOffside` carried its own
`enabled` flag. Enabling the domain oracle only set `MatchPhaseConstraints.enabled`,
so the whole offside sub-state stayed silent while the predicate read as proved:

```text
before  MatchPhaseConstraints.enabled = true
        MatchPhaseOffside.enabled    = false   -> no offside check ran
after   MatchPhaseConstraints.enabled = true
        MatchPhaseOffside.enabled    = true    -> C-PHASE-07..11 run
```

The setter on the domain flag arms the sub-state, and `test_the_one_switch_arms_the_offside_sub_state`
proves both directions: silent while the domain is off, and a real breach reported as
soon as it is on.

### Tier A scopes

| Scope | Commit point | Fact |
|-------|--------------|------|
| `mark` | `_mark_offside_at_kick` | C-PHASE-07 position |
| `whistle` | `_offside` | C-PHASE-08 involvement, C-PHASE-11 one whistle |
| `claim` | `_claim_ball` | C-PHASE-09 reset |
| `keep` | keeper claim, blocked shot | C-PHASE-09 a block or save keeps it |
| `restart`, `exempt` | executed restart | C-PHASE-10 direct restarts are exempt |

### Registered plants and Alloy witnesses

```text
python tools/check_match_phase_constraints.py --check --plants --print-summary
11 predicates, 11 with tiers, 0 deferred, 18 plants, 1 controls, 14 alloy maps
```

Three plants are new and each maps to its broken Alloy variant:

| Plant | Fact | Alloy |
|-------|------|-------|
| `offside_whistle_no_involvement` | C-PHASE-08 | `offside_involvement` |
| `offside_block_reset` | C-PHASE-09 | `offside_reset` |
| `offside_direct_restart` | C-PHASE-10 | `offside_restart` |

`tests/test_match_phase_fuzz.gd` drives every one of them through the oracle, so tier B
and tier A share the witness the parity gate asks for.

### Test runs

```text
tests/test_match_offside.gd + test_match_phase_fuzz.gd + test_match_phase_constraints.gd
46 passed, 0 failed

tier-1 impacted suites (tools/select_impacted_tests.py --base origin/main)
314 passed, 0 failed

python tools/check_match_phase_constraints.py --self-test --check --plants
  --oracle scripts/sim/match_engine/match_phase_constraints.gd
  --alloy tools/formal/match_phase/model.als        exit 0
python tools/check_constraints_all.py --self-test --check
  11 registries, 142 facts, 0 pending                 exit 0

tools/lint_no_comments.py   614 in-scope files comment-free
tools/lint_docs_words.py    all 25 docs <= 500 words
tools/lint_arch.py          OK
gd-tools lint scripts tests  no new findings (1270 before, 1270 after)

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
  61 changed lines, 54 covered (89%) — PASS
```

## Notes

- Registry rows for `C-PHASE-07..11` already read `A, B, C` with no `deferred` block, so
  `--check` reports 0 deferred: the model-ahead gap #852 recorded for #847 is closed by
  making tier A actually run, not by editing the rows.
- The e2e smoke leg exceeds its own 211 s budget on this shared machine; the same
  failure reproduces on clean `origin/main` with none of these commits, so it is not a
  regression from this work.
- No player-visible change: the oracle runs only in tests, and the phase snapshot
  returns an empty dictionary when tier A is off, so the block and claim paths keep
  their previous cost.
