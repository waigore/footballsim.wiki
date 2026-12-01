# Evidence — issue #827 (match-phase registry and checker)

- Issue: https://github.com/waigore/footballsim/issues/827
- Parent: [#826](https://github.com/waigore/footballsim/issues/826)
- PRs: https://github.com/waigore/footballsim/pull/832 (merged)
- Platform(s) exercised: Linux desktop, headless checkers only. No
  player-visible change; desktop and mobile play are untouched.

## Expected

The `match-phase` domain has one machine view — registry, prose mirror, domain
doc, checker CLI, ownership entries, plant corpus and the tier-1 lint job — so
the oracle, fuzz and Alloy tiers can read the same `C-PHASE-01..11` IDs without
drift.

## Proof

### The registry and the prose mirror list the same IDs

Comparing `data/match_phase_constraints.json` with `data/match_phase_constraints.md`:

```text
registry ids: 11 | prose ids: 11 | identical: True
```

Tiers recorded in `data/match_phase_constraints.json`:

| Tier | Predicates | Note |
|------|------------|------|
| A, B, C | `C-PHASE-01..06` | oracle ships in #829, Alloy in #828 |
| C | `C-PHASE-07..11` | tier A and B land with the offside engine, #806 |

### The checker runs the agreed gates

```text
$ python tools/check_match_phase_constraints.py --self-test
self-test: the match-phase registry, plant, oracle and model shapes were caught

$ python tools/check_match_phase_constraints.py --check --print-summary
11 predicates, 11 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_match_phase_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 12 plants, 1 controls, 11 alloy maps

$ python tools/check_match_phase_constraints.py --oracle scripts/sim/match_engine/match_phase_constraints.gd
(exit 0)

$ python tools/check_match_phase_constraints.py --alloy tools/formal/match_phase/model.als
(exit 0)

$ python tools/check_constraints_all.py --check
11 registries, 133 facts, 0 pending
```

Every `--plants` entry names an expected ID, so a plant that stops tripping its
predicate fails the lint. One entry is the `miss` control
(`offside_reset_missed`): it must stay quiet, and the control count above shows
it is present and silent.

### Ownership resolves, including the send-off citation

```text
C-PHASE-01..11          owner: match-phase
C-MATCH-09              owner: match-report, cited_by: [match-phase]   (send-off)
```

### The tier-1 lint job runs in CI

`match-phase-constraints-lint` in `ci.yml` (steps: `--self-test`, `--check`,
`--plants`, `--oracle`, `--alloy`) passed on the merge commit of #832:

```text
run 46563880471  commit 0c774fb  match-phase-constraints-lint: success (11 steps)
https://github.com/waigore/footballsim/actions/runs/46563880471
```

## Notes

`docs/match-phase-constraints.md` is the domain page and stays inside the
500-word docs budget; `docs-lint` passes on it. The Alloy model (#828) and the
runtime oracle (#829) both already read this registry, which is why the same PR
carried their files; their own acceptance runs are recorded on their pages.
