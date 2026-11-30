# Evidence — issue #744

- Issue: https://github.com/waigore/footballsim/issues/744
- PRs: https://github.com/waigore/footballsim/pull/746 (merged)
- Platform(s) exercised: GitHub Actions (ubuntu-latest) tier-2 artifacts

## Expected

The scheduled tier-2 gate on `main` failed with two red jobs, `alloy` and
`coverage-gate`. Alloy was already fixed by #743. The coverage gate must report
the tree's true line coverage and stop failing at random.

## Root cause

gd-tools assigns coverage `file_id` values in `os.walk` order, which differs
per runner. The four `tests-full` shards each numbered the same path
differently, and `gd-tools coverage merge` sums hits per `file_id`, so one
shard's hits for a file were credited to another. On the failed run the merge
read **88.2%**; the true figure was **90.6%**.

Proof from the run's own shard artifacts (`46347321613`):

```text
shard plans: 403 files each, path sets identical
per-path plan content (minus file_id): identical across all shards
file_id -> path mapping: s1 == s4, s2 == s3, but s1 != s2
```

## Proof

### Logs

Failed run `46347321613` gate line (the false reading):

```text
│ Lines    │ 34172 │ 30125 │ 88.2% │
│ Branches │ 12785 │ 11343 │ 88.7% │
88.2% line coverage (threshold: 90%)
```

Passing run `46348617764` gate line (when shard plans happened to align):

```text
│ Lines    │ 34172 │ 30958 │ 90.6% │
```

The same failed-run shards, merged by path with
`tools/merge_coverage_shards.py`, then read by `gd-tools coverage show`:

```text
$ python tools/merge_coverage_shards.py --shards <46347321613> --output .gd-tools/coverage
merged 403 files by path into .gd-tools/coverage
$ gd-tools coverage show --min 90
│ Lines    │ 34172 │ 30956 │ 90.6% │
│ Branches │ 12785 │ 11444 │ 89.5% │
90.6% line coverage (threshold: 90%)
```

Tool self-test (also run in `tools-hygiene` and the tier-2 `coverage-gate`):

```text
$ python tools/merge_coverage_shards.py --self-test
self-test: path merge recovers 4/4 where the file_id merge undercounts to 2/4
```

## Notes

- `tools/merge_coverage_shards.py` builds one canonical plan keyed by path,
  remaps each shard's hits onto it, and writes a `plan.json` + `coverage.json`
  pair `gd-tools coverage show` reads unchanged. It refuses to merge if a
  path's plan entry disagrees across shards.
- On an aligned run it matches `gd-tools coverage merge` exactly, hits-per-path,
  so merging semantics are unchanged when the plans agree.
- CI (PR #746) is green, including the new `tools-hygiene` self-test step.
- Alloy: fixed by #743 (a job per domain); green on the post-merge run and on
  PR #746.
