# Evidence — issue #2424

- Issue: https://github.com/waigore/footballsim/issues/2424
- PRs: https://github.com/waigore/footballsim/pull/2433 (merged), https://github.com/waigore/footballsim/pull/2441 (merged)
- Platform(s) exercised: Linux headless seed build, verification and Godot test suites; desktop and mobile share the rebuilt seed

## Expected

Seed 10 real clubs each for SPFL League One (`SL1`) and SPFL League Two
(`SL2`) with squads and ratings scaled below the Championship, trim
`SCOTTISH_STUBS` to the 10 tier-5 Highland/Lowland clubs with no duplicate
clubs, update the initial `SCUP` (52) and `SLC` (27) pools to use real
`SL1`/`SL2` clubs, add the agreed `SL1`/`SL2` market rows, bump
`db_version`, rebuild the seed, and extend `C-GEOM-01`, `C-GEOM-03` and
`C-GEOM-05` with seed verification.

## Proof

### Logs

```text
$ python3 tools/seed/seed.py pl-snapshot build
seed data/pl_seed.sqlite: 106 competitions, 2333 clubs, 46122 players, 63082496 bytes, db_version 79

$ python3 tools/seed/seed.py pl-snapshot verify
seed: 106 competitions, 2333 clubs, 46122 players, starters 25663, metadata {'schema_version': '3', 'db_version': '79', 'season_label': '2026-27', ...}
verify: OK

$ python3 seed survey
SPL   12 clubs, avg OVR 65.2
SCH   10 clubs, 180 fixtures, avg OVR 68.1
SL1   10 clubs, 180 fixtures, 18 home each, avg OVR 58.9
SL2   10 clubs, 180 fixtures, 18 home each, avg OVR 51.1
SCUP R1: SCH 10 + SL1 10 + SL2 10 + stubs 10; R32: SPL 12 (52 distinct)
SLC  R1: SL1 5 + SCH 10 + SPL 7; R16: SPL 5 (27 distinct)
SCUP stubs: 10, all tier 5

$ gd-tools test tests/test_scotland_seed.gd
[OK] All 6 test(s) passed.

$ gd-tools test tests/test_scotland_cup_refill.gd
[OK] All 1 test(s) passed.
SCUP R1 tier mix: SCUP 10 + SCH 10 + SL1 10 + SL2 10
SLC  R1 tier mix: SL1 5 + SCH 10 + SPL 7

$ python3 tools/constraints/check.py --domain season_geometry --check --print-summary
23 predicates, 23 with tiers, 0 deferred, 0 plants, 0 controls
C-GEOM-05 cup fields include SCUP 52 and SLC 27

$ python3 tools/lint/lint_market_rows.py
market rows: OK (106 seeded competitions)

$ python3 tools/lint/lint_docs_words.py
docs/data.md 500 ok

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR #2433 (seed): 21 files (max 64), 640 churn (max 2880), 35 suites (max 80)
PR #2441 (cups): 5 files (max 64), 35 churn (max 2880), 31 suites (max 80)
estimate: under cap — split into two PRs for the 8-minute shard budget
```

## Notes

- `SL1` and `SL2` ship curated identities from `tools/seed/scotland_seed.py`
  with synthesised squads and generated 36-matchday quadruple round-robin
  fixtures; ESPN has no 2026/27 `sco.3` / `sco.4` field for this window.
- The work landed in two PRs to stay inside the tier-1 8-minute shard budget:
  #2433 carries the seed, rules template, pyramid and projection wiring;
  #2441 carries the Scottish cup runtime maps, refill pools and the
  `C-GEOM-05` cup-field oracle (SCUP 52, SLC 27).
- The Wiki pages and Design Record are tracked on #2423 / #2422. The full
  lower play-off bracket, schedule handling and `C-GEOM-24` remain on #2425.
