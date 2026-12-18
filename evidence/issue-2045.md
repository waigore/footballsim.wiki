# Evidence — issue #2045

- Issue: https://github.com/waigore/footballsim/issues/2045
- PRs: https://github.com/waigore/footballsim/pull/2048 · https://github.com/waigore/footballsim/pull/2049 (both merged)
- Platform(s) exercised: GitHub tier-2 (`tests-full` shards 1–4) and local `gd-tools` on Linux

## Expected

The scheduled tier-2 gate on `main` should pass. The sticky failure named run
https://github.com/waigore/footballsim/actions/runs/50380074835, where only
`tests-full shard 4/4` was red.

## Proof

### Failure 1 — shots catalogue drift (shard 4)

`test_shots_catalogue.test_catalogue_lists_every_former_theme` expected the
catalogue and the recorded former drivers to hold the same themes. The
`storyline_shots` theme landed in `tools/shots/catalogue.json` with #2034 but
was never added to `tools/shots/shot_names.json`.

```text
✗ test_shots_catalogue.test_catalogue_lists_every_former_theme: the catalogue
  holds 92 themes, the former drivers 91
1 failed, 934 passed, 0 skipped
```

Fixed by recording the eight names the scenario emits (`issue-1919-hub-*`,
`issue-1919-results-*`, `issue-1919-report-*`) in `shot_names.json`. Local:
`gd-tools test tests/test_shots_catalogue.gd` — 4/4 pass.

### Failure 2 — vanished scratch directory (shard 1)

A confirming run on the new `main`
(https://github.com/waigore/footballsim/actions/runs/50393201588) showed shard 4
green but shard 1 red on an engine error rather than a test assertion:

```text
✗ <runner>.<engine>: Godot engine errors were reported
Couldn't open directory at path "user://census_test_results_2778".
Couldn't open directory at path "user://census_test_results_2778".
1 failed, 942 passed, 0 skipped
```

Parallel suites share one Godot user directory. `TestScratch` snapshots
`user://` before reaping, so a directory another process deleted in between
was handed to `_drop`, which asked Godot to list a path that no longer exists.
The runner treats engine errors as a shard failure even when every test passes.

`_drop` now returns early when the path is gone, and a hygiene test releases a
missing directory to pin the behaviour. That test against the unguarded code:

```text
ERROR: Couldn't open directory at path "user://scratch_vanished_526904".
       at: get_files_at (core/io/dir_access.cpp:578)
       [0] _drop   (res://tests/support/scratch.gd:128)
       [1] release (res://tests/support/scratch.gd:74)
       [2] test_release_tolerates_a_dir_that_vanished (res://tests/test_scratch_hygiene.gd:68)
1 failed, 8 passed, 0 skipped
```

With the guard: 37/37 across `test_scratch_hygiene` and `test_poisson_model`.

### Gate green

After both fixes: https://github.com/waigore/footballsim/actions/runs/50404777856

```text
✓ tests-full shard 1/4  13m04s
✓ tests-full shard 2/4  12m18s
✓ tests-full shard 3/4  13m30s
✓ tests-full shard 4/4   9m38s
✓ coverage-gate          0m27s
✓ census, alloy, fuzz, movement-final, ux-vlm-catalogue, sql-loops,
  query ceilings/ratchet, toi-august-e2e — all green
```

## Notes

No wiki Design Record or formal-verification work on this sticky CI issue — one
shots fixture bookkeeping fix and one test-helper race fix, no rule changes.
