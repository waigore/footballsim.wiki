# Evidence — issue #769

- Issue: https://github.com/waigore/footballsim/issues/769
- PRs: https://github.com/waigore/footballsim/pull/773 (merged),
  https://github.com/waigore/footballsim/pull/774 (merged)
- Platform(s) exercised: GitHub Actions (ubuntu-latest) tier-2 jobs; the same
  Alloy 6.2.0 jar the workflow pins, run locally; `gd-tools` on the desktop box

## Expected

The scheduled tier-2 gate on `main` failed. Every job must pass: the full suite
in four shards, the 90% merged coverage gate, census, the UX VLM catalogue, the
Tier B fuzz seeds and the Tier C Alloy models.

## Root cause

Two jobs were red in run `46394720672`:

- `alloy (interest)` — the model never parsed. `tools/formal/interest/model.als`
  used `Bool` on `played` and `watched` without declaring the sig, and used the
  flag as a formula (`not f.played`, `f.watched`). Alloy refused the file, so
  the job failed before it proved anything. The model arrived with `#753`.
  The next scheduled run (`46396526513`) failed on `alloy (interest)` alone.
- `tests-full shard 1/4` — `tests/test_impact_map.gd` lost `test_cup_settle.gd`
  from the cup-settle selection. Later merges (`#767`) repaired the impact map;
  the test passes on current `main` (`7 passed`).

A re-dispatched run (`46412371560`) then showed a second suite failure,
`tests-full shard 2/4`. `tests/test_multi_league.gd` simulates a pre-multi save
by dropping `save_competition` and `league_fixture.competition_id`; `#772` made
`open()` skip the full migration for a save already at the current schema, so
`active_from_disk()` and its `hint()` fallback queried tables and columns that
were no longer there. The suite's assertions still passed, but the two
`push_error` lines failed the run ("Godot engine errors were reported").

Reproduced locally with the pinned jar on the pre-fix model:

```text
$ java -jar alloy.jar exec -q -t json -o - -c "C_*" old_model.als
[main] ERROR alloy - excuting sub command CLI:exec error Syntax error in
old_model.als at line 9 column 15:
The name "Bool" cannot be found.
```

and on the pre-fix save code:

```text
$ gd-tools test tests/test_multi_league.gd
1 failed, 16 passed, 0 skipped
Error: Godot engine errors were reported
  at tests/test_multi_league.gd:356 (the reopen)
```

## Fix

- `model.als` and `broken/followed_on_auto.als` declare `Bool`, `True` and
  `False`, the same shape as the availability, lineup and season-geometry
  models, and the rule reads `f.played = False` / `f.watched = True`.
- The broken variant drops the facts, so `C_INT_02` must produce a
  counterexample; the model keeps the fact so the assert holds and `sanity`
  finds an instance.
- `LeagueSaveSchema.active_from_disk()` checks the table exists before
  querying it, and `hint()` checks `save_meta` and the `competition_id` column.
  A current-version save missing them opens quietly, takes the same fallback
  competition, and `ensure_schema` repairs and backfills exactly as before.
  `tests/test_league_save.gd` now covers the reopen directly.

## Proof

### Logs — post-merge tier-2 run on `main`

Whole gate, run `46420559775` @ `3c7d6e1`: **success** — all four
`tests-full` shards, `coverage-gate`, the census shards, `ux-vlm-catalogue`, the
five Tier B fuzz jobs and all ten Tier C Alloy jobs green.

Alloy, run `46412371560` @ `a98212b`:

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

Save open, after the fix:

```text
$ gd-tools test tests/test_multi_league.gd tests/test_league_save.gd
│    38 │     38 │      0 │       0 │   21.55s │
[OK] All test(s) passed.

$ gd-tools test tests/test_extra_time.gd tests/test_impact_map.gd \
    tests/test_knockout_constraints.gd tests/test_knockout_decider.gd \
    tests/test_league_cups.gd tests/test_league_europe.gd
│    69 │     69 │      0 │       0 │   75.76s │

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
│ scripts/data/league_save_schema.gd │      20 │      19 │        1 │ 19/20 (95%) │
Patch coverage gate: PASS (95% vs 80% required)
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
- The save fix keeps `#772`'s fast path: a current-version save still skips the
  full migration; it just no longer logs SQL errors while reading actives.
- No game rules, data or CI wiring changed.
