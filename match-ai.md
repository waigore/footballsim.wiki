# Match AI

The fatigue the dugout reads is one carried condition; its law and drain are on [Match](match#stamina) ([Stamina constraints](stamina-constraints)). The slow fatigue poll reads the side's average stamina, scores a body taken off by `1 − stamina` and a bench candidate by `stamina × 100 − 0.05 × distance`, so a fresher body is preferred.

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
- Update cadence in open play: shape ~0.11s; marks ~0.45s; carrier decide with cooldown ~0.3–0.55s (+ pressure).
- On restart: shapes refresh ~0.15s; taker driven by engine judgement.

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
| Goal for / against | goal event | Conceding side raises urgency; scoring side may drop off |
| Red card | card event | Ten men go deeper and more defensive; opponents push |
| Opponent change | tactics event | Mirror or counter-press |
| Fatigue | slow poll after 55' | Leading/level sides slow tempo and press |
| Chasing | slow poll after 70' | Push mentality, line and press; sometimes change shape |
| Half-time | interval | Tactics change and free-window changes from the bench |
| Extra-time break | `et_break` after 90 or after the first extra period | Tactics and free-window changes, with no stoppage spent |
| Injury | injury event | Forced change from the bench |

- A side may change tactics at most **three** times a match (`TACTICS_CAP`), with at least seven minutes between changes and nothing inside the first fifteen. How much longer than seven minutes is the manager's own `patience`: the league's neutral value sits on the floor and a patient hand waits up to about ten ([DR-20261126-23](dr-20261126-23)). Weighted urgency × profile reactivity/stubbornness is calibrated so a normal match lands on **2–3 changes per side** (see [DR-20261122-05](dr-20261122-05)).
- Decisions are cheap algorithmic rolls with light randomness; nothing runs per tick. Stoppages, goals, cards, injuries and half-time are event hooks, and a 120-second poll covers fatigue and momentum.
- Substitutions are a separate budget ([Substitutions](substitutions)); they never count against the tactics cap. The manager reads the match's own named bench, changes and stoppages, including whatever extra time grants.
- The manager's choice is always applied to the live board; MatchAI picks it up on its next shape or on-ball read.

## Style knobs (live tactics)

The old baked `style` block is the **kickoff default**; the live board is the source of truth during play. See [Live tactics](tactics) for the full field list.

| Key | Used for |
|-----|----------|
| `press` / `press_trigger` | Defensive pressing height and how far the press travels |
| `line` | Defensive line height |
| `width` | Attacking lateral stretch |
| `possession` | Shape bias; GK / goal-kick short vs long |
| `directness` | Forward pass bias vs retain/dribble |
| `tempo` | Pass pace (ball circulation) |
| `crossing` | Cross preference and cross accuracy |
| `aggression` | How hard the side goes into a challenge (wins and fouls) |
| `roles` | Role duty push (attack higher, defend deeper) |
| `marking` | Man-marking radius (zonal 26m / man 30m), read off the defending side ([DR-20261127-01](dr-20261127-01)) |
| `time_wasting` | How long a leading side holds dead balls |

The keeper's `KICKING` rating is not a team lever — it is the man's own boot,
read into the goal kick and the punt from his hands ([Open play](open-play)):
how far the ball carries and how truly it lands, neutral at the league's mean
keeper ([DR-20261126-25](dr-20261126-25)).

## On-ball policy (summary)

1. Consider shoot (angle, distance, block, SHO, pressure); clear chances and high shoot scores fire.
2. Rare long shots from space (high SHO).
3. Rank pass options (lane risk, openness, progression, directness); through balls and crosses when geometry fits; skip many offside receivers.
4. Else dribble / clear when deep or under pressure.

After kick-off, `kickoff_lock = 1.2` suppresses normal decisions briefly.
