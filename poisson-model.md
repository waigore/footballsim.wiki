# Poisson outcome model

Physics-free scoreline model. Given two squads it returns **expected goals** and a
**corrected score distribution**, so a fixture's likely outcomes can be read without
running the match engine. The engine is calibrated against this model.

Established by [DR-20261122-04](dr-20261122-04). Parent: [Match](match).

## Inputs

| Input | Source |
|-------|--------|
| Attack / midfield / defence | 11 starters' EA FC attributes, role-weighted (`poisson_model.gd`) |
| League averages | mean of all 20 clubs' derived attack and defence |
| Home advantage | built into the league baselines (`HOME_XG`, `AWAY_XG`) |
| Weather | `clear` 1.0 · `cloudy` 0.99 · `rain` 0.94 · `wind` 0.91 · `snow` 0.84 |
| Modifiers | `home`, `away`, `total` multipliers (fatigue, missing players, cup tie) |

Strength reading: attack = `0.60·SHO + 0.30·DRI + 0.10·PAS` weighted by role push;
midfield = `0.45·PAS + 0.30·DRI + 0.25·DEF`; defence = `0.70·DEF + 0.20·PHY + 0.10·OVR`
for defenders, plus the keeper's `0.40·DIV + 0.35·REF + 0.25·HAN`. Midfield feeds both
ends: effective attack `0.65·attack + 0.35·midfield`, effective defence
`0.75·defence + 0.25·midfield`.

## Expected goals

`λ_home = 1.65 · exp(1.15·(att_h − Ā)/10 + 1.15·(D̄ − def_a)/10) · weather · mods`

`λ_away = 1.45 · exp(1.15·(att_a − Ā)/10 + 1.15·(D̄ − def_h)/10) · weather · mods`

Ā/D̄ are the league means; λ is clamped to 0.05…6.5. Elasticity 1.15 per 10 rating
points is fitted to the physics engine's census: an 11-point squad gap lands near
3.7 : 0.6, which is what the engine creates from those squads. An even fixture sits at
1.65 : 1.45 (3.1 goals), close to the engine's flat venue split.

## What the ratings produce

MCI (85.2 OVR) at home:

| Opponent | OVR gap | λ home–away | H / D / A | P(home ≥ 2 goals) |
|----------|---------|-------------|-----------|-------------------|
| BUR | 11.0 | 3.67 – 0.58 | .91 / .07 / .02 | 0.88 |
| WOL | 9.4 | 3.03 – 0.73 | .82 / .12 / .05 | 0.81 |
| EVE | 7.1 | 2.40 – 0.89 | .70 / .19 / .11 | 0.69 |
| CRY | 6.7 | 2.33 – 0.95 | .67 / .20 / .13 | 0.68 |
| NEW | 5.0 | 1.84 – 1.33 | .48 / .25 / .27 | 0.55 |
| MUN | 4.3 | 2.40 – 1.00 | .67 / .19 / .13 | 0.69 |
| ARS | 0.2 | 1.10 – 2.20 | .17 / .21 / .61 | 0.30 |

λ follows the derived attack/defence profile, not OVR alone — MUN sit closer on OVR but
carry a weaker defence than NEW, so MCI's λ is higher against them. The extremes are
steep because the engine is: it creates 3.9 expected goals for a top side at home against
the weakest club, where real football sits nearer 2.4.

## Dixon-Coles correction

`P(x,y) = τ(x,y) · Poisson(x; λ_h) · Poisson(y; λ_a)`, normalised on the 0–9 grid:

| Cell | τ | Effect at ρ = −0.10 |
|------|---|---------------------|
| 0-0 | 1 − λ_hλ_aρ | **lifted** |
| 1-1 | 1 − ρ | **lifted** |
| 1-0 | 1 + λ_aρ | trimmed |
| 0-1 | 1 + λ_hρ | trimmed |

Low-scoring draws come out more often than independent Poisson allows, which is where
the plain model under-counts 0-0 and 1-1.

## Outputs

- `expected_goals()` → `Vector2(λ_home, λ_away)`
- `joint(x, y)`, `probabilities()` → normalised 10×10 grid
- `sample()` → one scoreline, deterministic per seed
- `outcomes()` → home / draw / away, over 2.5, both teams to score

## Agreement with the engine (gated, variance calibration open)

The agreement is **CI-enforced**: a tier-2 census ([DR-20261123-02](dr-20261123-02)) plays full
physics matches on fixed seed grids for the two anchors and hard-gates goal variance and
per-match wall clock. Poisson stays the source of truth; retuning the engine toward it is
expected and documented.

**The gate.** Suites `playtests/census/test_census_mci_bur.gd` and
`playtests/census/test_census_mci_mci.gd`, run by the tier-2 workflow only (never on PR tier 1):

- Anchors: MCI v BUR (rating gap) and MCI v MCI (even strength), grid n = 32, seeds
  7000 + 13·i (fixed, so the gate is deterministic — a failure is engine drift, not noise).
- Variance: `|sample_var − λ| / λ ≤ 0.10` for home and away.
- Sim cost: every full match ≤ 60 s wall clock (a 60 Hz GDScript tick bottoms out near
  30 s; tighten with a native hot loop later).
- Means and xG are logged for diagnosis, deliberately not gated.

`tests/check_poisson_agreement.gd <home> <away> <n> <seed0>` remains the manual big-n drive.

**Current state (n = 40, seeds 7000+13i, Nov 2026 — the gate is red on variance, tracked in
issue #33):**

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | Δ var |
|---------|---|--------------|---------|--------|------------|-------|
| MCI v BUR | 40 | 3.23 – 0.88 | 3.67 – 0.58 | −12% / +51% | 2.85 – 0.73 | −22% / +26% |
| MCI v MCI | 40 | 1.98 – 1.82 | 1.58 – 1.38 | +25% / +32% | 2.18 – 1.94 | +38% / +40% |

Reading (the gate's grid cells n = 32 read further out: MCI v BUR home −38%, even-strength
home +61% — sampling noise at this n is about ±20% per cell, which is why the fixed grid is
a drift tripwire and big-n runs are the agreement evidence):

- Even-strength totals sit ~28% above the model and are **over-dispersed** (var/mean ≈ 1.1–1.3):
  per-match xG swings 0.3–3.1 for the same squads. Freezing manager tactic changes does not
  shrink the swing (probed), so the volatility lives in the open-play AI feedback loops.
- MCI v BUR home is **under-dispersed** (var/mean ≈ 0.7–0.9): chance volume is steady and
  finishing thins the count (conversion ≈ 0.15 per shot), so match-to-match goal variance
  lands below λ.
- The two directions conflict, so no single conversion or volume knob can close the gate at
  sane means. The calibration work (issue #33): damp open-play volatility toward var/mean ≈ 1,
  add a per-match finishing-form spread where the model expects divergence, then re-level
  means with the xG scale.

Earlier readings, kept for the record: a 48-match pool (Nov 22) had MCI v BUR variance within
2% of λ and means −14% / +22%; 12-match sub-samples read 3.47 and 3.75 before settling at
3.17 — 12-match censuses cannot resolve 10%.
