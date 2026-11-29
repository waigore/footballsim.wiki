# Evidence — issue #676

- Issue: https://github.com/waigore/footballsim/issues/676
- PR: https://github.com/waigore/footballsim/pull/696 (merged)
- Platform(s) exercised: checker on macOS arm64; CI tier 1 (ubuntu).

## Expected

- `data/constraint_ownership.json` lists every fact with one owner and its citing domains; ids match `^C-[A-Z]+-\d{2}$` and are unique
- `check_constraints_all.py --check` exits 0, and exits 1 naming the id on each of the five failures
- `--self-test` proves each failure
- A citation to a not-yet-landed owner is `pending`; `--strict` fails it
- `ConstraintOracles.after` is the only hook in the settle and rollover commits
- One trace shape; one namespaced breach record capped per domain
- `--bench` under budget; impact map complete

## Proof

```text
$ python tools/check_constraints_all.py --self-test
self-test: the five cross-domain failures were caught and pending citations pass unless --strict

$ python tools/check_constraints_all.py --check
PENDING C-AVAIL-01: the owner registry has not landed
PENDING C-AVAIL-02: the owner registry has not landed
PENDING C-AVAIL-03: the owner registry has not landed
PENDING C-AVAIL-05: the owner registry has not landed
5 registries, 60 facts, 4 pending

$ python tools/check_constraints_all.py --bench
cross-domain pass: ~4 ms over 5 registries, 60 facts, 4 pending
dispatch lookup: <0.01 ms

$ python tools/select_impacted_tests.py --check-complete
impact map complete (514 paths)
```

The self-test builds a two-registry fixture and proves: a cited id absent from
the map, a cited owner that defers the fact, an owner mismatch, the same fact in
two registries, and a repeated id. A pending citation passes `--check` and fails
`--strict`.

## Notes

The four pendings are the availability citations (#670). The theme closes at
zero pending. `ConstraintOracles.after` is called from `SeasonSettle.apply` and
`SeasonRollover.apply`; the lint fails a commit file that names a domain oracle
directly. The breach record moved to `scripts/sim/shared/constraint_breaches.gd`
so every domain writes one namespaced log.
