# Open play

The stamina a body spends as it moves, and the speed cap that falls with it, is stated once on [Match](match#stamina) ([Stamina constraints](stamina-constraints)).

Continuous possession, actions, and Laws checks while `phase == play`. Parent: [Match](match). AI decisions: [Match AI](match-ai).

## Possession

- Owner’s team while a player has the ball.
- If loose and slow (`vel < 6`), last-touch team.
- Possession seconds accumulate into team stats each tick.

## Ball

3D state: `pos` (x,y), `z`, `vel`, `vz`, `spin`. Owned ball sticks to feet; loose ball uses gravity, drag, bounce, Magnus. Attribute mappings: `scripts/sim/attributes.gd`.

## Out of play

The match ball is a point. The instant that point crosses a touchline or goal
line the ball is out: no further touch or claim is allowed, and height does
not keep it in. When it crosses a goal line, the engine first calculates the
exact point `(y, z)` where the flight crossed that line. While the ball is
behind the line, no player or keeper may touch it before the goal-line check
runs. The early out-of-play lock only takes crossings well wide of the frame
(`|y − W/2| > GOAL_W/2 + 0.17 m`, more than 3.83 m from mid-width); every
crossing inside the goal mouth plus the `0.17 m` frame band goes to the
goal-line verdict, so post shots and angled crossings inside the frame are
never locked out early. A point past a goal line wins even at a corner flag.

The line the ball crossed is also the defending side's own goal line in every
half and extra-time period. A goal-line exit locks to that line, never the
opposite end, and the ball coasts up to **3.0 m** behind the line it crossed
(or stops at **0.05 m/s**). The corner or goal kick is then set at that same
crossed end. A ball that crosses between the posts and under the bar is
resolved before any out-of-play lock as a goal, a line save, woodwork or a
goal-line out ([Restarts](restarts), [Match phase constraints](match-phase-constraints),
[DR-20261205-02](dr-20261205-02), [DR-20261219-06](dr-20261219-06)).

After it is out the ball keeps its velocity into the run-off. The match clock
runs through the coast and the restart set-up, and routine outs do not credit
added time. A carrier may take the ball over the line, and players may step
slightly into the run-off before returning to the pitch.

From the end of the coast, the ball does not jump to the restart spot: every
goal kick, corner and throw-in runs the deterministic 1.00 s placement
transition on match time ([Restarts](restarts), [DR-20261225-14](dr-20261225-14)).
It fades out at the coast end point over 0.25 s, stays hidden for a 0.50 s
retrieval gap (ball, shadow and trail cleared), then fades in on the legal
restart spot over 0.25 s and stays settled until the restart is taken. The
transition fits inside the existing restart base wait, adds no time and uses no
random draws; kick-offs, free kicks and penalties stay immediately visible on
their spot.

## Carrier actions

Engine APIs used by AI: `pass_ball`, `shoot_ball`, `clear_ball`, headers via aerial contest.

| Action | Notes |
|--------|-------|
| Pass | Ground / lofted / through / cross; aim noise from PAS, distance, pressure, home factor |
| Shot | Aim σ from SHO/dist/pressure; one xG per shot, split into a clean finish, a live on-target shot the keeper must save, or a miss ([DR-20261127-08](dr-20261127-08)) |
| Clear | Lofted away under pressure / deep |
| Header | Contested when ball height invites aerial |

**Kick-off lock:** AI waits 1.2s after kick-off before normal on-ball decisions.

## Pass volume

A full regulation match (90 minutes plus added time) carries a combined
`700–900` pass attempts as the typical mass, with 1000+ in at most 3 of a
40-match seeded sample. Attempts are counted in `pass_ball`; completions on a
teammate claim. A carrier's decide cooldown is
`decide_cadence(tempo, pressure, deep_attack)` — `0.31 s` deep / `8.16 s` open at
neutral tempo, shorter at higher tempo and under pressure — and the same
cooldown starts on receipt, so a one-touch chain cannot bypass it. A pass must
beat the dribble score by `1.60` in the middle and defensive thirds; the final
third and cross/through balls keep the pre-tuning bar. Under heavy pressure
(`pressure ≥ 0.80`) in the middle or defensive thirds that margin drops to `0`,
and a claim at `pressure ≥ 0.70` caps the initial receipt wait at `0.35 s`; a
carrier waiting on an unpressed timer may decide once `0.35 s` has passed since
claiming when pressure reaches `0.70`. Unpressed play keeps the same cadence
and margin. The longer build-up hold is matched by a dribble run that stretches
to the next decision and proactive runs that commit inside `1.6 s` of it, so
slow possession does not stall attacks. There is no mid-match ceiling: a high
total stays possible but rare
([Pass volume constraints](pass-volume-constraints),
[DR-20261215-02](dr-20261215-02), [DR-20261219-07](dr-20261219-07),
[DR-20261220-04](dr-20261220-04)).

## First touch

`chance = clamp(0.80 + q*0.26 - speed*0.006 - pressure*0.09, 0.42, 0.99)` (control quality from attrs).

## Tackle / foul / cards

Tackle chance ≈ `0.055 × clamp(0.10 + def*0.50 - dri*0.30 + …, 0.04, 0.60)` with home/away nudge, calibrated so the automatic 0.75 s challenge rhythm lands team tackles in the 12–25 band.

On miss, the small foul probability (scaled by `0.65`, lower in the box) is rolled. Foul in defending box → penalty; else free kick ([DR-20261220-04](dr-20261220-04)).

A won tackle that strips the carrier also counts one **dispossession** on that
carrier. It is the duel's other side: the defender's tackle and the carrier's
dispossession rise together. A failed tackle, a foul, an intercepted pass or a
loose miscontrol is not a dispossession ([DR-20261206-06](dr-20261206-06)).

**Winning a tackle.** A won tackle splits by the defender's `def` rating. A
clean win when the same roll lands inside
`clamp(0.35 + def × 0.40, 0.35, 0.75)` of the chance claims the ball with a
`0.0 s` tackler lockout and `0.25 s` action time. Any other win is a
knock-loose: a `0.28 s` tackler lockout, the ball `0.45 m` from the tackler on
the ground at `4.5–7.0 m/s` away from the beaten carrier (never back through
his body; biased away from the defender's own goal in the defending box). The
beaten carrier is locked out for `0.95 s`; a missed tackle without a foul
locks the defender out for `0.75 s`.

**Two-player duel cap.** The engine tracks the active opposing pair, start
clock, opposing transfer count and the last touch clock. A third-player touch,
out of play, restart, goal, half-time, clean separation above `3.5 m` while
one holds the ball, or a held ball with no opposing touch for `1.2 s` resets
it. At `3.0 s` with at least two opposing transfers the backstop fouls
the challenger (`30%` when one owns the ball) or clears the ball away at
`8.0–11.5 m/s` (`vz 0.8–1.8`, `z 0.2`) and locks both out for `0.85 s`. No
active exchange exceeds `3.5 s`, and backstop events never count as tackles or
dispossessions ([DR-20261219-07](dr-20261219-07),
[DR-20261220-05](dr-20261220-05)).

**A last-man (DOGSO) foul is one geometry.** It needs the victim in the
opponents' half, attacking progress past the shipped `0.62 × length` band, and
at most one opponent between him and the goal line — **the keeper included**. One
outfielder plus the keeper is two, so it is not DOGSO. Where it lands decides the
card ([DR-20261201-12](dr-20261201-12)):

| Offence | Restart | Card |
|---------|---------|------|
| Last-man foul **outside** the defender's own box | Free kick | **Straight red, always** (no roll) |
| Last-man foul **inside** that box | Penalty | **Yellow**, or a second-yellow **red** when already booked |
| Any other foul | Free kick or penalty | ~11% yellow (roll); a second yellow becomes a red |
| Handball in the box | Penalty | Yellow, or a second-yellow send-off when already booked ([Handball](handball)) |

Sent-off players are removed from play. No separate referee agent — outcomes are probabilistic on the challenge. An ordinary foul never takes the straight-red path. A handball outside the box is a restart only and never books. AUTO keeps its own synthetic card priors and invents no last-man test from a scoreline.

A removal that leaves a side with fewer than seven players on the pitch ends the
match at once as an abandon: no further play, no extra time and no shootout, and
the result is 3–0 to the side still at seven unless its live lead was already
above 3–0, which stands. The side reduced never keeps a lead ([Match](match),
[DR-20261201-11](dr-20261201-11)).

## Rebound after a saved penalty

A penalty saved in open play keeps live play: the ball stays in play and any
player may follow up. A penalty taken at the end of a period does **not** — the
kick is complete at the first of the ball stopping, the ball going out, or any
player other than the defending goalkeeper touching it, with no rebound goal
([Restarts](restarts), [Match clock constraints](match-clock-constraints),
[DR-20261201-08](dr-20261201-08)).

The background path (AUTO fixtures) follows the same laws. A second booking is a
red, the player is removed for the rest of the match, and the report never lists
one player booked twice without that send-off ([Match report
constraints](match-report-constraints)).

## Offside

The watched engine referees the offside law ([DR-20261201-03](dr-20261201-03)).
The held defensive line is the offside reference the law already uses: the
second-last opponent is the line the block keeps
([DR-20261203-12](dr-20261203-12)).

**Position** is judged at the instant a teammate plays or touches the ball. A
player is in an offside position only if he is in the opponents' half and a
playable part of his head, body or feet is nearer the opponents' goal line than
both the ball and the second-last opponent. Every opponent counts, the keeper
included. Being in that position is not an offence on its own.

**Involvement** draws the whistle: the flagged player touches or plays the ball,
challenges an opponent for it, obstructs an opponent's line of vision or
movement, or gains an advantage from a rebound, deflection or save. A mere run
toward the ball is not enough.

**Resets.** A defender's deliberate play resets the phase for the attackers; a
deflection or a deliberate save does not. The offside player cannot reset his
own status by touching the ball.

**Restarts.** A player who receives the ball directly from a goal kick, throw-in
or corner cannot be offside. Other teammate kicks, including free kicks and
kick-offs, use the normal test.

The event and commentary name the offside player; the defending side gets an
indirect free kick at the offence spot; the player and team are each counted
once. The engine reads ground position for head, body and feet, so arms cannot be
excluded, and the `0.35 m` past the ball and `0.45 m` past the second-last
opponent are clear-daylight margins, not Law geometry. The auto resolver is a
scoreline model with no phases, so it carries no offside detail.

## The frame

The goal mouth is a plane, and the frame around it is real geometry
([DR-20261125-01](dr-20261125-01), [DR-20261219-06](dr-20261219-06)):

Shots carry one explicit branch: a **planned goal**, a **save** shot, a
**frame** shot, or a wide **miss** (deflections, loose balls and passes carry
none). At the goal line:

| Crossing point | Result |
|----------------|--------|
| Inside the posts, under the bar | Goal (the keeper may still keep it out at the line). A miss or frame shot can never score here: only planned, save and loose crossings may resolve as the goal mouth |
| Within `0.17 m` of a post, or the same band around the bar (including its underside) | **Woodwork** when the attacking side touched the ball last: credited to the shooting side, the shot state is cleared, and the ball rebounds `0.55 m` back into play with inward horizontal speed — `0.45 ×` the incoming x-speed off the bar, `0.55 ×` plus lateral roll off a post. Play continues live; there is no restart. A defending last touch earns no woodwork credit and falls through to a goal-line exit |
| Anything else over the line | Corner or goal kick, by last touch |

A planned goal is never denied by the frame, and a wide miss goes out without
a frame check. About one in five misses takes the frame branch: 25 in 100 are
aimed at the bar and the rest at a post. Bar shots aim `0.05 m` over the bar
and post shots `0.07 m` outside a post, with their flight time taken to that
aim point rather than the goal's centre.

Once a goal is scored, the ball stays on the turf inside the conceding goal's
net for the whole 3.4-second celebration ([DR-20261219-05](dr-20261219-05)). The
net is 2.1 m deep and 7.32 m wide, with its back and side collision planes inset
0.35 m from the drawn netting. On the scoring tick the ball sits on the turf
(`z = 0`, `vz = 0`, `spin = 0`), keeps 20% of its incoming horizontal speed and
is resolved against those bounds. On every goal-phase tick it rolls at 55% speed
with normal ground deceleration and rebounds deterministically off the back and
side netting at 0.25 normal restitution with 0.45 tangential damping, never
crossing back onto the pitch; a rebound that reaches the goal line is clamped
there with its pitch-ward speed zeroed and lateral speed damped by 45%. Live
replays and goal highlight clips record those engine frames directly, so both
show the same contained ball. Penalty shootouts and AUTO scoreline matches have
no ball flight and are unchanged.

## xG and on target

**A team's xG is the goals its chances are worth.** Each shot carries exactly
one xG value — the probability that chance becomes a goal (`expected_goals`,
or the penalty conversion for a penalty) — and exactly one shot and one xG
entry are recorded per chance, headers included
([DR-20261127-08](dr-20261127-08)). A chance's expected goals are then its xG,
which is what the tier-2 census hard-gates.

The priced chance is split so the keeper is never a rubber stamp
(`_shot_split`, `line_save_chance`):

| Roll | Share of the chance | What the ball does |
|------|--------------------|--------------------|
| Clean finish | `(xG − on_target · (1 − save)) / save` | Aimed inside a post; a **planned goal**, never denied by the frame or a save |
| Live shot | `residual = on_target − clean`, with `on_target = min(0.26 + xG, xG / (1 − save), 0.92)` | Aimed inside a post with no flag: the **goal line** rolls the keeper's own save chance; beat him and the shot is a goal |
| Miss | the rest | Wide of the post, or (`WOODWORK_P`, about one in five of these) 7 cm off a post or just over the bar, taking the frame branch |

Nothing is steered at the keeper and no save is forced: `save` is the keeper's
line-save chance (dive reach, handling, shot speed and how far he is from the
crossing point against his stretch), the same number the goal line rolls.
Solving the split from that save keeps `clean + live · (1 − save) = xG`, so mean
goals equal mean displayed xG while a keeper caught out of position can still be
beaten.

| Reading | Meaning |
|---------|---------|
| **Shot xG** | the probability that chance becomes a goal |
| **Team xG** | the sum of its chances' xG — its expected goals |
| **On target** | a shot heading for the mouth between the posts and under the bar, so it can still be saved **or** scored; a shot that strikes the frame is not on target |
| **Saves** | shots the keeper kept out at the line or in flight — never a scripted outcome |

This is not Poisson λ. λ is the scoreline model's expected goals for a fixture
([Poisson outcome model](poisson-model)); team xG is what the physics match
itself created and priced.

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

The keeper obeys Law 12's handling rules ([DR-20261206-06](dr-20261206-04)). He
may use his hands only inside his own penalty area, and only when the last
deliberate play was **not** a teammate's kick and **not** a teammate's throw-in.
Headers, a chest or knee from a teammate, an opponent's touch, and a shot or
cross from the other side may still be caught.

| Offence | Restart | Card |
|---------|---------|------|
| Handles outside his own penalty area | Direct free kick at the point of contact | None |
| Inside his area, handles a ball kicked by a teammate | Indirect free kick at the point of the handle | None |
| Inside his area, handles a direct throw-in from a teammate | Indirect free kick at the point of the handle | None |
| Handles again after his own release, before another touch | Indirect free kick at the point of the handle | None |
| Holds the ball with his hands for more than eight seconds | Corner to the other side, from the flag nearer where he stood | None |

While he is legally holding a catch, no opponent may strip the ball (no tackle
credit, no strip).

When the keeper gains feet possession inside his own penalty area — a goal kick
he keeps or receives, a back-pass control, a parry he plays with his feet, or a
catch he puts down — opponents may close him down but the tackle gate is off
against him for **2.0 seconds**, or until he releases the ball (pass, clear or
punt leaves his possession), whichever comes first. After the window he is an
ordinary carrier and normal tackles apply. The window is deterministic and runs
on the match clock. Inside his own six-yard box the keeper does not carry; under
pressure he clears or uses his hands. A loose crowd scatter there is biased away
from his goal so a body pile cannot deflect the ball in without a fair touch.

A legal catch rolls a hold chance of `clamp(0.55 + handling × 0.5 − speed × 0.018,
0.25, 0.98)`; handling is the bar divided by 100 and speed is the ball's speed. A
held ball is kept for the **0.8 s** short hold. A miss is a parry: the ball
leaves wide into the field using the shared save-rebound speed and loft rule
below ([DR-20261219-04](dr-20261219-04)). A hold or a parry on a shot from the
other side inside four seconds counts as a save.

The keeper AI plays the legal option first: outside his area he uses his feet,
and on a teammate's kick or throw-in he controls with his feet and kicks on. The
law table still awards the real restart for any handle that slips through. The
queue of ordinary play is the AI avoid path, not a whistle.

The kick from his hands is short only when the side's possession is above
**0.58**, the pressure on him is under **0.9**, a **62-in-100** roll passes and a
teammate is within **34 m**; otherwise he punts.

A keeper's long ball — the goal kick and the punt from his hands — is struck by
his own **KICKING** bar: reach and truth, both monotone, neutral at the league
mean ([DR-20261126-25](dr-20261126-25)). The shipped 49–79 starters' spread is
worth ~13.5 m of ground across a ~59 m ball, and a boot under the mean also
sprays it (up to 2.5 m). A boot at or above the mean lands the engine's own
target exactly, so the league's mean keeper is unchanged.

The goal-line save chance is `0.91 + (stretch − distance) × 0.06 + (handling −
0.8) × 0.25 − speed × 0.003`, clamped to 0.18–0.985, with keeper stretch
`min(2.4, dive_reach + 1.05)`. A crossing at or beyond stretch has no chance;
there is no `+3.2 m` pad. Contact is the reachable point toward the ball, capped
at stretch. The keeper snaps to that contact at the save tick, the ball starts
there, and the rebound reflects the incoming velocity about the body-to-ball
direction. On all three save rebound paths — the goal-line save, a claim parry,
and the parry of an end-of-period penalty — outgoing speed is the incoming shot
speed times a share running from **0.25** (weak handling) down to **0.12**
(strong handling), with a small seeded draw (`±6%`, clamped inside `0.12–0.25`),
capped at **4.5 m/s** ([DR-20261219-04](dr-20261219-04)). All three paths use a
softened pop-up (`0.25 m` high, `0.55 m/s` upward) so an untouched rebound drops
near the keeper and settles **3–12 m** from the save spot. The dive starts only
after his reaction time `max(0.10, 0.34 − reflex × 0.0024)` times a 0.75–1.35
draw, and he commits only when the crossing point is within stretch; otherwise
he holds his guard line.

**Outfield blocks.** A shot block uses outfield stretch `min(1.15, 0.80 + phy ×
0.007)`. A block is horizontal contact within stretch; outside it there is no
block. The blocker snaps to the contact, the ball starts there, and the
deflection reflects the incoming velocity about the body-to-ball direction at
0.25–0.5× the incoming speed, with the own-goal keep-out bias. The keeper's
claim and hold keep their own 1.75 m / 1.2 m radii. Height gates are unchanged:
a block is under 1.9 m and a claim under 2.6 m.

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

The last fair touch decides. A ball that has crossed the line between the posts
and under the bar is one goal for the side attacking that goal, whoever touched
it last — the defending keeper included. It is never a corner and never returned
to play; the next phase is the conceding side's kick-off. When the last fair
touch is a defending player the goal is an own goal: the benefiting side's score
rises, the defender is named, his own-goals tally rises, and his goals tally
does not. Kick-off still goes to the side that conceded.

A touch from an illegal contest — a strip of a held ball or of the two-second
protected distribution window — is not a fair touch and does not transfer the
last touch for goal crediting. A loot-and-deflect goal therefore credits the
attacking side and is never a keeper own goal. Lawful own goals still follow the
last fair touch, including the penalty carried over the line below. Repeated
near-line jostle own goals against the keeper are a fidelity defect, not
intended last-touch scoring.

The ordinary assist window is about sixteen seconds on the prior kick. An own
goal's helper is the benefiting side's last touch inside that same window, never
the defender; with no qualifying touch there is no helper. A deflected shot
names the shooter, which is wider than the Laws' assist rule but keeps the
watched path, the auto path and the player line on one rule.

A penalty that goes in from the taker's kick is the taker's goal, marked
`(PEN)`, never an own goal. A touch by any other player clears the penalty mark,
so a held, cleared or rebounded penalty is an ordinary goal or an own goal. A
keeper who holds a penalty and carries it over his own line scores an own goal
with no penalty mark. The scorer is written once, as the plain name, and
everywhere the flag is held — goal sheet, stored row, clip, HUD and roundup —
` (OG)` is appended by whoever shows it ([DR-20261203-13](dr-20261203-13)).
