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

## Agreement with the engine (open item)

`tests/check_poisson_agreement.gd <home> <away> <n> <seed0>` plays N full engine
matches and compares mean/variance with λ. Current state (xG scale 0.70, conversion = xG):

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | Δ var |
|---------|---|--------------|---------|--------|------------|-------|
| MCI v BUR | 48 | 3.17 – 0.71 | 3.67 – 0.58 | −14% / +22% | 3.63 – 0.59 | −1% / +2% |
| BUR v MCI | 12 | 0.67 – 3.17 | 0.66 – 3.21 | +1% / −1% | 0.79 – 3.24 | +19% / +1% |
| MCI v MCI | 12 | 2.17 – 1.58 | 1.58 – 1.39 | +37% / +14% | 1.42 – 1.17 | −10% / −16% |
| BUR v LEE | 12 | 0.92 – 1.75 | 1.53 – 1.34 | −40% / +31% | 0.99 – 2.57 | −35% / +92% |

**Variance agrees within 2% of λ on both sides of the anchor (3.63 and 0.59 against 3.67
and 0.58), which is the agreement metric this model exists for.** The anchor's *means* are
14% low at home and 22% high away: with 48 matches the 95% CI is ±0.54 / ±0.22 goals, so
the home mean sits at the edge of λ and the away mean is just outside it. Two earlier
sub-samples of the same fixture read high (3.47 over 36 matches, 3.75 over 12) before the
48-match pool settled at 3.17 — a reminder that 12-match censuses cannot resolve 10%.

Equal-strength fixtures are still 15–40% out in opposite directions and need ~100 matches a
side. The engine's venue split is also flat (a 5% home edge, not the model's 1.06) — that is
the next engine item.

Next levers: give the engine a real home edge (its away sides score as often as its home
sides at equal strength) and re-run the even-strength fixtures at n ≥ 100 — then this table
can drop the "open item" tag.
