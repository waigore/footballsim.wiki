# Evidence — issue #940

- Issue: https://github.com/waigore/footballsim/issues/940
- PRs: https://github.com/waigore/footballsim/pull/943 (merged as `26e55b4`)
- Platform(s) exercised: macOS arm64, pinned Alloy 6.2.0 jar on OpenJDK 21

## Expected

The tier-2 gate on `main` should pass. The scheduled run
(https://github.com/waigore/footballsim/actions/runs/46892645594) failed on one
job only — `alloy (availability)`. Every other job in that run was green:
shards 1–4, coverage-gate, census, ux-vlm-catalogue, and the other ten fuzz
legs. The final `sticky ci-tier2 issue` job still filed this issue because the
alloy job's failure is enough to fail the gate.

So the acceptance is narrow: the availability Tier C model must parse and prove,
along with its broken variants.

## Proof

### Logs

The failure was a hard parse error, not a counterexample:

```text
FAIL alloy: model.als did not run: [main] ERROR alloy - excuting sub command
CLI:exec error Syntax error in .../tools/formal/availability/model.als at
line 49 column 3:
There are 1 possible tokens that can appear here:
}
```

Line 49 was `sig Heal`'s field list:

```alloy
sig Heal {
  before: set Absence,
  after: set Absence,
  ...
}
```

`before` and `after` are reserved temporal operators in Alloy 6, so the
signature was a syntax error and the model never ran. Reproduced locally against
the same pinned jar with the pre-fix file from `3fea943` — identical error at
the same line and column.

The fields are now `beforeTick` / `afterTick` in `model.als` and in the two heal
broken variants (`heal_skips_same_month`, `due_date_skewed`). No fact, assert,
check or scope changed meaning, so the proof is the same one the availability
registry describes.

After the fix, on merged `main` (`26e55b4`):

```text
$ python3 tools/check_alloy.py --jar .gd-tools/alloy.jar \
    --model tools/formal/availability/model.als \
    --broken-from data/availability_plants.json
alloy: model.als clean and satisfiable; 10 broken variant(s) caught
```

All 15 models under `tools/formal/*/model.als` were parse-checked against the
same jar and none reports a syntax error, so this class of breakage is not
sitting elsewhere.

The other availability gates and the suites:

```text
$ python3 tools/check_availability_constraints.py --check --alloy \
    tools/formal/availability/model.als --print-summary
13 predicates, 13 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ gd-tools test tests/test_availability_constraints.gd \
    tests/test_availability_fuzz.gd tests/test_season_availability.gd
All 68 test(s) passed.
```

`lint_docs_words.py`, `lint_no_comments.py` and `lint_arch.py` all pass.

## Notes

All issue tasks are done: the model parses and proves, the broken variants are
caught, and no wiki rule changed, so there was no wiki follow-up to make.

One gap is worth recording rather than fixing here: the tier-1 drift gate
(`check_availability_constraints.py --alloy`) reads the model as text — it
matches `C-*` identifiers and assert lines but never parses it. A syntax error
therefore cannot be caught until the tier-2 `alloy` job runs, up to 8 hours
later. The same gap let issue #884 through on the `added_time` model.
