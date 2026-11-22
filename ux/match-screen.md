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
| Left, under the fixture panel | **Manager card** when a manager changes tactics or makes a change |
| Top right | Match stats (shots, on target, xG, corners, fouls) |
| Pitch | Players, ball, movement trail for the pinned player, the named official |
| Bottom strip | Commentary ticker **above** the six control buttons (pause, speed, mode, skip, camera, restart) |
| Bottom right | Match-mode status and the hover/track hint |

## Manager feedback

When a manager changes tactics or sends a substitute on, the broadcast shows three things from the same event:

1. **Commentary** — one short line naming the manager and what moved (e.g. "R. Amorim signals a change — higher line, more pressing").
2. **Event log** — a `tactics` or `substitution` entry in the typed log, with the manager, the labels and the window number.
3. **Overlay card** — left side, team colour bar, manager name, minute and up to three change labels (formation/mentality footer). Substitution cards show the players on/off and the change count.

The card is presentational only: it never pauses the match, never blocks the control bar, and fades after ~7 seconds. Tap/click anywhere on it (mouse emulates touch) to dismiss early; there is no hover-only affordance. The card rect is `(24, 140, min(332, vp.x − 48), 70 + 16·lines)`, clear of the fixture panel and the control bar.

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
| Manager acts | commentary line, log entry and the dismissible manager card |

## Platform notes

- All chrome is drawn in the HUD's own canvas and scales with the viewport; the ticker width, control bar and manager card are the only fixed budgets.
- No hover-only affordance: every button has a keyboard shortcut printed on it; the manager card is tappable anywhere on its surface.
