# Restarts

Dead-ball set pieces and judgement while `phase == restart`. Parent: [Match](match).

## Kinds and base delay

| Kind | Base delay | Stoppage event? | Notes |
|------|------------|-----------------|-------|
| Kick-off | 1.6s | no | No shape wait; short pass forward; opponents outside centre circle |
| Throw-in | 1.5s | no (routine) | Nearest eligible taker; opponents held 2m |
| Goal kick | 2.4s | no | GK takes; short if style possession > 0.58 else long |
| Corner | 3.2s | no (routine) | Lofted cross; opponents held 9.15m |
| Free kick | 2.8s (foul path may use 2.6) | no (routine; a booked foul credits) | Shoot / cross / short; wall distance |
| Penalty | 3.6s | no | Best SHO/OVR outfield taker; no shape wait; always taken from the penalty mark |

Every penalty — a foul or a handball in the box — is placed on the penalty mark
(`PEN_D` at the defending goal's end, halfway across), never at the point of
contact ([Handball](handball), [DR-20261201-05](dr-20261201-05)). The referee
closes on the mark for the whistle.

## The ball out of play

The restart is locked the moment the ball's point crosses a line, from that line
and the last touch, then the ball coasts up to 3.0 m into the run-off (or stops)
before the spot is taken ([Open play](open-play), [Match phase
constraints](match-phase-constraints), [DR-20261205-02](dr-20261205-02)).

| Exit | Restart | Side | Where it is put down |
|------|---------|------|----------------------|
| Goal line, last touch by the side defending that goal | Corner | The other side | That goal line, at the flag on the half of the width the ball left |
| Goal line, any other last touch, or no touch | Goal kick | The side defending that goal | Middle of that end's six-yard line, 5.5 m out |
| Touchline | Throw-in | The side that did not touch it last | That touchline, at the crossing length, kept between 0.5 m and 104.5 m off the flag |
| Touchline, no touch and one side has the ball | Throw-in | The side without the ball | As above |
| Touchline, no touch and no possession | Throw-in | The away side | As above |

A point past a goal line is a goal-line exit even at a corner flag. Changing
ends moves the corner and goal-kick ends with the sides, while a throw-in stays
on the touchline it crossed. The match clock runs through the coast and the
restart preparation; routine outs do not credit the added-time board
([Added time](added-time)).

**Throw-in stand-off.** An opponent is never allowed inside 2 m of the throw-in
spot: the award pushes anyone inside out to 2.35 m and the restart tick holds the
ring, so pressing shape cannot drag a defender onto the taker. Opponents already
outside the ring are never pulled in. Proved by `C-PHASE-16` in
[Match phase constraints](match-phase-constraints).

**Taker.** The outfield player with the highest `SHO × 1.4 + OVR` — the same
score the shootout's first taker uses (`MatchEngine.penalty_taker_score`). The
tactics board does not choose a penalty taker; the unused penalty routine key is
retired.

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
- **Patience:** up to **4.5s** extra, scaled by restart kind, late-game score margin, and clock remaining. Kick-off and penalty **never** wait.
- If the picture stops improving for ≥1.2s, the taker proceeds early.

Proven by `tests/test_restart_judgement.gd`.
