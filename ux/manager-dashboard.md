# UX — Manager dashboard

| Field | Value |
|-------|-------|
| **Purpose** | One manager, followed by the person: his current club or none, the board his side carries, the temperament that runs the dugout, and his career and spells |
| **Entry** | The manager chip under a club page's header; a Jobs hub row that names a manager; crumb trail back to the club |
| **Exits** | `‹ BACK`/`Esc` → the previous page; a club chip → that club page; `✕` |
| **Top bar** | `‹ BACK`, `✕` and the global search field, centred and clear of the doors ([UX §Global search](ux#global-search)) |
| **Rules** | [Managerial jobs](manager-jobs), [Match AI](match-ai), [DR-20261203-06](dr-20261203-06), [DR-20261203-07](dr-20261203-07), [DR-20261217-05](dr-20261217-05) |

## Regions

| Region | Contents |
|--------|----------|
| Header | The manager's name; eyebrow reads `CLUB · DIVISION` while seated, `UNEMPLOYED` or `RETIRED` otherwise; subtitle `ASSOCIATION · AGE <n>` |
| Seat chip | The club he is seated at beside a read-only live band chip (`SECURE`, `SCRUTINY`, `UNDER PRESSURE`, `ON THE BRINK`, tinted `live` / `soft` / `gold` / `danger`), or the status word alone for a free or retired man |
| Identity | `STATUS`, `ASSOCIATION`, `CLUB`, `DIVISION`, `PREFERRED` and `TODAY` while seated, `BOARD` (the seat's patience as a percentage, [DR-20261203-07](dr-20261203-07)), `SEAT` (`SECURE` / `SCRUTINY` / `UNDER PRESSURE` / `ON THE BRINK`), `TABLE` (`<POS> (TGT <TGT>)`, or `— (TGT <TGT>)` before match 1), `MENTALITY` |
| Temperament | Five bars, `REACTIVE`, `STUBBORN`, `RISK`, `PATIENCE`, `SUB STYLE`, on the same 0–100 scale the player page uses, then his one-line trait in the note under them |
| Preferred levers | The levers his own profile lists, in caps and dot-separated — what he reaches for when he changes the game |
| Career | `SEASONS`, `GAMES`, `WON`, `DRAWN`, `LOST`, goals for and against, `POINTS`, `PPG`, league-season `PACE`, `TROPHIES` |
| Spells | One row per club spell: club, dates, role (`PERMANENT` / `CARETAKER`), games, W/D/L, points, trophies; newest first |
| Honours | One note naming each competition and the count, when he has won any |

## Actions

- The club chip walks to the club page; the competition chip walks to its hub.
- The page follows the person: after a move it still opens for that manager with
  his new club.
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| Seated | Eyebrow `CLUB · DIVISION`; `PREFERRED` and `TODAY` both present; `BOARD <n>%`, `SEAT <BAND>` and `TABLE <POS> (TGT <TGT>)`; live band chip beside the club chip. Early-season (<6 league games) and the 28-day honeymoon read `SECURE` |
| Unseated / snapshot | Unemployed, retired and snapshot-fallback pages omit the band chip, `SEAT` and `TABLE` |
| Unemployed | Eyebrow `UNEMPLOYED`; the persona's own `PREFERRED` and no `TODAY` |
| Retired | Eyebrow `RETIRED`; career and spells stay read-only |
| No career yet | The career block reads zero games rather than inventing a record |
| Snapshot club (no save) | The page falls back to the club's seeded profile: identity, persona and board, with career and spell blocks absent rather than zero |

## Platform notes

- The bars come from the manager's own row, so a phone and a desktop draw the
  same five.
- The spell table scrolls horizontally when narrow rather than dropping columns.
- A `BOARD` percentage and a `PATIENCE` bar are two separate readings on purpose
  — one is the club's tolerance, one is the coach's temperament.
