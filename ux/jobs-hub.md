# UX — Jobs hub

| Field | Value |
|-------|-------|
| **Purpose** | Watch managers move between clubs — vacancies, searches, appointments, retirements — and sack, appoint or block as god, without managing a club |
| **Entry** | The season's left panel → `JOBS`, right beside `TRANSFERS`, when the save runs the job market |
| **Exits** | `BACK` walks the hub's page history and stops at its root; `CONTINUE` advances the shared clock from the hub exactly as from Today's Fixtures |
| **Rules** | [Managerial jobs](manager-jobs), [DR-20261203-06](dr-20261203-06), [DR-20261203-07](dr-20261203-07), [DR-20261217-05](dr-20261217-05) |
| **Status** | playable — sim, save and hub land together |

The job market is a **destination, not a band under Transfers**. A god-player asks
who is out of work, who a club is chasing and who just got sacked; the player
market answers none of them, so the two never share a rail.

There is **no "manage this club"** here: no training, no negotiation, no lineup
chores. Every surface is global to the save, and every god door acts on the whole
world without a club being selected first.

## Screens

| Screen | Contents |
|--------|----------|
| Jobs hub | Eight bands in order: `VACANCIES` (8, each `club · VACANT <days>` with the caretaker's name), `UNDER PRESSURE` (8, seated managers at `ON THE BRINK` then `UNDER PRESSURE` with `<POS> (TGT <TGT>) · <BAND>` tinted `danger` or `gold`, no one-tap `SACK`; empty `NO SEATS UNDER PRESSURE · EVERY BOARD IS CALM`), `SHORTLISTS` (5 per seat over 8 seats, club and top candidate with fit), `RUMOURS` (8, club → manager with state), `MOVES` (12, club ← manager with role and date), `CONTRACTS` (8, seated manager + `EXPIRES <date>`), `UNEMPLOYED` (8, manager + last club and record), `OPEN FEED` (100, the full `job_news` log newest first). An empty band names its state (`NO VACANCIES · EVERY SEAT IS FILLED`) rather than drawing an empty table |
| Job inspector | One episode: a title and `state · reason · date` line, the `TERMS` (club, manager, role, wage, years, compensation or severance), the `SHORTLIST` when a seat is searching (each candidate with `APPOINT` and `BLOCK` / `UNBLOCK`), and a `TIMELINE` of one line per event. A seated club shows `SACK`; a searching club shows `PROMOTE CARETAKER` |
| Appoint picker | The `APPOINT…` sheet from a vacancy: `SHORTLIST` (top candidates with fit), `UNEMPLOYED` (the pool with reputation lines) and `EMPLOYED` (seated managers, each with his club), a filter field that narrows the employed set by name or club, and `APPOINT` on every row. `BACK` returns to the hub with the club and filter restored |
| Manager dashboard | Follows the person by `manager_id`: current club or `UNEMPLOYED` / `RETIRED`, board and preferred shape, temperament, career totals (seasons, games, W/D/L, points, PPG, league pace, trophies) and a spell table, newest first |
| Club page seat | The seated man's chip, or `VACANT · CARETAKER <name>` with a link into the hub |

## Actions

| Action | Where | Effect |
|--------|-------|--------|
| `SACK` | Job inspector (seated) | Empties the seat to a caretaker and opens a search; pays severance through the one cash writer |
| `APPOINT` | Shortlist, rumour or picker row | One-tap doors the candidate in; poaching an employed manager flips his old club to `vacant` + caretaker and pays compensation. A rumour row only offers it while that club is still vacant |
| `APPOINT…` | A vacancy | The picker lists unemployed, shortlist and a filterable employed set; god's appoint bypasses the cash and consent gates |
| `BLOCK` / `UNBLOCK` | A candidate row | Stops that club appointing that manager, or clears the stop; logged in the episode timeline |
| Follow a club | A **club** name only | Long-press raises the Teams of Interest card, unchanged. A manager name does not raise it — the shortlist follows clubs, not people ([UX §Holding a club name](ux#holding-a-club-name)) |

- Every row that names a manager deep-links to the encyclopedia manager page;
  every row that names a club deep-links to the club page.
- God doors are never hover-only: a tap or a key both act, and each confirms its
  outcome in the sheet rather than a toast.

## States

| State | Reading |
|-------|---------|
| No seats under pressure | `NO SEATS UNDER PRESSURE · EVERY BOARD IS CALM`; Scrutiny seats stay on Pulse and Manager pages |
| No shortlists | `NO SHORTLISTS · NO SEAT IS SEARCHING` |
| No moves yet | `NO MOVES YET` |
| No free managers | `NO MANAGER IS OUT OF WORK` |
| Job market off | The `JOBS` rail row is absent, like `CUPS` when no cup runs |

## Platform notes

- The rail is a tenth row; the shared panel already folds to two columns when the
  viewport cannot hold one, so `JOBS` sits under `TRANSFERS` on a phone.
- Touch and mouse/keyboard have parity: the 44-unit tap floor, scroll on both,
  and no critical door behind hover.
- The hub is a reading surface; opening it never blocks `CONTINUE`.
