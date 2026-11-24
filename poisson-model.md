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
points is fitted to the physics engine's census: a 10-point squad gap lands near
3.3 : 0.7, which is what the engine creates from those squads. An even fixture sits at
1.56 : 1.37 (2.9 goals), close to the engine's flat venue split.

## What the ratings produce

MCI (85.2 OVR) at home:

| Opponent | OVR gap | λ home–away | H / D / A | P(home ≥ 2 goals) |
|----------|---------|-------------|-----------|-------------------|
| IPS | 10.1 | 3.34 – 0.71 | .86 / .10 / .04 | 0.85 |
| COV | 9.4 | 3.00 – 0.77 | .81 / .13 / .06 | 0.80 |
| EVE | 7.1 | 2.37 – 0.88 | .70 / .19 / .11 | 0.69 |
| CRY | 6.7 | 2.31 – 0.94 | .67 / .20 / .13 | 0.67 |
| NEW | 5.0 | 1.83 – 1.32 | .48 / .25 / .27 | 0.55 |
| MUN | 4.3 | 2.37 – 1.00 | .67 / .20 / .13 | 0.69 |
| ARS | 0.2 | 1.09 – 2.18 | .17 / .22 / .61 | 0.30 |

λ follows the derived attack/defence profile, not OVR alone — MUN sit closer on OVR but
carry a weaker defence than NEW, so MCI's λ is higher against them. The extremes are
steep because the engine is: it creates 3.6 expected goals for a top side at home against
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

## Agreement with the engine (gated)

The agreement is **CI-enforced**: a tier-2 census ([DR-20261123-02](dr-20261123-02), amended by
[DR-20261124-02](dr-20261124-02)) plays full physics matches on a fixed seed grid for two anchors
and hard-gates goal dispersion and per-match wall clock. Poisson stays the source of truth;
retuning the engine toward it is expected work, never the reverse.

**The gate** (`.github/workflows/census.yml`, tier 2 only; also dispatchable with a bigger `n`):

- Anchors: MCI v IPS (rating gap) and MCI v MCI (even strength); grid n = 32, seeds 7000 + 13·i,
  fixed so a failure is engine drift rather than a fresh roll.
- The grid is split across four shard jobs per anchor (interleaved indices, so the shards
  partition it). Each plays eight matches, fails fast on the budget and uploads its rows; one
  assert job pools them (one row per seed), requires the whole grid, and owns both asserts.
- Dispersion: `|S² − λ| / λ ≤ 0.10 + 1.96 · sd(S²) / λ` — the **10% target** plus the two-sided
  95% sampling allowance at this n (≈±63–77% at n = 32).
- Sim cost: every full match ≤ **120 s** (40–80 s measured on the CI runners).
- Means and xG are logged, deliberately not gated.

**Why a band and not a 10% line.** The sample variance of 32 Poisson draws has a relative
standard deviation of 27–29%, so a literal 10% assert fails a correctly calibrated engine about
99% of runs — and could only be turned green by tuning to the fixed seeds. The grid therefore
asks the question its n can answer: has dispersion drifted further than sampling explains? The
10% figure stays the calibration target, measured by big-n censuses (`tests/check_poisson_agreement.gd`,
or dispatch `census.yml` with `n = 96`; the dispatch is a manual census, not the gate).

**Current state, 24 Nov 2026 — the gate's pooled grid and a big-n census.** These
readings were taken on the previous rating-gap anchor, MCI v BUR, before the seed
moved to 2026-27 squads ([DR-20261124-05](dr-20261124-05)); the anchor is now
MCI v IPS and its first pooled grid lands with the next tier-2 census:

| Fixture (previous anchor) | n | Engine goals | Model λ | Δ mean | Engine var | var/mean | Δ var | Band | Verdict |
|---------|---|--------------|---------|--------|------------|----------|-------|------|---------|
| MCI v BUR | 32 | 3.56 – 0.75 | 3.67 – 0.58 | −3% / +29% | 2.58 – 0.52 | 0.72 / 0.69 | −30% / −10% | ±63% / ±77% | pass |
| MCI v MCI | 32 | 2.00 – 2.00 | 1.58 – 1.38 | +27% / +45% | 1.87 – 2.19 | 0.94 / 1.10 | +19% / +58% | ±67% / ±68% | pass |
| MCI v BUR | 96 | 3.43 – 0.77 | 3.67 – 0.58 | −6% / +33% | 3.72 – 0.75 | 1.08 / 0.97 | +1% / +29% | ±40% / ±49% | pass |
| MCI v MCI | 96 | 2.02 – 1.84 | 1.58 – 1.38 | +28% / +33% | 1.52 – 2.01 | 0.75 / 1.09 | −4% / +45% | ±43% / ±43% | **fail (away)** |

Reading — what is actually off:

- **Dispersion is close to right; the level is not.** At n = 96 every cell's var/mean lands
  between 0.75 and 1.09, so the goal counts are near Poisson-shaped. The even-strength away cell
  fails because its mean is 33% high (1.84 v 1.38), not because the shape is wrong.
- **Even-strength totals are ~30% high** (3.86 v 2.96) while the rating-gap total is right
  (4.20 v 4.25). This is the stable finding across censuses (n = 40 read +25% / +32%).
- **The strength gradient is too flat.** The model separates the anchors 4.25 : 2.96 (1.44×); the
  engine separates 4.20 : 3.86 (1.09×). The engine's `expected_goals` is positional only —
  distance, angle and aim — so defensive quality changes *where* chances happen, not how good a
  given chance is.
- Calibration work ([issue #33](https://github.com/waigore/footballsim/issues/33)) is therefore
  level-and-gradient, not dispersion: re-level even strength toward the model and steepen how
  chance quality tracks the ratings, then check the mismatch anchor still lands. Means stay
  ungated, so this is fidelity work rather than a gate failure.

Earlier readings, kept for the record: the n = 40 census (23 Nov) read MCI v BUR Δ var
−22% / +26% and even strength +38% / +40%; a 48-match pool (22 Nov) had MCI v BUR variance within
2% of λ and means −14% / +22%; 12-match sub-samples read 3.47 and 3.75 before settling at 3.17 —
12-match censuses cannot resolve 10%.
