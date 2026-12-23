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
| Conditions | one per fixture from `FixtureConditions.of(save seed, fixture id, kickoff)`: `clear` 1.0 · `cloudy` 0.99 · `rain` 0.94 · `wind` 0.91 · `snow` 0.84; climate clear 60 · cloudy 24 · rain 11 · wind 4 · snow 1, snow only December–February |
| Modifiers | `home`, `away`, `total` on that same value; the neutral flatten merges in and a season sets `total` to 1.0 (tool/test only) |

Strength reading: attack = `0.60·SHO + 0.30·DRI + 0.10·PAS` weighted by role push;
midfield = `0.45·PAS + 0.30·DRI + 0.25·DEF`; defence = `0.70·DEF + 0.20·PHY + 0.10·OVR`
for defenders, plus the keeper's `0.40·DIV + 0.35·REF + 0.25·HAN`. Midfield feeds both
ends: effective attack `0.65·attack + 0.35·midfield`, effective defence
`0.75·defence + 0.25·midfield`.

## Expected goals

`λ_home = 1.35 · exp(0.78·(att_h − Ā)/10 + 0.78·(D̄ − def_a)/10) · weather · mods`

`λ_away = 1.16 · exp(0.78·(att_a − Ā)/10 + 0.78·(D̄ − def_h)/10) · weather · mods`

Ā/D̄ are the league means; λ is clamped to 0.05…6.5. Baselines and elasticities are
fitted to the scoring envelope, not the physics census: across a full round-robin
sampled seasons average **2.77 goals a game**, and a top side at home against the
weakest club sits at **3.68** — where the real league's best attacks sit. An even
fixture is 1.63 : 1.40 (3.03 goals) because both sides are above the league mean.

When a side starts with fewer than eleven fit bodies (`n` in `7..10`, so `m = 11 − n`
missing players), its own expected goals scale by `0.85^m` and its opponent's by
`1.20^m`, applied before the `[0.05, 6.5]` clamp. At 11v11 (`m = 0`) both
multipliers are `1.0`, leaving the calibrated envelope untouched. The AUTO path
reads the same fit-only XI and floor decision as Watch, passing that XI into team
strength so a short side is priced from the bodies it can actually field
([DR-20261217-01](dr-20261217-01)).

The elasticities fell from 0.98 when the ratings became FC-derived
([Player attributes](player-attributes)): the old hand-made set squeezed the league
into a ten-point band, while real player ratings separate top from bottom by about
thirteen, which pushed the blowout band out of its envelope. Lower elasticity, with
ρ compensating the draws, brought every band back inside
([DR-20261128-21](dr-20261128-21)).

## What the ratings produce

MCI (83.2 OVR XI) at home:

| Opponent | OVR gap | λ home–away | H / D / A | P(home ≥ 2 goals) |
|----------|---------|-------------|-----------|-------------------|
| IPS | 10.3 | 3.68 – 0.64 | .90 / .06 / .03 | 0.88 |
| COV | 10.6 | 3.63 – 0.60 | .91 / .06 / .03 | 0.88 |
| EVE | 4.7 | 2.11 – 0.76 | .69 / .17 / .13 | 0.62 |
| CRY | 3.7 | 2.12 – 0.83 | .68 / .18 / .14 | 0.63 |
| NEW | 2.3 | 1.86 – 0.99 | .59 / .20 / .21 | 0.56 |
| MUN | 3.1 | 2.07 – 1.09 | .61 / .19 / .20 | 0.61 |
| ARS | −1.5 | 1.40 – 1.26 | .41 / .23 / .35 | 0.41 |

λ follows the derived attack/defence profile, not OVR alone: COV edge MCI on paper and
still sit behind IPS in λ, because the model reads their defence. The spread is wider
than the old hand-made set produced — a ten-point XI gap is now a real rout — and the
envelope's blowout band is what keeps a season from filling with them.

## Scoring envelope (fitted and gated)

`data/pl_scoring_envelope.json` is the source of truth: per-season rows for
2015-16 … 2024-25, the bands those rows produce, and the frozen pre-tune 1X2
baseline. The current constants sit inside every band and keep the mix
([DR-20261125-19](dr-20261125-19), refitted for FC ratings by
[DR-20261128-21](dr-20261128-21)):

| Metric | Real seasons (band) | Current model | Pre-tune model |
|--------|---------------------|---------------|----------------|
| Goals per game | 2.68 – 3.28 | 2.77 | 3.54 |
| Home share of goals | 0.502 – 0.573 | 0.537 | 0.532 |
| Champion GF (mean) | 68 – 106 | 85 | 140 |
| Champion's best 15 GF (mean) | 32 – 51 | 41 | 63 |
| Blowout rate (margin ≥ 3) | 0.158 – 0.205 | 0.190 | 0.294 |
| Home / draw / away | 0.445 / 0.233 / 0.322 | 0.435 / 0.204 / 0.361 | 0.441 / 0.189 / 0.371 |

Model readings: 20 sampled seasons, seed 7000, 7600 matches, 0.6 s headless. A
candidate passes only when every band holds **and** home, draw and away each sit
within 2 points of the pre-tune mix — the owner's constraint, enforced so a retune
cannot fix scoring by reshaping 1X2.

```bash
godot --headless --path . --script res://tools/poisson_calibrate.gd
```

The report audits λ for fixed pairings, then samples seasons. Overrides sweep a
candidate without editing code (`-- 20 7000 home_xg=1.35 rho=0.10`); the same gates
run in tier 1 (`tests/test_poisson_model.gd`).

## Dixon-Coles correction

`P(x,y) = τ(x,y) · Poisson(x; λ_h) · Poisson(y; λ_a)`, normalised on the 0–9 grid:

| Cell | τ | Effect at ρ = +0.10 |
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

## Agreement with the watched match

The weather and modifier value is not a model-only knob. `FixtureConditions.of`
resolves it once per fixture from the save seed, the fixture id and the kickoff
date, so an auto replay and its watched match price the same game
([DR-20261203-02](dr-20261203-02)). A neutral round merges `LeagueCupTie.neutral_modifiers`
into the same value, so the flatten is one arithmetic on both paths. The engine's
`_calibrate_finishing` multiplies each side's `xg_form` by the weather, side and
total factor, and displayed xG carries the same factor as λ. One physical carrier
per rung keeps the live goal rate on the multiplier:

| Condition | λ | Live carrier |
|-----------|---|--------------|
| clear | 1.00 | none |
| cloudy | 0.99 | the multiplier only |
| rain | 0.94 | pass σ ×1.06; keeper parry chance up |
| wind | 0.91 | pass and shot σ ×1.10; lofted pass scatter up |
| snow | 0.84 | pass σ ×1.10; player speed ×0.96 |

`data/conditions_constraints.json` holds the ladder, the climate mix and the
physical terms beside the C-COND predicates; the clear-weather λ audit stays the
documented-constants check, and the envelope and census also run weather-weighted.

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

The same census is the landing gate for a movement change: the frozen in-repo
hills evaluator runs it as its `--final` tier, so movement that stays inside its
frozen bands still has to pass the Poisson agreement before it lands
([Match movement constraints](match-movement-constraints), [DR-20261205-01](dr-20261205-01)).

**The gate** (`.github/workflows/census.yml`, tier 2 only; also dispatchable with a bigger `n`):

- Anchors: MCI v IPS (rating gap) and MCI v MCI (even strength); grid n = 32, seeds 7000 + 13·i,
  fixed so a failure is engine drift rather than a fresh roll.
- The grid is split across four shard jobs per anchor (interleaved indices, so the shards
  partition it). Each plays eight matches, fails fast on the budget and uploads its rows; one
  assert job pools them (one row per seed), requires the whole grid, and owns both asserts.
- Dispersion: `|S² − λ| / λ ≤ 0.10 + 1.96 · sd(S²) / λ` — the **10% target** plus the two-sided
  95% sampling allowance at this n (≈±63–77% at n = 32).
- Sim cost: every full match ≤ **120 s** (40–80 s measured on the CI runners).
- Means: `|mean goals − mean xG| / mean xG ≤ 0.10 + 1.96 · sd(goals − xG) / √n / mean xG`, per
  side and pooled ([DR-20261127-08](dr-20261127-08)) — again the **10% target** plus the 95%
  allowance (≈±30% per side, ≈±22% pooled at n = 32). Pooled also gates the share of sides with
  `xG ≥ 2` that were blanked (25% ceiling; the Poisson-implied rate is ~8%).

**Why a band and not a 10% line.** The sample variance of 32 Poisson draws has a relative
standard deviation of 27–29%, so a literal 10% assert fails a correctly calibrated engine about
99% of runs — and could only be turned green by tuning to the fixed seeds. The grid therefore
asks the question its n can answer: has dispersion drifted further than sampling explains? The
10% figure stays the calibration target, measured by big-n censuses (`tests/check_poisson_agreement.gd`,
or dispatch `census.yml` with `n = 96`; the dispatch is a manual census, not the gate). The means
band carries the same allowance for the same reason: 32 matches resolve ~30% on a 2.8-goal cell.

**λ is not xG.** λ is this model's expected goals *for a fixture* — two numbers from the squad
ratings, before a ball is kicked. A team's **xG** is what the physics match itself created and
priced (one xG per chance, [Open play](open-play)); the census compares the goals the engine
scored with the xG the engine displayed, so a shot mix that drifts from λ's assumption gets
caught even while the scoreline stays inside the dispersion band.

**Current state, 26 Nov 2026 — after the keeper dive and the openness retune**
([DR-20261126-07](dr-20261126-07), [DR-20261126-08](dr-20261126-08)).
Two engine sources sat between the census and λ. The keeper's dive on a carrier only ran
once the ball had come loose, so a carried ball over the line was a goal worth a flat 0.85
xG at about one a match at even strength — a goal source the model has no term for, and one
that fell unevenly across the anchors. The dive now reads the carrier, so a walk-in survives
only when the keeper is beaten. The first refit ([DR-20261126-02](dr-20261126-02)) had been
measured with those walk-in goals in place and read 24–53% under λ once the dive landed; and
the multiplier could not see the other half of the gap either — the engine's chance creation
does not know the defence it faces, so a tight fixture's total barely moved while the model's
λ total moves ~30% between the anchors. Both sides' multiplier now carries the model's own
**openness** (λ total over the league baselines), and the constants are refitted:
`XG_SCALE` 0.335 → 0.50, `XG_CONTEST_ELASTICITY` 0.78 → 0.13, the venue premium still zero.
`PoissonModel` is untouched; creation, movement and AI constants did not move, so a watched
match keeps its rhythm (21.7 v 7.6 shots on the anchor, 14 v 15 even).

Measured at the pre-FC constants (λ 2.46 / 1.29 on the anchors); the census follows
the model, so it needs its own pass at the current λ
([DR-20261128-21](dr-20261128-21)) — the engine is calibrated toward the model, never
the other way round.

| Fixture | n | Engine goals | Model λ | Δ mean | Engine var | var/mean | Δ var | Band | Verdict |
|---------|---|--------------|---------|--------|------------|----------|-------|------|---------|
| MCI v IPS, before | 32 | 3.00 – 0.66 | 2.46 – 0.63 | +22% / +4% | 2.90 – 0.56 | 0.97 / 0.85 | +18% / −12% | ±64% / ±76% | pass |
| MCI v MCI, before | 32 | 2.06 – 1.38 | 1.29 – 1.11 | +60% / +24% | 2.00 – 1.34 | 0.97 / 0.97 | +55% / +21% | ±68% / ±70% | pass |
| MCI v IPS | 96 | 2.60 – 0.62 | 2.46 – 0.63 | **+6% / −2%** | 2.64 – 0.68 | 1.02 / 1.10 | +7% / +8% | ±41% / ±48% | pass |
| MCI v MCI | 96 | 1.35 – 1.06 | 1.29 – 1.11 | **+5% / −5%** | 1.58 – 1.09 | 1.17 / 1.03 | +23% / −1% | ±43% / ±44% | pass |
| MCI v IPS | 32 | 2.84 – 0.56 | 2.46 – 0.63 | +15% / −11% | 2.78 – 0.58 | 0.98 / 1.04 | +13% / −8% | ±64% / ±76% | pass |
| MCI v MCI | 32 | 1.28 – 0.94 | 1.29 – 1.11 | −1% / −15% | 1.37 – 0.96 | 1.07 / 1.02 | +6% / −13% | ±68% / ±70% | pass |

Reading:

- **Every cell of the big-n grid is inside the 10% mean target** — goals +6% / −2% and
  +5% / −5%, xG −1% / +3% and −9% / −2%. This is the first census on either λ where both
  anchors agree on both sides; the xG column is the low-noise read and the goals column is
  what the eye sees.
- **The walk-in was the uneven half.** Closing it took the even fixture from +38% / +30% to
  +5% / −5% without touching creation; the first refit could not, because a level cut that
  big would have deadened the open fixture instead.
- **The openness term lets the two fixtures sit on different levels.** An even game between
  two elite defences now prices each chance about 19% lower than the rating-gap fixture does,
  which is the model's own split between the two λ totals.
- **Dispersion stays inside the gate** on both grids, and the dispersion gaps on the big-n
  grid (7/8% and 23/−1%) are what a Poisson shape looks like when the level is honest.
- A 32-match cell carries ~15% noise at λ ≈ 2.5 and ~20% at λ ≈ 0.65, so its cells read
  wider than the n = 96 ones in the same direction; the big-n grid is the level evidence.

Earlier readings, kept for the record: the 24 Nov calibration
([DR-20261124-08](dr-20261124-08)) read +15% / −21% and +22% / +9% against the *old* λ
(3.34 / 1.56); the first PL-envelope refit ([DR-20261126-02](dr-20261126-02)) read
+3% / +4% and +38% / +30% at n = 32 before the keeper dive landed; the n = 40 census
(23 Nov) read MCI v BUR Δ var −22% / +26% and even strength +38% / +40%; a 48-match pool
(22 Nov) had MCI v BUR variance within 2% of λ and means −14% / +22%; 12-match sub-samples
read 3.47 and 3.75 before settling at 3.17 — 12-match censuses cannot resolve 10%.

**Retune history.** [DR-20261125-19](dr-20261125-19) moved λ onto the PL scoring envelope — a
top home λ of 2.46 and an even fixture at 2.40 — without touching the engine, and said so:
the engine's means would sit high until it was retuned toward the new model.
[DR-20261126-02](dr-20261126-02) was the first refit; [DR-20261126-07](dr-20261126-07) closed
the walk-in leak it had been absorbing, and [DR-20261126-08](dr-20261126-08) refitted the
level with the fixture's openness. Run the dispatch census (`n = 96`) before claiming a level
on either anchor.

On 23 Dec 2026 the finishing level was restored to `XG_SCALE` 0.50 after the Swedish seed
refresh (#2383) re-matched Ipswich and Man City cards and pushed the Poisson scoring smoke
under λ; the calibration had drifted to 0.36 in #1207. The 23 Dec census at n = 32 passes both
anchors (MCI v IPS 2.16–0.62 goals against 2.79–0.64 xG; MCI v MCI 1.50–1.69 against 1.80–1.59;
pooled 1.49 goals against 1.70 xG, gap 12.4% inside the 20.1% band). No scoring band, census
tolerance or movement band changed (#2397, PR #2408).
