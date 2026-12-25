# Restarts

Dead-ball set pieces and judgement while `phase == restart`. Parent: [Match](match).

## Kinds and base delay

| Kind | Base delay | Stoppage event? | Notes |
|------|------------|-----------------|-------|
| Kick-off | 1.6s | no | No shape wait; short pass forward; opponents outside centre circle |
| Throw-in | 1.5s | no (routine; a 2.4 s hold credits) | Nearest outfield taker; opponents held 2 m after every tick; teammates 3 m from the spot |
| Goal kick | 2.4s | no (routine; a 2.4 s hold credits) | GK takes; opponents held outside the area after every tick; teammates 3 m from the spot; short if style possession > 0.58 else long |
| Corner | 3.2s | no (routine; a 2.4 s hold credits) | Routine cross to the near or far post of the flag taken from; opponents held 9.15 m after every tick; teammates 3 m from the spot (corner runners exempt) |
| Free kick | 2.8s | no (routine; a booked foul or 2.4 s hold credits) | Shoot / cross / short; opponents held 9.15 m after every tick, goal-line exception; teammates 3 m from the spot |
| Penalty | 3.6s | no | Best SHO/OVR outfield taker; no shape wait; always taken from the penalty mark |

Every penalty — a foul or a handball in the box — is placed on the penalty mark
(`PEN_D` at the defending goal's end, halfway across), never at the point of
contact ([Handball](handball), [DR-20261201-05](dr-20261201-05)). The referee
closes on the mark for the whistle.

## The ball out of play

The restart is locked the moment the ball's point crosses a line, from that line
and the last touch, then the ball coasts up to 3.0 m into the run-off (or stops)
before the spot is taken ([Open play](open-play), [Match phase
constraints](match-phase-constraints), [DR-20261205-02](dr-20261205-02),
[DR-20261219-06](dr-20261219-06)).

A goal-line exit locks to the line the ball actually crossed, which is the
defending side's own goal line in every half and extra-time period; the ball
never snaps to the opposite end, and the resulting corner or goal kick is set
at that same crossed end. The early out-of-play lock only takes crossings
outside the goal mouth plus the `0.17 m` frame band (`|cross_y − W/2| >
GOAL_W/2 + 0.17 m`); every crossing inside that band is resolved as a goal, a
line save, a woodwork rebound or a goal-line out before the coast starts. No
player or keeper touches the ball behind the line before that check runs.

| Exit | Restart | Side | Where it is put down |
|------|---------|------|----------------------|
| Goal line, last touch by the side defending that goal | Corner | The other side | That goal line, at the flag on the half of the width the ball left |
| Goal line, any other last touch, or no touch | Goal kick | The side defending that goal | Middle of that end's six-yard line, 5.5 m out |
| Touchline | Throw-in | The side that did not touch it last | That touchline, at the crossing length, kept between 0.5 m and 104.5 m off the flag |
| Touchline, no touch and one side has the ball | Throw-in | The side without the ball | As above |
| Touchline, no touch and no possession | Throw-in | The away side | As above |

A point past a goal line is a goal-line exit even at a corner flag. Changing
ends moves the corner and goal-kick ends with the sides, and the ball never
snaps to the other end, while a throw-in stays on the touchline it crossed. The match clock runs through the coast and the
restart preparation; routine outs do not credit the added-time board
([Added time](added-time)).

**Ball placement transition.** After the coast ends, a goal kick, corner or
throw-in runs one deterministic 1.00 s transition on match time inside the
start of its existing base wait, with zero random draws
([DR-20261225-14](dr-20261225-14)): 0.25 s fade-out at the coast end point
(trail stops appending; camera stays near the exit), 0.50 s hidden retrieval gap
(ball and shadow not drawn; trail cleared; camera glides to the spot), then
0.25 s fade-in on the restart spot (trail stays clear until settled). From
1.00 s the ball sits fully visible on the spot until the kick or throw.
Kick-offs, free kicks and penalties do not run this transition and are
immediately visible on their spots. Live play, live highlights and saved replay
clips match: replay frames carry ball opacity and frame blending never
interpolates ball position across a hidden frame. Proved by `C-PHASE-40` in
[Match phase constraints](match-phase-constraints).

**Taker.** A goal kick is taken by the keeper in the keeper slot. A penalty is
taken by the outfield player with the highest `SHO × 1.4 + OVR` — the same score
the shootout's first taker uses (`MatchEngine.penalty_taker_score`). The tactics
board does not choose a penalty taker; the unused penalty routine key is retired.

A throw-in, a corner and a free kick are taken by the nearest outfield teammate
to the spot who is still on the pitch. The keeper does not take these. Two
players the same distance away are split by the lower shirt number. The taker is
chosen when the restart is given, and the same rule picks again if he has left
before the kick. The commentary names him.

**The 9.15 m ring.** On a corner or a free kick, until the ball is kicked again,
every opponent stands at least 9.15 m from the spot — the keeper included. The
award walks anyone closer straight back to 9.55 m. The restart tick holds the
ring before and after movement each tick: an opponent who would step inside is
walked out again, and a target that aims inside the ring is clamped to it. An
opponent at or inside the edge with inward speed has the inward radial part of
that speed removed so he glides along the wall instead of walking back in, and
the post-move hold clamps him back out if he does cross. An opponent already
outside is never pulled in, and nobody is pulled in to form a wall. If walking a
free-kick defender out would put him past his own goal line, he stands on that
goal line between the posts instead — the only place closer than 9.15 m that is
allowed (Law 13). Corners have no such exception (Law 17).

**Throw-in stand-off.** An opponent is never allowed inside 2 m of the throw-in
spot: the award pushes anyone inside out to 2.35 m and the restart tick holds the
ring before and after movement, removing inward radial speed and clamping any
target aimed inside, so pressing shape cannot drag a defender onto the taker.
Opponents already outside the ring are never pulled in. The hold ends when the
throw is taken. Proved by `C-PHASE-16` in
[Match phase constraints](match-phase-constraints).

**Goal-kick penalty-area hold.** From the award until the kick, every opponent
stands outside the kicking side's penalty area (Law 16). The award moves anyone
inside straight out to the 18-yard line at his own width, and the restart tick
holds that line before and after movement: inward x-speed is stripped at the
edge, a target that would take him inside is clamped to the line at his own
width, and an opponent already outside is never pulled in. Team-mates of the
taker may stay inside, there is no goal-line exception, and the hold ends when
the kick is taken. Proved by `C-PHASE-34` in [Match phase constraints](match-phase-constraints).

**Teammate standoff.** During a throw-in, goal kick, corner or free kick hold,
every non-taker teammate of the restart side must stay at least 3.0 m from the
restart spot (the ball spot used for the restart). The mechanism mirrors the
opponent holds: the award pushes anyone inside 3.35 m straight out to 3.35 m
(3.0 m plus the 0.35 m margin), the restart tick holds that ring before and
after movement, a target that would take a teammate inside is clamped, and a
teammate already outside is never pulled in — the standoff is a floor, not a
target. Distance is centre-to-centre Euclidean metres from `restart.pos` with no
radius expansion. On a goal kick teammates may stay inside the penalty area, but
not on the keeper or the ball. The named taker is exempt, and the four corner
box runners are exempt while they occupy their set spots. The hold ends when the
ball is in play. Proved by `C-PHASE-35` in [Match phase constraints](match-phase-constraints).

Once the kick goes live the box hold is over, as IFAB says. If the keeper then
has the ball at his feet inside his own area, the separate two-second protected
distribution window applies ([Open play](open-play#goalkeeping)); that contest
protection is what stops an opponent looting the ball at the restart, not an
extended box hold.

**The corner.** The side's set-piece routine decides the kick.

- **Short:** a ground pass to the nearest teammate about 6 m infield of the
  flag. If nobody is there, the far-post cross is played instead.
- **Near post:** a lofted cross to the post nearer that flag, aimed 5.5 m from
  the centre of the goal toward the flag with up to 1.5 m of scatter, on the
  six-yard line.
- **Far post:** the same cross toward the other flag. Far post is the default.

**The corner box.** While the corner is waited, up to four teammates from the
box roles — striker, centre-backs, attacking midfielder, wingers and defensive
midfielders — are sent to four spots in the six-yard box: 4.2 m and 2.6 m off
the goal line, 5.4 m and 1.7 m off the centre. The four of those roles nearest
the goal mouth take them, nearest first. They run; they are not placed. Nobody
else is moved.

**The free kick.** An indirect free kick (an offside, or a penalty the taker has
played twice) is never a shot by the taker: he crosses or plays it short. Any
other free kick uses the side's routine, and no manager counts as direct. Within
27 m of goal, with the taker's view of the goal above 0.16, a direct routine
shoots 45 times in 100 and a worked routine 15 in 100. Otherwise, within 45 m and
more than 12 m off the centre of the width, it is a lofted cross to a spot 8 m in
front of goal. Otherwise it is a short pass to the best open teammate within
34 m, or the taker keeps the ball.\
The goal kick stays short or long on the possession rule already written.

## A penalty at the end of a period

The period limit is a floor, not a wall ([Match](match),
[DR-20261201-08](dr-20261201-08)). A penalty awarded in a period is taken before
the whistle, even if its 3.6 s set-up runs past the limit; the clock reads
`45:00 +…` / `90:00 +…` and the added-time board is unchanged. At the end of the
second extra period the kick is taken before kicks from the mark.

**End-of-period completion.** After the kick is taken it is complete at the
first of: the ball stops moving, the ball goes out of play, or any player other
than the defending goalkeeper plays it (the taker included). There is **no
rebound follow-up** — a parry an attacker then touches ends the period with no
goal from that touch. A goal scored directly from the kick (via post, bar or
keeper included) counts, then the whistle, with **no kick-off**. Mid-game
penalties keep their live rebound play ([Open play](open-play)).

**Double touch.** The taker may not play the ball twice before another player
has touched it; the touch is an indirect free kick to the defence and no goal
comes from it. At the end of a period this also ends the kick.

**No retakes.** Encroachment and keeper-movement retakes are not modelled — an
explicit simplification. Only penalties extend a period; every other pending
restart still ends it. Proved by [Match clock constraints](match-clock-constraints).

An offside free kick is **indirect**: the taker never shoots from it, only
passes or crosses ([DR-20261201-03](dr-20261201-03), [Open play](open-play)). A
direct goal kick, throw-in or corner that a teammate receives cannot be offside.

## Judgement (hold until set)

After the base delay, the taker may **hold** in 0.3s steps until his side looks set or patience runs out.

- **Picture:** among outfield teammates within 42m of the restart, share whose error to target ≤ 8.5m and speed ≤ 3 m/s.
- **Ready needed:** `0.45 + read*0.35` where `read` mixes PAS/OVR and home factor.
- **One wait per kind:** the wait is the kind's own and nothing else shortens it — kick-off 1.6 s, throw-in 1.5 s, goal kick 2.4 s, corner 3.2 s, free kick 2.8 s, penalty 3.6 s. A foul and an offside free kick both wait 2.8 s.
- **Hold:** after the wait the taker may still hold, up to 4.5 s, in the same 0.3 s steps. Kick-off and penalty never hold. A throw-in keeps 0.35 of that extra hold, a goal kick 0.7, a corner 1.2 and a free kick the full hold. From the 70th minute a leading side multiplies the hold by `1.6 + 0.9 × time-wasting` (none stays 1.6, full time-wasting reaches 2.5), a side behind multiplies by 0.5, and a level score changes nothing. No hold runs past the time left in the period.
- **Deliberate late hold:** from the 70th minute, when the taking side is leading and its `time_wasting` is above 0.25, it ignores the early set-picture and stalled-picture exits until `wait >= patience × time_wasting` ([DR-20261215-04](dr-20261215-04)). The floor stays inside patience, the 4.5 s cap and the time left in the period; with shipped dugout values goal kicks, free kicks and corners hold to roughly 2.5–2.7 s while throw-ins stay shorter.
- **Added-time credit:** a held throw-in, goal kick, corner or free kick that reaches 2.4 s before the half's board is posted earns one `significant_restart` credit and a referee-watch commentary cue ([Added time](added-time), [DR-20261215-04](dr-20261215-04)). A stoppage that already credited through a card, injury or substitution adds nothing, and a kick-off, penalty, post-board or extra-time hold earns none.
- If the picture stops improving for ≥1.2s, the taker proceeds early — except while the deliberate late hold is below its floor.

Proven by `tests/test_match_laws.gd` and by `C-PHASE-22`–`C-PHASE-26` in
[Match phase constraints](match-phase-constraints).
