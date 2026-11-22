# Open play

Continuous possession, actions, and Laws checks while `phase == play`. Parent: [Match](match). AI decisions: [Match AI](match-ai).

## Possession

- Owner’s team while a player has the ball.
- If loose and slow (`vel < 6`), last-touch team.
- Possession seconds accumulate into team stats each tick.

## Ball

3D state: `pos` (x,y), `z`, `vel`, `vz`, `spin`. Owned ball sticks to feet; loose ball uses gravity, drag, bounce, Magnus. Attribute mappings: `scripts/sim/attributes.gd`.

## Carrier actions

Engine APIs used by AI: `pass_ball`, `shoot_ball`, `clear_ball`, headers via aerial contest.

| Action | Notes |
|--------|-------|
| Pass | Ground / lofted / through / cross; aim noise from PAS, distance, pressure, home factor |
| Shot | Aim σ from SHO/dist/pressure; optional keeper “smother” redirects on-target non-penalties |
| Clear | Lofted away under pressure / deep |
| Header | Contested when ball height invites aerial |

**Kick-off lock:** AI waits 1.2s after kick-off before normal on-ball decisions.

## First touch

`chance = clamp(0.80 + q*0.26 - speed*0.006 - pressure*0.09, 0.42, 0.99)` (control quality from attrs).

## Tackle / foul / cards

Tackle chance ≈ `clamp(0.10 + def*0.50 - dri*0.30 + …, 0.04, 0.60)` with home/away nudge.

On miss, small foul probability (lower in the box). Foul in defending box → penalty; else free kick.

| Card | Rule |
|------|------|
| Yellow | ~11% of fouls (roll) |
| Second yellow → red | Two yellows |
| Straight red | DOGSO-like (attacker advanced, ≤1 defender goal-side, not in box) with p≈0.10 |

Sent-off players are removed from play. No separate referee agent — outcomes are probabilistic on the challenge.

## Offside

Flagged at the **pass** (attacking x past ball + second-last defender + halfway). AI skips many offside targets; better PAS skips more often. Flagged receiver → free kick to defence.

## Goalkeeping

Claim / parry / distribute in interactions; dive reaction delayed by GK attrs. Goal-line save chance from reach, handling, ball speed. GK distribution prefers short when style `possession > 0.58`.

## Expected goals

`xg = clamp(exp(-0.125*d) * (0.22 + ang*0.55) * aim_penalty, 0.008, 0.86)`.

Big chance if xG > 0.28. Non-penalty “smother”: if on target and `rand > p_goal` with `p_goal = clamp(0.015 + xg*0.16, 0.012, 0.18)` and another roll `< 0.87`, aim redirects toward the GK (save still resolved in flight/interactions).

Penalty conversion bias ≈ `0.76 + sho*0.0018`.

## Assists / own goals

Assist window ~16s on the prior kick. Own goals counted when the ball is put in by the defending side under the goal rules path.
