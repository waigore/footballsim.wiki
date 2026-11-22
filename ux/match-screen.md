# UX — Match screen

| Field | Value |
|-------|-------|
| **Purpose** | Watch a full 90-minute match as a broadcast viewer |
| **Entry** | Fixture picker → **KICK OFF** |
| **Exits** | `T`/`Change teams` → picker; `R` restart; `Esc` leaves the viewer |
| **Rules** | [Simulation rules](simulation-rules) · [laws/officiating](laws/officiating) |

## Regions

| Region | Contents |
|--------|----------|
| Top centre | Score, clock (`45:00 +mm:ss` in added time), half, possession bar |
| Top left | Venue · city, competition, attendance, **referee name**, `CHANGE TEAMS` |
| Top right | Match stats (shots, on target, xG, corners, fouls) |
| Pitch | Players, ball, movement trail for the pinned player, the named official |
| Bottom strip | Commentary ticker **above** the six control buttons (pause, speed, mode, skip, camera, restart) |
| Bottom right | Match-mode status and the hover/track hint |

## Bottom strip rule

The commentary ticker **never** covers a control:

- ticker rect = `(24, vp.y − 126, min(620, vp.x − 48), 52)`
- control bar = `(vp.x/2 − 339, vp.y − 66, 678, 46)`
- the two are read from `scripts/ui/hud_layout.gd` and a layout test asserts they never intersect, at any supported viewport.

Anything else anchored to the bottom (the "simulating · next chance" chip, the intro card) sits above the ticker, never over it.

## States

| State | Feedback |
|-------|----------|
| Highlights · simulating | pulsing "SIMULATING · NEXT CHANCE" chip; speed button reads `SIM` |
| Highlights · live / replay | status line; replay banner; ticker gains `◀` |
| Paused | `PAUSED` banner and status |
| Half / full time | centred result card; `R` replays |

## Platform notes

- All chrome is drawn in the HUD's own canvas and scales with the viewport; the ticker width and the control bar are the only fixed budgets.
- No hover-only affordance: every button has a keyboard shortcut printed on it.
