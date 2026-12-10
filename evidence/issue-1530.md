# Evidence — issue #1530

- Issue: https://github.com/waigore/footballsim/issues/1530
- PR: [#1541](https://github.com/waigore/footballsim/pull/1541) — merged.
- Platform(s) exercised: macOS desktop, Python 3.11; no runtime change.

## Expected

- One scanner reports `class_name`/path fan-out and the impact-vs-BFS picture.
- Raw `"res://..."` data strings do not create edges.
- New `sim → ui`, `data → ui`, `view → ui`, and `data → sim` (outside sim/shared) edges fail arch-lint.
- Existing debt is a shrink-only list.

## Proof

```text
$ python tools/ci/dep_graph.py --self-test
dep-graph self-test OK (edges, no raw res:// strings, hub BFS).

$ python tools/ci/dep_graph.py --fan-out --threshold 16
 112  scripts/data/pl_db.gd
 ...
-- 578 files with direct test consumers; 21 over 15

$ python tools/lint/lint_arch.py --self-test
arch-lint self-test OK (layer graph bans).

$ python tools/lint/lint_arch.py --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

Measured starting debt: 1 `sim → ui`, 8 `view → ui`, 33 `data → sim`.

## Notes

Tier-1 selection still used `tests/impact_map.toml` in this PR, by design.
