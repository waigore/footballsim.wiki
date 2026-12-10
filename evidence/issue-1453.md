# Evidence — issue #1453

- Issue: https://github.com/waigore/footballsim/issues/1453 (container)
- Design Record: [DR-20261209-03](dr-20261209-03)
- Platform(s) exercised: Linux desktop 1600×900 (headless), desktop and phone poses in suites

## Expected

Presentation code never calls SQLite directly; sim/data code runs no SQL inside
runtime loops; identity lookups are cached and batched; and every product UI
surface has an absolute cold-open query ceiling that fails closed on growth.

## Proof

| Sub-issue | State | Evidence |
|-----------|-------|----------|
| #1454 UI SQLite door lint | resolved | `tools/lint/lint_arch.py --self-test`; door allowlist holds only the two profile scripts |
| #1455 Cached + batched identity doors | resolved | `tests/test_repository_doors.gd`; `PLDatabase.db_epoch`, chunked `IN (…)` doors |
| #1456 Static N+1 loop lint | resolved | `tools/lint/lint_sql_loops.py` on tier 2; sim/data loops batched |
| #1457 Cold-open query ceilings | [evidence/issue-1457](issue-1457) | headless sweep, store, guard and tier-2 ratchet |
| #1458 Wiki Design Record | resolved | [DR-20261209-03](dr-20261209-03) |

### Logs

```text
$ python tools/lint/lint_sql_loops.py --self-test
sql loop scan self-test OK.

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.
```

## Notes

The container closes when both stacked PRs for #1457 merge to `main`.
