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

`λ_home = 1.52 · exp(0.90·(att_h − Ā)/10 + 0.90·(D̄ − def_a)/10) · weather · mods`

`λ_away = 1.18 · exp(0.90·(att_a − Ā)/10 + 0.90·(D̄ − def_h)/10) · weather · mods`

Ā/D̄ are the league means; λ is clamped to 0.05…6.5. Elasticity 0.90 per 10 rating
points makes an 11-point squad gap land near 2.84 : 0.58 — the same split the physics
engine creates from those squads, so the two describe the same football.

## What the ratings produce

MCI (85.2 OVR) at home:

| Opponent | OVR gap | λ home–away | P(home ≥ 2 goals) |
|----------|---------|-------------|-------------------|
| BUR | 11.0 | 2.84 – 0.58 | 0.78 |
| WOL | 9.4 | 2.45 – 0.69 | 0.70 |
| EVE | 7.1 | 2.03 – 0.80 | 0.60 |
| CRY | 6.7 | 1.99 – 0.85 | 0.59 |
| NEW | 5.0 | 1.66 – 1.10 | 0.49 |
| MUN | 4.3 | 2.03 – 0.89 | 0.60 |
| ARS | 0.2 | 1.11 – 1.64 | 0.30 |

λ follows the derived attack/defence profile, not OVR alone — MUN sit closer on OVR but
carry a weaker defence than NEW, so MCI's λ is higher against them.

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

## Agreement with the engine (open item)

`tests/check_poisson_agreement.gd <home> <away> <n> <seed0>` plays N full engine
matches and compares mean/variance with λ. Current state (xG scale 0.70, conversion = xG):

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | Δ var |
|---------|---|--------------|---------|--------|------------|-------|
| MCI v BUR | 12 | 3.75 – 0.58 | 2.84 – 0.58 | +32% / +1% | 5.30 – 0.27 | +86% / −54% |
| BUR v MCI | 12 | 0.67 – 3.17 | 0.74 – 1.95 | −10% / +62% | 0.79 – 3.24 | +6% / +66% |

The pattern is consistent: **the weaker side matches λ (±10%), the stronger side runs
30–60% hot.** Conversion is no longer the cause (goals now track xG ~1.0:1, the old engine
ran 0.7:1). The engine's governing xG is 3.2/2.7 for the dominant side against the model's
2.8/2.0 — its strength sensitivity in chance creation is too steep, so no single finishing
factor can close both sides. At n = 12 the 95% CI on the mean is ±1.3 goals; a definitive
±10% check needs ~120 matches per side.

Next lever: bring the engine's chance creation down and flatten the strong/weak split
(shape, pressing, clearance quality) — then re-run the harness and record the table.
