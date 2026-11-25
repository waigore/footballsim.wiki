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

Poisson is **scoreline-only**: it does not model fouls, box duels or spot kicks.
The season may tag a calibrated share of an auto report's goals as penalties for
presentation ([Season](season)); the tag is applied to the scored goals after
`sample()` and never changes λ, the scoreline or the census.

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

**Current state, 24 Nov 2026 — after the finishing calibration ([DR-20261124-08](dr-20261124-08)).**
The engine now prices a chance from the ratings (`expected_goals` = positional xG × the side's
share of the model's exponent × a venue premium), and one chance carries one dice: a converted
chance cannot be blocked, saved or headed away, and a priced-out chance is stopped at the line.
The census's xG column therefore tracks the goals, and the level can be read from either.

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | var/mean | Δ var | Band | Verdict |
|---------|---|--------------|---------|--------|------------|----------|-------|------|---------|
| MCI v IPS | 32 | 3.84 – 0.56 | 3.34 – 0.71 | +15% / −21% | 3.36 – 0.58 | 0.88 / 1.04 | +1% / −19% | ±63% / ±75% | pass |
| MCI v MCI | 32 | 1.91 – 1.50 | 1.56 – 1.37 | +22% / +9% | 1.57 – 0.90 | 0.82 / 0.60 | +1% / −34% | ±67% / ±68% | pass |
| MCI v IPS | 96 | 3.70 – 0.55 | 3.34 – 0.71 | +11% / −23% | 3.08 – 0.48 | 0.83 / 0.87 | −8% / −32% | ±40% / ±47% | pass |
| MCI v MCI | 96 | 1.70 – 1.47 | 1.56 – 1.37 | +9% / +7% | 1.64 – 1.22 | 0.96 / 0.83 | +5% / −11% | ±43% / ±43% | pass |
| MCI v BUR (previous anchor) | 96 | 3.45 – 0.55 | 3.67 – 0.58 | −6% / −5% | 3.34 – 0.54 | 0.97 / 0.98 | −9% / −7% | ±40% / ±49% | pass |

Reading:

- **Every cell of both anchors passes, including the big-n grid on the current squads.** The
  even-strength away cell that failed at n = 96 before the calibration (1.84 v 1.38) now reads
  1.70 v 1.56 home and 1.47 v 1.37 away, with dispersion gaps of 5% and 11%.
- **The level moved onto λ.** Even strength was +30% (3.86 v 2.96) and is now +8% (3.17 v 2.96);
  the rating-gap anchor went 4.20 v 4.25 to 4.25 v 4.05. The gradient is 1.26× in the engine
  against the model's 1.44× — still flatter, but no longer from a flat per-shot model.
- **Dispersion stayed Poisson-shaped**, var/mean 0.83–0.96 on the big-n grid. The gate's question
  is unchanged; what changed is that it now measures the chance model rather than a save roll.
- A 32-match cell carries ~15% noise at λ ≈ 3.3 and ~20% at λ ≈ 1.4, which is why the n = 32
  cells read further from λ than the n = 96 ones in the same direction. The big-n grid is the
  level evidence, as before.

Earlier readings, kept for the record: the n = 40 census (23 Nov) read MCI v BUR Δ var
−22% / +26% and even strength +38% / +40%; a 48-match pool (22 Nov) had MCI v BUR variance within
2% of λ and means −14% / +22%; 12-match sub-samples read 3.47 and 3.75 before settling at 3.17 —
12-match censuses cannot resolve 10%.
