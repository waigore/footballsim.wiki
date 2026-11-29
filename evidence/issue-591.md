# Evidence — issue #591

- Issue: https://github.com/waigore/footballsim/issues/591
- PRs: https://github.com/waigore/footballsim/pull/647 (merged)
- Platform(s) exercised: macOS arm64, headless Godot 4.7.2

## Expected

A seeded property fuzz over deals and finance ticks that fails CI tier 2 when
any Tier A predicate breaks, with a replayable seed and step. Same seed twice is
byte-identical; both tick modes agree; `--plant signed_after_commit` names
C-MONEY-02; `--stop-at` replays it; `--bench` stays inside 120 s; the deferred
count prints and no deferred ID is a breach; tier 2 names the seed and predicate
on the sticky issue; the PR merge gate does not run the fuzz.

## Proof

```text
$ python tools/check_market_fuzz.py --fail-file .gd-tools/fuzz-ci.json
fuzz: deterministic, modes agree, plant replays at step 5, bench 362 ms

$ tools/market_sim.sh fuzz --seed 7 --clubs 8 --days 30 --deals 40 --bench
fuzz --bench: 359 ms (budget 120000 ms)
fuzz: seed=7 mode=every_day clubs=8 days=30 deals=40 steps=38 executed=38
fuzz: transcript 3e4a170478c7979cc2dd63f42d49ef1e2923f39c8a6b64dd379a8bfcf1117c4d
fuzz: deferred 5
fuzz: covered block, clearance_fail, clearance_pass, force, month_tick, obligation, window_edge
fuzz: ok, 0 breaches (359 ms)

$ tools/market_sim.sh fuzz --seed 7 --clubs 8 --days 30 --deals 40 --plant signed_after_commit
fuzz: BREACH seed=7 step=5 predicate=C-MONEY-02 detail=a cash row outlives a deal that is not signed
fuzz: replay: tools/market_sim.sh fuzz --seed 7 --clubs 8 --days 30 --deals 40 --mode every_day --stop-at 5 --plant signed_after_commit
```

The registry now holds 5 deferred predicates (the L6-L8 rows are tiered by
#593/#597/#599), so the fuzz prints the registry's actual count, not the stale
`deferred 7` in the issue text. It still asserts no deferred ID is a breach.

The new suite `tests/test_market_fuzz.gd` passed with the oracle and sandbox
suites (22 tests, 0 failures).

## Notes

- `tools/market_sim/fuzz.gd`, `tools/check_market_fuzz.py`, `tests/test_market_fuzz.gd`.
- The tier-2 `fuzz` job is in `sticky.needs`; a failure writes
  `.gd-tools/fuzz-ci.json` with the seed, step and predicate for the sticky body.
- Tier 1: `scripts/sim/market/constraints/**` maps to
  `test_market_constraints.gd`; the fuzz domain is separate and never runs there.
