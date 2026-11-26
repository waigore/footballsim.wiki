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

## The frame

The goal mouth is a plane, and the frame around it is real geometry
([DR-20261125-01](dr-20261125-01)):

| Crossing point | Result |
|----------------|--------|
| Inside the posts, under the bar | Goal (the keeper may still keep it out at the line) |
| Within `0.17 m` of a post, or the same band over the bar | **Woodwork**: credited to the shooting side, ball rebounds into play, no restart |
| Anything else over the line | Corner or goal kick, by last touch |

A chance the finishing roll priced as a goal is never denied by the frame. The
chances the roll prices out are struck either at the keeper or — about one in
five — at the frame: no swerve, 7 cm outside a post or just over the bar, with
the keeper as the backstop. The crossing point is read back from the tick that
carried the ball past the plane, so a post is where the shot actually went.

## Interceptions and momentum

- **Interception**: an opponent takes a loose ball that the other side kicked,
  that nobody has touched since, still travelling (≥ 6 m/s), within 3 s of the
  pass, and not a shot. Credited to the player and the side.
- **Momentum**: a decaying sum of what each side produced (goals, shots,
  saves/blocks credited to the attacker, corners, crosses), halving every 90 s
  of play. Read per side in `0..1` on `summary()`; it changes no decision. The
  broadcast shows it as the match-stats card's momentum footer
  ([DR-20261125-02](dr-20261125-02)): the two levels stay independent, so the
  meter never turns them into a single share.
- **Rating**: one formula (`PLSimStats.rating()`), written into every player
  line at full time, printed by the card and persisted by the ledger.

## Goalkeeping

Claim / parry / distribute in interactions; dive reaction delayed by GK attrs. Goal-line save chance from reach, handling, ball speed. GK distribution prefers short when style `possession > 0.58`.

A keeper's long ball — the goal kick and the punt from his hands — is struck by
his own **KICKING** bar: reach and truth, both monotone, neutral at the league
mean ([DR-20261126-25](dr-20261126-25)). The shipped 49–79 starters' spread is
worth ~13.5 m of ground across a ~59 m ball, and a boot under the mean also
sprays it (up to 2.5 m). A boot at or above the mean lands the engine's own
target exactly, so the league's mean keeper is unchanged.

## Expected goals

`xg = clamp(exp(-0.125*d) * (0.22 + ang*0.55) * aim_penalty, 0.008, 0.86)`.

Big chance if xG > 0.28. A shot converts with `p = xG` (positional xG ×
`XG_SCALE` × the side's share of the model's rating gradient × a venue premium),
so a match's goals track its expected goals ([DR-20261122-04](dr-20261122-04),
[DR-20261125-01](dr-20261125-01)). A chance that does not convert is aimed at
the keeper (or, one in five, at the frame) so the keeper's save is honest and no
second roll can let a priced-out goal through.

Penalty conversion bias ≈ `0.76 + sho*0.0018`.

## Assists / own goals

Assist window ~16s on the prior kick. Own goals counted when the ball is put in by the defending side under the goal rules path.
