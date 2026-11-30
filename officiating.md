# Officiating

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | match official |
| **Status** | live |
| **Code** | `scripts/sim/match_engine_core.gd` (`Official`), `match_engine_presentation.gd` (`_update_referee`) |

## The official

One named referee per fixture: `TeamData.REFEREE` (M. Oliver), surfaced in the broadcast meta panel and on the pitch. He is **presentation only** — every decision is made by the laws modules, and the official adds no bias to duels, cards or goals.

## Movement

The referee runs the diagonal of a real assistant's route:

- He holds roughly **12 m behind the ball** and **6.5 m to the far side** of the pitch, so he is never standing in the passing lane.
- Jog cap **7.6 m/s**, sprint cap **8.8 m/s** when more than 20 m away; acceleration **11 m/s²**.
- When play stops he closes on the spot for **1.8 s**, then returns to the diagonal.
- He is confined **3 m inside** the touchlines and goal lines.
- Goal-clip packs store his position every frame, and playback places him from
  the pack, so a report clip shows the same official the match did instead of a
  viewer-side guess. See [Season · Goal clips](season).

## Whistle cues

`foul`, `card`, `offside`, `handball`, `penalty`, `penalty_taken`, `injury`, `kickoff`, `half_time`, `full_time`.

On a cue the whistle flag runs for **0.8 s**: a rising ring at his feet and a raised arm in the broadcast view. Stoppages that name a player (fouls, cards, offsides, handballs, injuries) also pull him to that player's position.
