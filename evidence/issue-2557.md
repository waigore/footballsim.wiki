# Evidence — issue #2557

- Issue: https://github.com/waigore/footballsim/issues/2557
- Parent container: https://github.com/waigore/footballsim/issues/2555
- PRs: https://github.com/waigore/footballsim/pull/2659 (in progress)
- Platform(s) exercised: shared seed data (`data/pl_seed.sqlite`) for desktop and mobile

## Expected

The seed ships Switzerland's domestic pair (`SSL` 12 clubs with 198 pre-split
fixtures, `SCL` 10 clubs with 180 fixtures), the 64-club Swiss Cup (`SC`), all
12 Super League clubs mapped to their EA FC 26 sheet squads, FC Vaduz as a
single `LIE` club, zero `CI`-style stubs for Switzerland, and real `SUI` rank-17
UEFA entrants replacing the four `SUI` stubs and the `LIE` Vaduz stub. The build,
verify, and shipped-count checks pass at `db_version` 81.

## Proof

### Logs

```text
seed data/pl_seed.sqlite: 112 competitions, 2447 clubs, 48350 players,
48350 players, 65978368 bytes, db_version 81
verify: OK

db_version: 81
swiss competitions: [('SC',), ('SCL',), ('SSL',)]
SSL: 12 clubs, 198 fixtures, max matchday 33
SCL: 10 clubs, 180 fixtures, max matchday 36
SC entrants by club competition: [('SC', 43), ('SCL', 9), ('SSL', 12)]
SC Vaduz entrants: 0
SUI/LIE real UEFA entrants: FC Thun (UCL Q2CH), FC Lugano (UECL Q2MP),
FC Sion (UECL Q2MP), FC Vaduz (LIE, UECL Q2MP), FC St. Gallen 1879 (UEL Q2)
stale SUI/LIE UEFA stubs: 0
SSL mapped cards: 308/308 players (XI 132/132, 100%)
```

### Tests

```text
tests/test_switzerland_seed.gd: 5 tests passed
Impacted suites: 31 suites selected; 357 passed (only timing-sensitive
projection test fixed by priming its memo cache; see PR)
python tools/seed/pl_snapshot.py verify: OK
python tools/lint/lint_pr_size.py --base origin/main --estimate:
  25 files (max 64), 319 churn (max 2880), 31 suites (max 80) — OK
lint_docs_words, lint_no_comments, lint_tools_hygiene, lint_data_ids,
lint_market_rows, lint_arch, lint_dupes --base origin/main,
constraints-lint: PASS
```

## Notes

- Data workstream of #2555. The Wiki sub-issue (#2556) is resolved with
  DR-20261225-21; Sim (#2558) and UX (#2559) remain open.
- Seed counts updated from 58/26/1110/43 to 60/27/1132/44; `db_version` 80 → 81.
- Evidence index: [Evidence](Evidence).
