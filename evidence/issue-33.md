# Evidence — issue #33

- Issue: https://github.com/waigore/footballsim/issues/33
- PRs: perf pass merged in https://github.com/waigore/footballsim/pull/53; calibration not started
- Platform(s) exercised: macOS arm64 (Godot 4.7.2 headless)

## Expected

Anchors pass the tier-2 variance gate; matches inside the wall-clock budget; existing tests
green.

## Proof

### Timer side (done)

A full headless 60 Hz match cost ~52 s before and ~31 s after the performance pass in PR
#53 (typed Player/Ball fields, per-player attribute cache, flat float64 separation arrays,
per-tick offside cache) with **bit-identical results on shared seeds** (same scores/xG/shots)
and 114/114 tests green. The 60 s budget (owner decision, #32) now has ~2× headroom locally.

### Variance side (analysis — why the gate is red)

Fresh n=40 census (seeds 7000+13i), same commit:

| Fixture | Engine var (home–away) | λ | Δ var | var/mean |
|---|---|---|---|---|
| MCI v BUR | 2.85 – 0.73 | 3.67 – 0.58 | −22% / +26% | 0.88 / 0.83 |
| MCI v MCI | 2.18 – 1.94 | 1.58 – 1.38 | +38% / +40% | 1.10 / 1.07 |

Decomposition for even-strength home: var(goals) 2.18 ≈ E[xG] 1.83 + var(per-match xG) 0.54 —
per-match chance creation swings 0.34–3.14 xG for the same squads.

Probe: freezing manager tactic changes (`TACTICS_CAP = 0`, n = 16) leaves home xG spread
unchanged (sd 0.68 → 0.67) — the volatility is in the open-play AI feedback loops, not the
dugouts.

Constraint check: the grid cells need opposite dispersion moves (MCI v BUR home up ~1.6×,
even-strength home down ~1.6×) at sane means. A global conversion/volume scale cannot do
both; conversion-only slope fixes the split but pushes the anchor mean to ~5.2 goals vs
λ 3.67 — untenable.

### Remaining work (needs its own run)

1. A volatility dial in the open-play AI (damp match-to-match chance-creation swings) —
   mechanism not yet identified; needs instrumentation of the AI feedback loops.
2. A per-match finishing-form spread (raises dispersion where the model expects divergence,
   e.g. σ ≈ 0.25–0.35 log-normal per side, scaled by the model exponent).
3. Re-level means with XG_SCALE once dispersion is shapable.
4. Iterate the n≥40 census per step; finish on the fixed n=32 grid; big-n run for the wiki
   table.

## Notes

Means are not gated; the current ones (−12% / +51% / +25% / +32%) still matter for the
agreement story and should land near λ with step 3.
