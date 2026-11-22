# Match AI

Non-player team brain (`MatchAI`). Outcomes and Laws remain in [Simulation rules](simulation-rules) — especially [Open play](open-play) and [Restarts](restarts).

## Design intent

Agents play the match without player control. Style knobs baked into club data bias shape and on-ball choices so fixtures feel club-specific. The viewer watches; agency is elsewhere (god-actions / UX), not on-pitch puppeteering.

## Architecture / determinism

- Constructed by `MatchEngine`; all reads/writes go through the engine (`e`).
- Uses the engine RNG only — no private entropy.
- Geometry helpers: `PitchQueries` (reach time, offside line, lane risk, space).
- Update cadence in open play: shape ~0.11s; marks ~0.45s; carrier decide with cooldown ~0.3–0.55s (+ pressure).
- On restart: shapes refresh ~0.15s; taker driven by engine judgement.

## Style knobs (club `style`)

| Key | Used for |
|-----|----------|
| `press` | Defensive pressing height / intensity |
| `line` | Defensive line height |
| `width` | Attacking lateral stretch |
| `possession` | Shape bias; GK / goal-kick short vs long |
| `directness` | Forward pass bias vs retain/dribble |
| `tempo` | Present in data; **not read** by AI paths today |

## On-ball policy (summary)

1. Consider shoot (angle, distance, block, SHO, pressure); clear chances and high shoot scores fire.
2. Rare long shots from space (high SHO).
3. Rank pass options (lane risk, openness, progression, directness); through balls and crosses when geometry fits; skip many offside receivers.
4. Else dribble / clear when deep or under pressure.

After kick-off, `kickoff_lock = 1.2` suppresses normal decisions briefly.
