# Evidence — issue #1888

- Issue: https://github.com/waigore/footballsim/issues/1888
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#1945](https://github.com/waigore/footballsim/pull/1945) (merged)
- Platform(s) exercised: headless seed verify (macOS)

## Expected

The seed ships Super League 1 (`GSL`), Super League 2 (`GSL2`), the Greek
Football Cup (`GFC`) and the Greek Super Cup (`GSC`), with market rules and
windows for Greece, and the five old `GRE` UEFA stub clubs replaced by real
Super League clubs.

## Proof

### Seed verify

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 65 competitions, 1768 clubs, 34552 players, starters 19448,
metadata {..., 'db_version': '63', ...,
'competition_ids': '...TSL,TL1,TK,TSK,GSL,GSL2,GFC,GSC', ...}
verify: OK
```

Snapshot rows include `GSL` (Super League 1), `GSL2` (Super League 2),
`GFC` (Greek Football Cup) and `GSC` (Greek Super Cup). Market knobs and EPO
windows land with the same seed path (`data/market_rules.json`,
`data/market_windows.json`).

### Merged PR

[#1945](https://github.com/waigore/footballsim/pull/1945) — seed Greek
GSL/GSL2, GFC/GSC and UEFA GRE access.

## Notes

Status: ready for review. Simulation and screens are on #1889 and #1890.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
