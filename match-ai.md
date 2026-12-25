# Match AI

The fatigue the dugout reads is one carried condition; its law and drain are on [Match](match#stamina) ([Stamina constraints](stamina-constraints)). The slow fatigue poll reads the side's average stamina. Who comes off is the highest need — `1 − stamina`, plus 0.22 for a defender while chasing past 65 minutes, plus 0.06 when booked — and a side under 0.10 need makes no tired-legs change ([C-SUB-11](substitutions-constraints)). Who comes on uses the same condition-adjusted overall the starting XI uses — `overall − (1 − condition) × 30`, with a heavy penalty below 0.40 — so quality and freshness both count ([Substitutions](substitutions), [C-SUB-08](substitutions-constraints)). Ordinary changes wait until 2700 s and at least 200 s after the side's last substitution stoppage ([C-SUB-12](substitutions-constraints)); one visit can make up to three changes, each follow-on needs 0.24 or more and ordinary changes keep one change in reserve before 80 minutes ([C-SUB-14](substitutions-constraints)).

Non-player systems on the pitch and in the dugout: the team brain (`MatchAI`) and the club manager (`MatchManager`). Outcomes and Laws remain in [Simulation rules](simulation-rules) — especially [Open play](open-play), [Restarts](restarts) and [Live tactics](tactics).

## Design intent

Agents play the match without player control. The viewer watches; agency is elsewhere (god-actions / UX), not on-pitch puppeteering. Each side is run by its **real named manager** with an identity profile (reactive, stubborn, risk, patience, sub style, preferred levers), so fixtures feel club- and manager-specific rather than static.

The profile is a reading, not a hidden model: the encyclopedia's
[manager dashboard](ux/manager-dashboard) prints the same five temperament bars,
the preferred levers, the one-line trait and the board a side opens with, read
from `ManagerData.profile` and `Tactics.from_team` ([DR-20261127-09](dr-20261127-09)).
A club with no authored temperament (every league outside the Premier League
snapshot) says so on the page instead of drawing five flat 50s.

## Architecture / determinism

- `MatchAI` is constructed by `MatchEngine`; all reads/writes go through the engine (`e`).
- `MatchManager` sits beside it and owns each side's [live tactics](tactics) board, tactics counter and substitution budget. MatchAI reads the engine's cached live style (`e.style_of(t)`), never the static club data.
- Uses the engine RNG only — no private entropy. Manager rolls draw from the same stream, so a seed reproduces every decision.
- Geometry helpers: `PitchQueries` (reach time, offside line, lane risk, space).
- Update cadence in open play: shape ~0.11s; marks ~0.45s; carrier decide with the calibrated cooldown below.
- On restart: shapes refresh ~0.15s; taker driven by engine judgement.

**Carrier decide cadence.** `MatchAIPlanning.decide_cadence(tempo, pressure,
deep_attack)` is the wait between a carrier's decisions: base `0.15 s` deep
attack × `2.08`, and `0.68 s` open play × `12.0`, ×
`clamp(1 + (0.5 − tempo) × 0.9, 0.55, 1.60)` from the live tempo knob, ×
`1 − 0.18 × pressure`, floored at `0.15 s`, plus `0–0.12 s` jitter. At neutral
tempo `0.5` that is `0.31 s` deep and `8.16 s` open; club tempo `0.54–0.62`
puts the open base at `7.3–7.9 s`, before pressure compression. The same
cooldown starts when a player claims the ball, so a one-touch chain cannot
decide instantly on receipt. A pass
must beat the dribble score by `1.60` in the middle and defensive thirds; the
final third and cross/through balls keep the pre-tuning bar. Two narrow
pressure exceptions apply: a claim at `pressure ≥ 0.70` caps the first wait at
`0.35 s` (and a waiting carrier under `pressure ≥ 0.70` may decide after
`0.35 s` since claiming), and `pressure ≥ 0.80` in the middle or defensive
thirds drops the pass margin to `0`. Unpressed play keeps the same law; an
intent-driven goal re-enactment keeps the pre-calibration `2.08` open scale so
its clip still reaches the delivery deadline. The
longer build-up hold is matched by the carrier's dribble run (target distance
`max(9 m, top speed × remaining hold × 0.70)`) and by proactive runner commits
that wait until the carrier's next decision, including the pressure receipt
rescue, is within `1.6 s`. The cadence, dribble and pass bar
together land the combined pass-volume envelope — typical `700–900`, 1000+
rarer than 3 in 40 ([Pass volume constraints](pass-volume-constraints),
[DR-20261215-02](dr-20261215-02), [DR-20261219-07](dr-20261219-07),
[DR-20261220-04](dr-20261220-04)).

## One ball path per shape pass

The ball does not move inside a shape pass, so every "who reaches it first"
question in the pass is a question about **one** predicted path
([DR-20261125-11](dr-20261125-11)):

- `PitchQueries.ball_trajectory()` walks the ball forward over its 3.6 s horizon
  once and returns the samples with their times.
- `reach_time_on` / `intercept_on` read that shared walk, so the presser, the
  second man and the emergency third man all ask it without re-walking it.
- The defensive line is read once per side and handed to that side's backs. It
  is **not** cached across ticks: bodies move between passes, so a per-tick
  cache would hold a line the pitch no longer has.

This changes no decision — the same reads answer the same way — it only stops
computing the same path 22 times per pass. A seed still reproduces its match
exactly.

## Manager agency

| Trigger | Source | Typical response |
|---------|--------|------------------|
| Goal for | goal event | Drop off only when now leading or level; late lead may waste time |
| Goal against | goal event | Raise urgency when trailing or level; no panic while still leading by two or more |
| Red against / for | red card event | Ten men go deeper (`5-3-2`); opponents push. Early reds bypass the 15' lockout |
| Opponent change | one-hop `react_to` | Aggressive risk raises press and line together; cautious risk drops both |
| Fatigue | 120 s poll after 55', margin ≥ 0, avg stamina < 0.62 | Ease press and tempo |
| Chasing | 120 s poll after 70', margin < 0 | Push mentality, press and line; shape gamble when risk fits |
| Half-time / `et_break` | interval / extra-time break | Leading consolidates; trailing or level pushes |
| Injury | injury event | Forced change through the same condition-adjusted bench pick; an injured keeper is covered without a window |

- A side may change tactics at most **three** times a match (`TACTICS_CAP`), with at least seven minutes between changes and nothing inside the first fifteen **except** `red_against`. How much longer than seven minutes is the manager's own `patience`: the league's neutral value sits on the floor and a patient hand waits up to about ten ([DR-20261126-23](dr-20261126-23)). Shipped managers span Patience `0.40–0.66` (7 to about 10 minutes), while custom managers may set Patience up to `1.00` (about 17 minutes). `MatchCadence.tactics_gap` is the single source: at `0.52` or below the wait is 7 minutes (420 s), then it rises linearly to `1024.8 s` (about 17.08 minutes) at `1.00`. Weighted urgency × profile reactivity/stubbornness is calibrated so a normal match lands on **2–3 changes per side** (see [DR-20261122-05](dr-20261122-05)).
- Decisions are cheap algorithmic rolls with light randomness; nothing runs per tick. Stoppages, goals, **red** cards, injuries and breaks are event hooks. The 120-second poll reads only **clock, score margin and active outfielder average stamina** — never momentum ([DR-20261214-01](dr-20261214-01)). Yellow cards never move the tactics board. A clamped no-op never spends a change.
- All eight preferred levers (`mentality`, `press`, `line`, `formation`, `width`, `tempo`, `set_piece`, `time_wasting`) amplify matching triggers; time-wasting stays on protecting calls when late and leading.
- Substitutions are a separate budget ([Substitutions](substitutions)); they never count against the tactics cap. The manager reads the match's own named bench, changes and stoppages, including whatever extra time grants. At a stoppage or break it plans zero to three changes that share one window, with each follow-on rolling on the capped scale above the 0.24 need floor; before 4800 s ordinary changes leave one change for injuries and keeper cover.
- The manager's choice is always applied to the live board; MatchAI picks it up on its next shape or on-board read. Named invariants: [Dugout constraints](dugout-constraints).

### Defending levers

The two defending instructions are manager levers like any other, and they
spend the same three-change budget ([Live tactics](tactics)):

| Trigger | `press_trigger` | `marking` |
|---------|-----------------|-----------|
| Chasing | `high` | `zonal` |
| Trailing late | `high` | stays as it is |
| Numerical advantage (`red_for`) | `high` | `man` |
| Protecting a lead (`goal_for`, half-time with a lead) | `standard` | `man` |
| Opponent change | `high` when risk is high | `man` when risk is above neutral |
| Fatigue | `standard` | `zonal` |
| Down to ten (`red_against`) | `standard` | `man` |

Only the two defending levers (`press_trigger` and `marking`) gate the
aggressive defending values: a side may switch up to `high` press trigger or
`man` marking only when that lever is listed in its profile, while an unlisted
defending lever stays away from those aggressive calls. Returning to the
neutral `standard` / `zonal` board is always allowed (whether or not the lever
is listed) so a manager can unwind an aggressive setup. The kickoff board comes
from club identity: high-pressing clubs open on `high`, high-aggression
tight-marking clubs on `man`, and everyone else on `standard` / `zonal` unless
the club or manager names a preference. The live HUD carries both boards and
the newest-first call feed in the non-blocking **DUGOUT** window
([Live tactics](tactics)).

## Defending shape

The block holds a flat line; one man presses; one screens goal-side; the box is
the only place it collapses ([DR-20261203-12](dr-20261203-12)). Depths are
metres from the side's own goal line.

**Line depth.** The back four holds `8 + 34 × line` metres, clamped to 2–45 m:

| `line` | 0 | 0.25 | 0.5 | 0.75 | 1 |
|--------|---|------|-----|------|---|
| held depth | 8 m | 16.5 m | 25 m | 33.5 m | 42 m |

**Mild ball follow, never ahead of the ball.** Add
`clamp(0.15 × (ball depth − 52.5), −6, +6)` m, then `held = min(held,
ball depth − 4)` and clamp to 2–45. Outside that goal-side floor the ball moves
the line at most 6 m; once the ball is within 4 m of the line the block steps
back as a unit to stay 4 m goal-side.

**One line, not a wedge.** Each back holds `held + clamp(0.30 × (his base x −
the line's mean base x) × 105, −2.4, +2.4)` m, so full-backs sit about 2.7 m
higher than centre-backs and the whole line stays inside a 6 m depth band.

**A block, not a parade.** Out of possession the whole unit anchors off `held`
([DR-20261205-01](dr-20261205-01)):

- **Formation lines.** The outfield splits into back, midfield and front lines
  by the gaps in kickoff base x, so all twelve catalogue formations anchor the
  same way. The back line holds `held`; midfield sits `held + 13–16.5 m` and the
  front line a further `14–18 m`, scaled by how deep the ball is (a parked
  low block stays reachable without packing the shooting corridor shut).
- **Lateral pendulum.** The block centroid shifts toward the ball's side
  (`0.55` coupling) and its width compresses to about `0.82` of the base span,
  so the ball-side flank seals while the weak side tucks in (`0.18` narrower).
- **Natural curve.** The ball-side flank steps about `1.5 m` higher and the weak
  side drops `2 m`, giving the line a small banana rather than a ruler. `roles`
  is still not read on the back line.
- **3-back wing-backs** (`3-5-2`, `3-4-3`, `3-4-2-1`, `3-4-1-2`) join the
  midfield line outside the defensive third and drop into a five in the low
  block (`C-SHAPE-04` stays at ±3 m for a four).

**Presser stickiness.** The committed presser keeps the job for at least a
short hold and gives it up only when another body can clearly reach the ball
sooner, so the press no longer flickers between two men tick to tick. When the
ball changes carrier (a completed pass), the hold is waived and pressure
transfers to the nearest defender on the new owner within a beat, so an A↔B
recycle cannot wait out a trailing presser.

**Press is one number: travel.** `travel = 5 + 13 × press` m (5–18 m), +4 m
when `press_trigger` is `high`. A body may press only when the ball is within
`travel + 2` m of where he stands and he can reach it inside 9 s. A fatigued
body (`stamina < 0.45`) loses press priority so fresher legs lead.

**Dynamic press budget.** Outside the defending penalty area the number of
bodies sent to press tracks the live `press` style, the `press_trigger` and the
zone ([DR-20261205-05](dr-20261205-05)):

- Low press (`press < 0.35`, non-high trigger): **one** presser.
- Medium press (`0.35–0.65`) presses one normally, rising to **two** on an
  in-play press cue (wide ball, or a side already chaining passes).
- High press (`press > 0.65` or `high` trigger): **two** pressers away from the
  own third, back to one inside it to protect the back line.

A hard anti-swarm cap holds at **two** outside the box; a third never joins. A
centre-back may press only when the ball is in the defensive third (35 m). If
nobody is eligible the block waits. Inside the box the block collapses; outside
it never does.

The **tactical `press_trigger`** (`standard` / `high`) is a separate board
setting, not this in-play cue. `high` adds 4 m of press travel, buys the second
presser away from the own third and enables cover shading in the opponent's
build-up third; `standard` matches an absent value ([Live tactics](tactics),
[Marking constraints](marking-constraints)). The wide-ball or passing-chain cue
above is the **in-play press cue**.

**Outlet-cutting.** When the budget is two, the second presser cuts the primary
short outlet — he stands 2–5 m between carrier and the nearest teammate, ready
to become the first presser the instant the pass is forced.

**Cover.** The cover is the nearest eligible non-centre-back other than the
pressers. He stands on the ball-to-own-goal line 8 m goal-side of the ball
(2–12 m band), never at the carrier's feet, and never more than 2 m behind the
held line. In a high press or the opponent's build-up third he may instead
shade the nearest open lateral outlet, still at least 2 m off the carrier
(`C-SHAPE-03`).

**Marking inside the line.** Outside the box a marked back is clamped to
`held ± 3` m; if his man leaves that band the mark passes to the nearest holder
or midfielder and the back holds. Inside the box he marks goal-side without the
clamp. The 26/30 m band is unchanged ([DR-20261127-01](dr-20261127-01)).

The shape facts are `C-SHAPE-01..05` ([Match shape constraints](match-shape-constraints)).
The shared movement facts — formation-line clustering, the run budget, the
rest-defence floor and onside run commits — are `C-MOVE-01..04`, with the
windowed width, stagger and run-economy bands proved by the frozen hills
evaluator ([Match movement constraints](match-movement-constraints),
[DR-20261205-01](dr-20261205-01)).

## Attacking movement

In possession the rest shape stretches with `width` and the carrier commits
typed off-ball runs that a pass then picks out
([DR-20261205-01](dr-20261205-01)).

- **Rest-defence shelf.** Backs and holding midfielders stay `10–18 m` behind an
  attacking-third ball, so at least the floor of bodies sits behind play and the
  team can survive a turnover.
- **Typed runs.** Non-rest-defence attackers commit one of four kinds:
  - `behind` — a forward attacks space in behind the opponent line, aiming just
    onside of it;
  - `check` — a `CAM`/`CM` drops `5–8 m` into the pocket between the opponent
    defence and midfield;
  - `overlap` — a wide back surges past a wide carrier;
  - `box_crash` — up to a forward or `CAM` attacks the box when the ball is wide
    in the final third.
- **Lifecycle.** A run lasts `1.8–3.2 s`, cancels the moment the ball changes
  hands, the runner arrives, or the line drops past his target, and then rests
  on a `~3.5 s` cooldown so a body does not sprint non-stop. At most **three**
  proactive runners are live at once, one of each kind, and every commit is
  onside (`C-MOVE-02`, `C-MOVE-04`). A commit waits until the carrier's next
  decision, including the `0.35 s` pressure receipt rescue, is within `1.6 s`,
  so a longer build-up hold still ends with a pass to the runner.
- **Carrier dribble run.** A carrier keeping the ball sets his run target from
  the remaining decision hold: `max(9 m, top speed × remaining hold × 0.70)`.
  The ball keeps moving through a long open-play hold instead of stalling at a
  fixed 9 m target, while deep-attack holds stay short ([DR-20261220-04](dr-20261220-04)).
- **On-ball link.** `_best_pass` rewards an active runner and aims a lead pass
  into his path, onside, so overlapping full-backs and surging midfielders
  actually get fed rather than running decoratively. Pass reception is its own
  `receive` run and is never counted as a proactive run.
- **Support pockets.** A nearby carrier's teammate (10–16 m) moves into an open
  pocket square or slightly behind him, offset away from the nearest defender's
  shadow, so build-up has a triangle rather than a static line.
- **Pressure recycle break.** After two passes under real pressure
  (`pressure ≥ 1.0`), the carrier looks for the most open teammate and breaks
  the sterile recycle instead of bouncing the ball back, weighted by escape
  skill ([DR-20261205-05](dr-20261205-05)).
- **Lever coupling.** `directness` gates the `behind` run; `roles` and the
  rest-defence floor gate eligibility; `width` still sets the attacking span.

## Style knobs (live tactics)

The old baked `style` block is the **kickoff default**; the live board is the source of truth during play. See [Live tactics](tactics) for the full field list.

| Key | Used for |
|-----|----------|
| `press` / `press_trigger` | Defensive pressing height and how far the press travels; the tactical `high` trigger adds 4 m, a second presser away from the own third and outlet shading, separate from the in-play press cue |
| `line` | Defensive line height |
| `width` | Attacking lateral stretch |
| `possession` | Shape bias; GK / goal-kick short vs long |
| `directness` | Forward pass bias vs retain/dribble |
| `tempo` | Pass pace (ball circulation) |
| `crossing` | Cross preference and cross accuracy |
| `aggression` | How hard the side goes into a challenge (wins and fouls) |
| `roles` | Role duty push (attack higher, defend deeper) |
| `marking` | Man-marking radius (zonal 26m / man 30m), read off the defending side; kickoff follows the club's defensive identity and the manager may switch it ([DR-20261127-01](dr-20261127-01), [DR-20261210-04](dr-20261210-04)) |
| `time_wasting` | How long a leading side holds dead balls: from the 70th minute a lead multiplies the hold by `1.6 + 0.9 × time_wasting`, a deficit halves it |

The keeper's `KICKING` rating is not a team lever — it is the man's own boot,
read into the goal kick and the punt from his hands ([Open play](open-play)):
how far the ball carries and how truly it lands, neutral at the league's mean
keeper ([DR-20261126-25](dr-20261126-25)).

## The keeper's hands

The keeper brain never elects a hand claim the law forbids
([DR-20261206-04](dr-20261206-04), [Open play](open-play#goalkeeping)). Outside
his own area he plays the ball with his feet, and on a teammate's deliberate kick
or a throw-in he controls with his feet and then kicks on; he puts no hand on it.
After a legal catch he releases at the short hold, well before the eight-second
limit. The law still awards the real restart for any handle that slips through,
but the AI path is what the viewer sees in ordinary play.

The kick from his hands is short only when the side's possession is above 0.58,
the pressure on him is under 0.9, a 62-in-100 roll passes and a teammate is
within 34 m; otherwise he punts. His dive waits for his reaction time times a
0.75–1.35 draw before it starts; the goal-line save is separate and is not
delayed.

## On-ball policy (summary)

1. Consider shoot (angle, distance, block, SHO, pressure); clear chances and high shoot scores fire.
   The chance is priced with the bodies that can actually reach the lane before
   the ball (`shot_block_share`), so a crowded corridor prices what it
   realises, and a shot that the split priced a miss can never convert at the
   goal line — the priced branch is carried on the ball and honoured there.
2. Rare long shots from space (high SHO).
3. Under pressure after a short chain, break the recycle to the most open teammate.
4. Rank pass options (lane risk, openness, progression, directness); through balls and crosses when geometry fits; skip many offside receivers.
5. Else dribble / clear when deep or under pressure; decision cadence shortens as pressure rises.

In the final third the nearest supports offer at the edge of the box (capped
by the offside line), so carriers always have a bounce and a cutback target.

After kick-off, `kickoff_lock = 1.2` suppresses normal decisions briefly.
