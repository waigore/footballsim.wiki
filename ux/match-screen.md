# UX — Match screen

| Field | Value |
|-------|-------|
| **Purpose** | Watch a full 90-minute match as a broadcast viewer |
| **Entry** | Main menu → **Start Sim** → fixture picker → **KICK OFF** |
| **Exits** | `M`/`MENU` → main menu (match paused); during a season fixture it hands the season back instead and the rest of the match finishes at its fastest and is saved; `T`/`Change teams` → picker; `R` restart; `Esc` → quit confirm |
| **Rules** | [Simulation rules](simulation-rules) · [laws/officiating](laws/officiating) |

## Regions

| Region | Contents |
|--------|----------|
| Top centre | Score, clock (`45:00 +mm:ss` in added time), half, possession bar |
| Top left | `FOOTBALL SIM` wordmark, venue · city, competition, attendance, **referee name**, `CHANGE TEAMS` |
| Left, under the fixture panel | **Manager card** when a manager changes tactics or makes a change |
| Top right | Match stats (shots, on target, xG, corners, fouls) with a **momentum footer** |
| Pitch | Players, ball, movement trail for the pinned player, the named official |
| Bottom strip | Commentary ticker **above** the control buttons: pause, speed, mode, skip, camera, restart, **menu** (touch/compact adds teams, eight) |
| Bottom right | Match-mode status and the hover/track hint |

## Manager feedback

When a manager changes tactics or sends a substitute on, the broadcast shows three things from the same event:

1. **Commentary** — one short line naming the manager and what moved (e.g. "R. Amorim signals a change — higher line, more pressing").
2. **Event log** — a `tactics` or `substitution` entry in the typed log, with the manager, the labels and the window number.
3. **Overlay card** — left side, team colour bar, manager name, minute and up to three change labels (formation/mentality footer). Substitution cards show the players on/off and the change count.

The card is presentational only: it never pauses the match, never blocks the control bar, and fades after ~7 seconds. Tap/click anywhere on it (mouse emulates touch) to dismiss early; there is no hover-only affordance. The card rect is `(24, 140, min(332, vp.x − 48), 70 + 16·lines)`, clear of the fixture panel and the control bar.

## Momentum footer

The match-stats card ends in a momentum reading, painted on desktop and phone
metrics alike ([DR-20261125-02](dr-20261125-02)). The stat rows above it keep
their geometry; the card grows by the footer.

| Part | What it shows |
|------|---------------|
| Rule + `MOMENTUM` | A divider under the last stat row, labelling the footer |
| Track | A two-sided bar with a centre mark; the home side fills leftwards from the centre, the away side rightwards, each by its **own** `0..1` level in its own lightened club colour |
| Reading | `MCI ON TOP` (≥ 0.66), `MCI PRESSING` (≥ 0.28) or `EVEN` — quiet spells and level spells both read `EVEN` |

- The two levels are independent, so the meter is **never** a 100% split: an
  end-to-end spell can fill both halves, and a quiet one fills neither.
- It is paint only — not a door, never over the ticker or the control bar — and
  it changes no decision ([Open play](open-play)).
- A short phone design space drops stat rows; the footer stays, because a
  broadcast reads momentum at a glance.

## Bottom strip rule

The commentary ticker **never** covers a control:

- ticker rect = `(24, vp.y − 126, min(620, vp.x − 48), 52)`
- control bar = `(vp.x/2 − 396, vp.y − 66, 792, 46)` on desktop (seven doors);
  a touch/compact bar carries eight and derives its width from the viewport
- the two are read from `scripts/ui/hud_layout.gd` and a layout test asserts they never intersect, at any supported viewport.

Anything else anchored to the bottom (the "simulating · next chance" chip, the intro card) sits above the ticker, never over it.

## States

| State | Feedback |
|-------|----------|
| Highlights · simulating | pulsing "SIMULATING · NEXT CHANCE" chip; speed button reads `SIM` |
| Highlights · live / replay | status line; replay banner; ticker gains `◀` |
| Paused | `PAUSED` banner and status |
| Menu / quit confirm | The shell covers the paused match; `Esc` asks before quitting |
| Half / full time | centred result card; `R` replays |
| League watch at full time | the same card, kept until the player dismisses it: `SPACE` / a tap returns to the season, and `R` does not restart a fixture already in the ledger ([DR-20261125-03](dr-20261125-03)) |
| Manager acts | commentary line, log entry and the dismissible manager card |

## Platform notes

- All chrome is drawn in the HUD's own canvas and scales with the viewport; the ticker width, control bar and manager card are the only fixed budgets.
- The `MENU` door sits on the bar on every platform (phone bars also carry `TEAMS`); there is no hover-only exit.
- Menu music never plays under the match; leaving the match stops it before the shell reopens.
- No hover-only affordance: every button has a keyboard shortcut printed on it; the manager card is tappable anywhere on its surface.
