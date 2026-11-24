# UX

Screens, flows, and control behavior source of truth (P1/P5 presentation & agency).

UX describes **how the player reaches and perceives** change. Outcomes live in [Simulation rules](simulation-rules). Cite rules; do not invent sim results here.

Established by [DR-20261122-01](dr-20261122-01).

## Screen map

| Screen | Page | Purpose |
|--------|------|---------|
| Main menu | [ux/main-menu](ux/main-menu) | Cold-start entry: Start Sim, Resume, Settings, Quit |
| Settings | [ux/settings](ux/settings) | Menu music volume, persisted in `user://` |
| Fixture picker | (documented on the match page) | Choose the two clubs and kick off; doors to the encyclopedia |
| Match viewer | [ux/match-screen](ux/match-screen) | Watch the simulated match as a broadcast |
| League dashboard | [ux/league-dashboard](ux/league-dashboard) | Table, leaders, clubs, results |
| Team dashboard | [ux/team-dashboard](ux/team-dashboard) | One club: season, tactics, squad, results, sim record |
| Player dashboard | [ux/player-dashboard](ux/player-dashboard) | One player: attributes, season, career, sim line |
| League season | [ux/league-season](ux/league-season) | New/Load League, hub planner, table, calendar, reports, podium |

_(add `ux/<screen>` and link here)_

## Primary flows

_(none yet — add `ux/flows/<name>` and link here)_

| Flow | Page | Screens |
|------|------|---------|
| Cold start → match | this page | menu → Start Sim → fixture picker → KICK OFF → match |
| Back out | this page | match → `M`/`MENU` → menu; `Esc` → quit confirm |
| Music level | [ux/settings](ux/settings) | menu → settings → back |
| Browse the encyclopedia | this page | picker or match → league / club / player → back stack |
| Play a league season | [ux/league-season](ux/league-season) | menu → New League → wizard → hub → Continue/report → podium |

**Cold-start flow.** Launch opens the [main menu](ux/main-menu), not the fixture
picker. **Start Sim** opens the picker; its **Back** returns to the menu, and
**KICK OFF** closes the menu shell and stops the menu music. **Settings** is the
only audio surface; **Quit** and `Esc` always raise a confirm first. From the
match, the bar's `MENU` door (or `M`) returns to the menu with the match paused
and `RESUME MATCH` waiting; `Esc` on the match raises the same quit confirm.

**Browse flow.** The sheet is a modal surface: opening it pauses the match (or
keeps the fixture picker underneath) and closing restores exactly what was
showing. Forward navigation is a stack with a clickable crumb trail; `BACK`,
`Esc`, `Backspace` and `←` walk it back one page, and closing from the first
page returns to the caller. Every row and chip is a tap target — nothing on the
critical path needs hover.

## Per-screen skeleton

```markdown
# UX — <Screen>

| Field | Value |
|-------|-------|
| **Purpose** | … |
| **Entry** | from … via … |
| **Exits** | … |
| **Rules** | [cite sim page](…) |

## Regions
## Actions (incl. god-actions)
## States (default / empty / busy / error)
## Platform notes
```

## Same-change rule

Player-facing screen or flow changes update the matching UX page with the code. Ambiguity → Design Record, then clarify this tree.
