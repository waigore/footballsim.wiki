# Evidence — issue #769

- Issue: https://github.com/waigore/footballsim/issues/769
- PRs: https://github.com/waigore/footballsim/pull/773 (merged)
- Platform(s) exercised: GitHub Actions (ubuntu-latest) tier-2 jobs; the same
  Alloy 6.2.0 jar pinned by the workflow, run locally

## Expected

The scheduled tier-2 gate on `main` failed. Every job must pass: the full suite
in four shards, the 90% merged coverage gate, census, the UX VLM catalogue, the
Tier B fuzz seeds and the Tier C Alloy models.

## Root cause

Two jobs were red in run `46394720672`:

- `tests-full shard 1/4` — `tests/test_impact_map.gd` lost `test_cup_settle.gd`
  from the cup-settle selection. Later merges (`#767`) repaired the impact map;
  the test passes on current `main` (`7 passed`).
- `alloy (interest)` — the model never parsed. `tools/formal/interest/model.als`
  used `Bool` on `played` and `watched` without declaring the sig, and used the
  flag as a formula (`not f.played`, `f.watched`). Alloy refused the file, so
  the job failed before it proved anything. The model arrived with `#753`.
  The next scheduled run (`46396526513`) failed on `alloy (interest)` alone.

Reproduced locally with the pinned jar on the pre-fix file:

```text
$ java -jar alloy.jar exec -q -t json -o - -c "C_*" old_model.als
[main] ERROR alloy - excuting sub command CLI:exec error Syntax error in
old_model.als at line 9 column 15:
The name "Bool" cannot be found.
```

## Fix

- `model.als` and `broken/followed_on_auto.als` declare `Bool`, `True` and
  `False`, the same shape as the availability, lineup and season-geometry
  models, and the rule reads `f.played = False` / `f.watched = True`.
- The broken variant drops the facts, so `C_INT_02` must produce a
  counterexample; the model keeps the fact so the assert holds and `sanity`
  finds an instance.

## Proof

### Logs — post-merge tier-2 run `46412371560` on `main` @ `a98212b`

```text
alloy (interest): success
$ python tools/check_interest_constraints.py --check --alloy tools/formal/interest/model.als
3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
alloy: model.als clean and satisfiable; 1 broken variant(s) caught
```

Local replay of the same two steps, plus the registry corpus:

```text
$ python tools/check_interest_constraints.py --check --alloy tools/formal/interest/model.als
3 predicates, 3 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

$ python tools/check_alloy.py --jar alloy.jar \
    --model tools/formal/interest/model.als --broken-from data/interest_plants.json
alloy: model.als clean and satisfiable; 1 broken variant(s) caught

$ python tools/check_interest_constraints.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 3 plants, 1 controls, 1 alloy maps

$ python tools/check_constraints_all.py --check
10 registries, 91 facts, 0 pending
```

Shard-1 regression, current `main`:

```text
$ gd-tools test tests/test_impact_map.gd
│     7 │      7 │      0 │       0 │    2.09s │
[OK] All 7 test(s) passed.
```

## Notes

- `C-INT-02` (every unplayed fixture that involves a followed club is Watch) has
  its Tier C check back: the model is satisfiable and the `followed_on_auto`
  plant is caught.
- No game code, data or CI wiring changed — one model file and its broken
  variant.
