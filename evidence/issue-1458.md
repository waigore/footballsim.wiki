# Evidence — issue #1458

- Issue: https://github.com/waigore/footballsim/issues/1458
- Parent: #1453 Data doors and query ceilings
- Record: [DR-20261209-03](dr-20261209-03) — *Data doors, a runtime SQL-loop ban, and cold-open query ceilings*
- Platform(s) exercised: none — documentation only

## Expected

One wiki Design Record locks all four rules: the UI data-door ban with the
profile-only exception, the cached and batched identity doors, the runtime
SQL-loop ban with its filename carve-outs, and the cold-open `0` /
`measured + 2` auto-ratchet ceilings. The Design Records index and Design
Changelog carry the new ID, relevant architecture and testing notes link it,
and #1453 / #1454–#1457 can cite it.

## Proof

### The record covers all four rules

[DR-20261209-03](dr-20261209-03) sections:

1. **UI data doors, with a profile-only exception (#1454)** — `PLDatabase`,
   `pl_db.gd`, `SQLite`, `.open_db(`, `.query_with_bindings(` banned under
   `scripts/ui/`, `scripts/view/`, `ui/`; shrink-only allowlist capped at 2.
2. **Cached and batched identity doors (#1455)** — `PLDatabase.db_epoch`
   invalidation (not `write_stamp`), cached `manager_name` / `competition_of` /
   `club_country`, chunked `IN (?)` batch doors.
3. **Runtime SQL-loop ban (#1456, tier 2)** — no `PLDatabase.row` / `rows` /
   `execute` in `for` / `while`; only `pl_db.gd` and the migrate / ddl / boot /
   archive filename suffixes are excluded.
4. **Cold-open absolute query ceilings with auto-ratchet (#1457, tier 2)** —
   `0 if measured == 0 else measured + 2`, measured cold per surface; growth or
   a missing surface fails tier 2; raises need a cited `DR-YYYYMMDD-NN`.

### Index, changelog and cross-links

```text
$ grep -rln "dr-20261209-03" --include="*.md" .
./design-records.md
./design-changelog.md
./Home.md
./profiling.md
./dr-20261209-03.md
./evidence/issue-1453.md
./evidence/issue-1457.md
```

- `design-records.md` — row: *Data doors, a runtime SQL-loop ban, and cold-open
  query ceilings* (accepted, architecture + performance).
- `design-changelog.md` — `DR-20261209-03` entry with change, impact and record
  link.
- `Home.md` — architecture row: *Data access architecture*.
- `profiling.md` — data-access limits link.

## Notes

Documentation-only issue; no code PR was expected. The record is the single
source the lints and PRs cite, so the container and sub-issues #1454–#1457 can
reference `DR-20261209-03`.
