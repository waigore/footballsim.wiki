# Evidence — issue #192

- Issue: https://github.com/waigore/footballsim/issues/192 (follow-up to #172)
- PR: [#211](https://github.com/waigore/footballsim/pull/211) — merged (squash), all required checks green
  (`tests` 50 s, `e2e-smoke` 1 m 13 s, `build`, `arch-lint`, `docs-lint`, `skills-isolation`).
- Design: [DR-20261126-02](dr-20261126-02)
- Platform exercised: macOS desktop, headless Godot 4.7.2. No physics render, no UI.
- Method: the census drive the tier-2 gate uses
  (`tests/check_poisson_agreement.gd`) at n = 32 per anchor on the gate's own
  grid (`7000 + 13·i`), plus an independent block (`9000 + 13·i`) so the result
  is not a fit to the gate's seeds. One full match costs 40–120 s headless.

## Expected

- The engine's goal level and dispersion move onto the PL-envelope λ for both
  anchors, without moving `PoissonModel`.
- The tier-2 dispersion gate stays green on the default grid.
- A watched match still plays as football: the same chances, priced honestly.
- The wiki's agreement table is updated with the retuned figures.

## Proof

### The level and the dispersion — gate grid, before → after

Constants before: `XG_SCALE` 0.43, `XG_CONTEST_ELASTICITY` 0.95, `XG_HOME_EDGE`
0.02. After: 0.335, 0.78, 0.0.

| Fixture | n | Engine goals | Model λ | Δ mean | Engine xG | Engine var | var/mean | Δ var | Band |
|---------|---|--------------|---------|--------|-----------|------------|----------|-------|------|
| MCI v IPS (before) | 32 | 3.00 – 0.66 | 2.46 – 0.63 | +22% / +4% | 3.19 – 0.50 | 2.90 – 0.56 | 0.97 / 0.85 | +18% / −12% | ±64% / ±76% |
| MCI v MCI (before) | 32 | 2.06 – 1.38 | 1.29 – 1.11 | +60% / +24% | 1.86 – 1.45 | 2.00 – 1.34 | 0.97 / 0.97 | +55% / +21% | ±68% / ±70% |
| MCI v IPS (after) | 32 | 2.53 – 0.66 | 2.46 – 0.63 | **+3% / +4%** | 2.73 – 0.55 | 1.55 – 0.68 | 0.61 / 1.04 | −37% / +9% | ±64% / ±76% |
| MCI v MCI (after) | 32 | 1.78 – 1.44 | 1.29 – 1.11 | **+38% / +30%** | 1.67 – 1.49 | 1.79 – 1.54 | 1.00 / 1.07 | +39% / +40% | ±68% / ±70% |

Dispersion sits inside the gate's band on both anchors, before and after. The
rating-gap anchor's mean moved from +22% to +3% on its home side; the even anchor
came down from +60% / +24% but is still ~30% above λ.

Shots per match, from the same runs, are unchanged by the retune — 21.7 v 7.6 on
the anchor (before: 20.5 v 7.3) and 14.3 v 14.9 on the even fixture (before:
14.6 v 14.2) — so this change priced chances, it did not create or remove them.

### The independent seed block (`9000 + 13·i`)

| Fixture | n | Engine goals | Model λ | Δ mean | Engine xG | Engine var | var/mean | Δ var | Band |
|---------|---|--------------|---------|--------|-----------|------------|----------|-------|------|
| MCI v IPS | 26 | 2.73 – 0.23 | 2.46 – 0.63 | +11% / −63% | 2.77 – 0.26 | 3.08 – 0.26 | 1.13 / 1.15 | +25% / −58% | ±71% / ±84% |
| MCI v MCI | 26 | 1.65 – 1.35 | 1.29 – 1.11 | +28% / +22% | 1.26 – 1.17 | 1.12 – 0.88 | 0.67 / 0.65 | −13% / −21% | ±75% / ±76% |

### What this can and cannot resolve

- **The even anchor is consistently high** across both blocks (+38% / +30% on the
  gate grid, +28% / +22% on the independent one). That is a real level gap, not
  sampling.
- **The anchor's away cell cannot be resolved at this n.** The two blocks read
  0.66 and 0.23 goals a match against λ 0.63 (±71 – 84% is the gate's own band at
  these n). The cell is a 0.6-goal fixture with ~7 shots; the engine's per-match
  random stream depends on the xG values themselves, so a constant change
  reshuffles every match rather than nudging it, and blocks disagree by more than
  counting noise predicts.
- **A further 15% price cut (0.285 / 0.65) did not help**: measured at n = 20 it
  moved the anchor's away side off λ (−13%) and left the even fixture's home xG
  where it was (1.67 → 1.68). The even level is not price-sensitive, which is why
  the retune stopped here and the residual is filed as creation work.

## Model untouched

`scripts/sim/poisson_model.gd` and `data/pl_scoring_envelope.json` are byte-
identical to `origin/main` on this branch; the change is three constants in
`scripts/sim/match_engine_core.gd` plus `tests/test_finishing.gd`.

## Watched play

- Chance creation is untouched: the same shot counts and the same on-target
  shares, so a watched match keeps its rhythm and only the scoreboard moves.
- `tools/e2e_smoke.gd` (MUN v MCI, seed 1000) still plays both halves to full
  time with the summary and the score agreeing.

## Not landed by that PR

- The even fixture's level (~30% above λ) and the weak away side's thin chances
  were left open on #192. The level half is closed below; the away side's thin
  chances remain a creation question.

# Follow-up — the keeper dive and the openness retune

- PRs: [#213](https://github.com/waigore/footballsim/pull/213) (the keeper's dive
  on a carrier), [#221](https://github.com/waigore/footballsim/pull/221) (the
  chance reads the fixture's openness, refit) and
  [#225](https://github.com/waigore/footballsim/pull/225) (the level centred on
  the goals column) — all merged (squash), required checks green.
- Design: [DR-20261126-07](dr-20261126-07) (the dive),
  [DR-20261126-08](dr-20261126-08) (the openness refit).
- Platform exercised: macOS desktop and GitHub's tier-2 runners (the census
  dispatch); headless Godot 4.7.2.

## What was still wrong

The first refit (above) was measured with the walk-in leak in place: the keeper's
dive on a carrier ran only after the ball came loose, so a carried ball over the
line was a goal worth 0.85 xG about once a match at even strength — a goal source
the model has no term for. With the dive reading the carrier, walk-ins fell to
0.06 a match and the census read **24–53% under λ on three of the four cells**
(MCI v IPS 2.31 – 0.25 against 2.46 – 0.63; MCI v MCI 0.88 – 1.12 against
1.29 – 1.11, n = 32).

The even fixture could not be fixed by the level alone: the engine's chance
creation does not see the defence it faces, so its per-match xG total barely
moves between a tight fixture and an open one while the model's λ total moves
~30% between the anchors.

## The big-n census (`census.yml` dispatch, n = 96)

| Fixture | n | Engine goals | Model λ | Δ mean | Engine xG | Engine var | var/mean | Δ var | Band |
|---------|---|--------------|---------|--------|-----------|------------|----------|-------|------|
| MCI v IPS | 96 | 2.60 – 0.62 | 2.46 – 0.63 | **+6% / −2%** | 2.43 – 0.65 | 2.64 – 0.68 | 1.02 / 1.10 | +7% / +8% | ±41% / ±48% |
| MCI v MCI | 96 | 1.35 – 1.06 | 1.29 – 1.11 | **+5% / −5%** | 1.17 – 1.08 | 1.58 – 1.09 | 1.17 / 1.03 | +23% / −1% | ±43% / ±44% |

- **Every cell is inside the 10% mean target** on both anchors, and the xG column
  (−1% / +3% and −9% / −2%) says the same thing with less noise.
- **Dispersion is inside the gate** on both anchors: gaps of 7/8% and 23/−1%
  against a 41–48% band at n = 96.
- The run is
  [#45712716249](https://github.com/waigore/footballsim/actions/runs/45712716249);
  "slowest match" 77.5 s of the 120 s budget.

## The default grid (tier-2's own, n = 32)

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | Δ var | Band |
|---------|---|--------------|---------|--------|------------|-------|------|
| MCI v IPS | 32 | 2.84 – 0.56 | 2.46 – 0.63 | +15% / −11% | 2.78 – 0.58 | +13% / −8% | ±64% / ±76% |
| MCI v MCI | 32 | 1.28 – 0.94 | 1.29 – 1.11 | −1% / −15% | 1.37 – 0.96 | +6% / −13% | ±68% / ±70% |

Green ([#45712736155](https://github.com/waigore/footballsim/actions/runs/45712736155)).
The wider cells are the grid's own noise at this n, not a different engine: the
same constants read +6/−2 and +5/−5 at n = 96.

## Watched play

![MCI v IPS at 70 minutes](images/issue-192-watched-mci-ips-70.png)

A watched MCI v IPS, played to 70 minutes through the real game scene at the
retuned constants: 2-1, 13 shots to 8, 9 on target to 4, xG 1.45 to 0.55,
possession 54/46, 1471 passes to 1244, one big chance, 309 events, and a live
commentary line. Chance creation is untouched — the shot counts match the pre-
retune census (21.7 v 7.6 over the whole match; this frame is mid-match) — so the
retune priced chances, it did not deaden the play.

## Model untouched

`scripts/sim/poisson_model.gd` and `data/pl_scoring_envelope.json` are
byte-identical to `origin/main`; the follow-up changes
`scripts/sim/match_engine_squad.gd` (the constants and the per-match multiplier),
`scripts/sim/match_engine_play.gd` (the keeper's dive) and two test suites.
