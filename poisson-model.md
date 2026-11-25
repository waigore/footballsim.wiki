# Poisson outcome model

Physics-free scoreline model. Given two squads it returns **expected goals** and a
**corrected score distribution**, so a fixture's likely outcomes can be read without
running the match engine.

λ is fitted to the **last-10 Premier League scoring envelope**
([DR-20261125-19](dr-20261125-19)): the range ten real seasons (2015-16 … 2024-25)
produced for goals, margins and the champion's scoring, while the sampled
home / draw / away mix stays on the pre-tune shape the owner kept. The engine is
calibrated toward this model, not the other way round.

Established by [DR-20261122-04](dr-20261122-04); refitted to the PL envelope by
[DR-20261125-19](dr-20261125-19). Parent: [Match](match).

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

`λ_home = 1.35 · exp(0.98·(att_h − Ā)/10 + 0.98·(D̄ − def_a)/10) · weather · mods`

`λ_away = 1.16 · exp(0.98·(att_a − Ā)/10 + 0.98·(D̄ − def_h)/10) · weather · mods`

Ā/D̄ are the league means; λ is clamped to 0.05…6.5. Baselines and elasticities are
fitted to the scoring envelope, not the physics census: across a full round-robin
sampled seasons average **2.77 goals a game**, and a top side at home against the
weakest club sits at **2.46** — where the real league's best attacks sit. An even
fixture is 1.29 : 1.11 (2.40 goals) because both sides are above the league mean.

## What the ratings produce

MCI (85.2 OVR) at home:

| Opponent | OVR gap | λ home–away | H / D / A | P(home ≥ 2 goals) |
|----------|---------|-------------|-----------|-------------------|
| IPS | 10.1 | 2.46 – 0.63 | .78 / .14 / .08 | 0.70 |
| COV | 9.4 | 2.24 – 0.67 | .74 / .16 / .10 | 0.66 |
| EVE | 7.1 | 1.84 – 0.76 | .64 / .20 / .16 | 0.55 |
| CRY | 6.7 | 1.80 – 0.80 | .62 / .21 / .17 | 0.54 |
| NEW | 5.0 | 1.47 – 1.07 | .47 / .24 / .28 | 0.43 |
| MUN | 4.3 | 1.84 – 0.84 | .62 / .21 / .18 | 0.55 |
| ARS | 0.2 | 0.95 – 1.64 | .23 / .23 / .55 | 0.25 |

λ follows the derived attack/defence profile, not OVR alone — MUN sit closer on OVR but
carry a weaker defence than NEW, so MCI's λ is higher against them. The extremes are now
football-sized: 2.46 expected goals for the strongest side at home against the weakest,
where the old census fit asked for 3.34.

## Scoring envelope (fitted and gated)

`data/pl_scoring_envelope.json` is the source of truth: per-season rows for
2015-16 … 2024-25, the bands those rows produce, and the frozen pre-tune 1X2
baseline. The retune ([DR-20261125-19](dr-20261125-19)) sits inside every band and
keeps the mix:

| Metric | Real seasons (band) | Retuned model | Pre-tune model |
|--------|---------------------|---------------|----------------|
| Goals per game | 2.68 – 3.28 | 2.77 | 3.54 |
| Home share of goals | 0.502 – 0.573 | 0.535 | 0.532 |
| Champion GF (mean) | 68 – 106 | 101 | 140 |
| Champion's best 15 GF (mean) | 32 – 51 | 47 | 63 |
| Blowout rate (margin ≥ 3) | 0.158 – 0.205 | 0.201 | 0.294 |
| Home / draw / away | 0.445 / 0.233 / 0.322 | 0.438 / 0.202 / 0.360 | 0.441 / 0.189 / 0.371 |

Model readings: 20 sampled seasons, seed 7000, 7600 matches, 0.6 s headless. A
candidate passes only when every band holds **and** home, draw and away each sit
within 2 points of the pre-tune mix — the owner's constraint, enforced so a retune
cannot fix scoring by reshaping 1X2.

```bash
godot --headless --path . --script res://tools/poisson_calibrate.gd
```

The report audits λ for fixed pairings, then samples seasons. Overrides sweep a
candidate without editing code (`-- 20 7000 home_xg=1.35 rho=0.08`); the same gates
run in tier 1 (`tests/test_poisson_model.gd`).

## Dixon-Coles correction

`P(x,y) = τ(x,y) · Poisson(x; λ_h) · Poisson(y; λ_a)`, normalised on the 0–9 grid:

| Cell | τ | Effect at ρ = +0.08 |
|------|---|---------------------|
| 0-0 | 1 − λ_hλ_aρ | trimmed |
| 1-1 | 1 − ρ | trimmed |
| 1-0 | 1 + λ_aρ | lifted |
| 0-1 | 1 + λ_hρ | lifted |

Damping λ to the PL envelope lifts 0-0 and 1-1 draws about five points at ρ = −0.10 —
outside the owner's "keep the 1X2" constraint. The correction therefore leans the other
way: it trims the two low-scoring draws and lifts 1-0 / 0-1, which holds the sampled
home / draw / away mix within 2 points of the pre-tune shape. The cost is explicit —
1-1 is slightly rarer than a plain Dixon-Coles fit at this λ — and it is the price of
"dampen the scores, keep the result mix" ([DR-20261125-19](dr-20261125-19)).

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

**Retune, 25 Nov 2026.** [DR-20261125-19](dr-20261125-19) moved λ onto the PL scoring
envelope — a top home λ of 2.46 and an even fixture at 2.40 — without touching the
engine. Dispersion is a shape question the retune does not change, but every table row
above was read against the old λ (3.34 / 1.56): the mean and xG columns will now sit
high until the engine is retuned toward the new model. That retune is tracked as
[#192](https://github.com/waigore/footballsim/issues/192); run the dispatch census
after it, not before.
