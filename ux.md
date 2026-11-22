# UX

Screens, flows, and control behavior source of truth (P1/P5 presentation & agency).

UX describes **how the player reaches and perceives** change. Outcomes live in [Simulation rules](simulation-rules). Cite rules; do not invent sim results here.

Established by [DR-20261122-01](dr-20261122-01).

## Screen map

| Screen | Page | Purpose |
|--------|------|---------|
| Match viewer | [ux/match-screen](ux/match-screen) | Watch the simulated match as a broadcast |

_(add `ux/<screen>` and link here)_

## Primary flows

_(none yet — add `ux/flows/<name>` and link here)_

| Flow | Page | Screens |
|------|------|---------|
| — | — | — |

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
