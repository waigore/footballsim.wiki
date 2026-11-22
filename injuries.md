# Injuries

In-match law. Parent: [Match](match).

| Field | Value |
|-------|-------|
| **Domain** | availability / substitutions |
| **Status** | live |
| **Code** | `scripts/sim/match_engine_rules.gd` (`_tick_injuries`, `_injure`) |

## Causes

| Cause | Rule |
|-------|------|
| Fatigue | One roll every **45 s** of play picks a side with probability **0.6 %**; that side's most fatigued outfield player pulls up with **25 % + 55 % × (1 − stamina)**. |
| Bad challenge | **5 %** of fouls also injure the victim. |

Both feed the same path: tired legs late in the match are the likeliest to break down, so injuries cluster in the second half.

## Consequence

An injured player **never continues**:

1. He is marked `injured`, counted in `stats[team]["injuries"]`, and an `injury` event names him.
2. If the side has a change left **and** the bench has cover for his role, a substitute comes straight on into his slot (same role, formation slot and position). This consumes one of the five changes and does **not** wait for the substitution window.
3. Otherwise he leaves and the side plays a man short for the rest of the match.

The substitute is a fresh body at full stamina; the injured player cannot return.

## Interactions

- Injuries never carry a card: `red` stays false, so no card marker is drawn.
- A side without a keeper is repaired first, as for a sent-off keeper.
- Replay snapshots store the `injured` flag and the injury timer, so a rewind resumes the same injury state.
