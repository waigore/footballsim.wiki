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
| #1454 UI SQLite door lint | resolved | [evidence/issue-1454](issue-1454); `tools/lint/lint_arch.py --self-test`; allowlist holds only the two profile scripts |
| #1455 Cached + batched identity doors | resolved | `tests/test_repository_doors.gd`; `PLDatabase.db_epoch`, chunked `IN (…)` doors |
| #1456 Static N+1 loop lint | resolved | `tools/lint/lint_sql_loops.py` on tier 2; sim/data loops batched |
| #1457 Cold-open query ceilings | [evidence/issue-1457](issue-1457) | headless sweep, store, guard and tier-2 ratchet |
| #1458 Wiki Design Record | resolved | [evidence/issue-1458](issue-1458); [DR-20261209-03](dr-20261209-03) |

### Logs

```text
$ python tools/lint/lint_sql_loops.py --self-test
sql loop scan self-test OK.

$ python tools/lint/lint_query_ceilings.py --self-test
lint_query_ceilings self-test OK.
```

## Notes

All five sub-issues (#1454–#1458) are resolved: #1454, #1455 and #1456 landed in
merged code PRs (#1468, #1470), #1457 in the ceiling stack (#1526, #1528, #1544,
#1545), and #1458 is [DR-20261209-03](dr-20261209-03). Each has its own evidence
page; this container page links them.
