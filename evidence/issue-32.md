# Evidence — issue #32

- Issue: https://github.com/waigore/footballsim/issues/32
- PRs: https://github.com/waigore/footballsim/pull/53 (merged, squash, 2026-11-23)
- Platform(s) exercised: macOS arm64 (Godot 4.7.2 headless, gd-tools native runner); CI tier-2 on the next 8-hourly run

## Expected

Tier-2 census suites that play full physics matches for MCI v BUR and MCI v MCI on fixed
seed grids; fail on goal-variance drift beyond 10% vs λ (either side); fail if any full
match exceeds the wall-clock budget; never on the PR tier-1 critical path.

## Proof

### What ships

- `playtests/census/test_census_mci_bur.gd`, `playtests/census/test_census_mci_mci.gd`
  (GdTools suites; n = 32, seeds 7000 + 13·i; variance gate ±10%; match budget 60 s per the
  owner decision on the issue — the original 10 s is below the GDScript floor of ~25–30 s
  per full 60 Hz match).
- `.github/workflows/tier2.yml`: census step runs the suites (`--parallel 2`, per-suite
  process timeout 40 min), job shard raised to 45 min; PR tier-1 never selects them (impact
  map rule sends census edits to the fast poisson suite; `select_impacted_tests.py
  --check-complete` passes).

### Logs

Real tier-2 census suite run (`gd-tools test --parallel 2 playtests/census`, both suites in
one run; ~20 min wall each; same commit as the PR):

    CENSUS MCI v BUR n=32 seed0=7000 stride=13  goals 3.31-0.81 (λ 3.67-0.58)  var 2.29-0.54  xG 2.88-0.76  slowest 41300 ms
    CENSUS MCI v MCI n=32 seed0=7000 stride=13  goals 1.97-1.88 (λ 1.58-1.38)  var 2.55-2.05  xG 1.78-1.72  slowest 42102 ms

    ✗ test_census_mci_bur: home goal variance 2.29 is 38% off λ 3.67 (gate 10%)
    ✗ test_census_mci_mci: home goal variance 2.55 is 62% off λ 1.58 (gate 10%);
      away goal variance 2.05 is 48% off λ 1.38 (gate 10%)

The suites FAIL on these variance gaps — which is the gate doing its job (the drift is real,
tracked in #33). The timer gate passes: slowest full match 42.1 s under the 60 s budget,
with the two suites contending for the same machine. Suite mechanics verified: deterministic
across repeat runs (the grid numbers match the manual drive's n=32 prefix bit for bit).

## Notes

- 114/114 unit tests green with the same commit.
- Sampling noise at n=32 is ~±20% per cell (wiki poisson-model page) — the fixed grid is a
  drift tripwire; big-n runs are the agreement evidence.
