# UX — CONMEBOL

| Field | Value |
|-------|-------|
| **Purpose** | Follow the three CONMEBOL competitions beside the leagues — the Copa Libertadores, Copa Sudamericana and Recopa: browse the hub, read the 8-group stage board and the brackets, run a draw, watch a South American night, and finish on a continental podium |
| **Entry** | A season's left panel → `CONMEBOL`, when the save runs the CONMEBOL competitions |
| **Exits** | `BACK` walks the CONMEBOL page history and stops at its root; `CONTINUE` advances the shared clock from the hub exactly as from Today's Fixtures |
| **Rules** | [CONMEBOL club competitions](conmebol) |

CONMEBOL is its **own destination**, one rail row away from `EUROPE`, never a tab
inside it. A save that runs both continents shows both rows; each keeps its own
page history, so `BACK` from a Libertadores table returns to the CONMEBOL hub and
never leaks into Europe ([DR-20261204-01](dr-20261204-01)).

## Screens

| Screen | Contents |
|--------|----------|
| CONMEBOL hub | Three competition cards — **Copa Libertadores**, **Copa Sudamericana**, **Recopa Sudamericana** — each showing its current stage (`QUALIFYING F2`, `GROUP STAGE MD 4`, `KNOCKOUT PLAY-OFFS`, `FINAL`), its next matchday date and the count of clubs still in it; `TONIGHT` listing the day's CONMEBOL fixtures on the league hub's [Results grid](ux/league-season#results-grid); the pending-draw door when a draw is settled but not yet shown; `BACK` top-left, `CONTINUE` top-right |
| Qualification | The hub's `QUALIFICATION` chip opens the read-only competition reading: the 2026 statute for Brazil and Argentina, the round each slot enters, the projected field from the BSA and APD tables and the carried entrants, the Recopa pair, and `CONMEBOL OFF` when the save does not run it. `BACK` returns to the CONMEBOL hub ([DR-20261210-01](dr-20261210-01)) |
| Group stage board | **The new reusable 8-group view.** Eight group cards (Groups A–H), each a four-club table `#`, club, `P`, `W`, `D`, `L`, `GD`, `PTS`, with qualification, drop and elimination bands painted: Libertadores groups mark 1–2 `R16`, 3rd `SUD PLAY-OFF`, 4th out; Sudamericana groups mark 1st `R16`, 2nd `KOPO`, 3rd–4th out. Two columns on desktop, one scrolling column on a phone; every group table keeps its column heads readable while the rows scroll, sticking at the clip top until that group ends ([DR-20261209-02](dr-20261209-02)) |
| Qualifying | The competition's path as columns of ties, round by round (`F1`, `F2`, `F3`), both clubs by full name and the aggregate. A loser carries a drop badge naming where it went — `↓ SUD GS` — and a club that dropped in carries `← LIB F3` or `← LIB GS` |
| Bracket | R16 through the final as a bracket; every tie carries both legs, the aggregate, and any extra time or shootout; a `WATCH` chip on an unplayed tie, a `▶` on a played one opening its report; the neutral final shows its venue and no home edge |
| Draw | The ceremony: pots on their own rail, one club revealed at a time, the fixture list filling in beside it; `SKIP` settles the whole draw at once and lands on the same competition. A settled draw is not redrawn |
| Entrants | The field as a list of rounds, each club with its association, its pot band and the place that earned it (`LIB GROUP`, `SUD GROUP`, `CUP WINNER`, `TITLE HOLDER`, `CASCADE FALLBACK`, `STUB SLOT`) |
| Podium | `CONMEBOL HONOURS` as its own block — Libertadores, Sudamericana and Recopa winners and runners-up, the score and any shootout, and the prize money the crown paid. Absent from a save that does not run CONMEBOL |

## Navigation

| From | To |
|------|-----|
| Left panel `CONMEBOL` | CONMEBOL hub |
| Hub → competition card | That competition's stage — qualifying, group board or bracket, whichever it is in |
| Hub → `TONIGHT` row | The report of a played CONMEBOL fixture, or its briefing when `WATCH` is set |
| Group card row → club name | The club's team page |
| Qualifying → drop badge | The competition the club dropped into, at the round it entered |

## Where CONMEBOL meets the domestic pages

| Surface | CONMEBOL reading |
|---------|------------------|
| Today's Fixtures | CONMEBOL fixtures appear under their own competition heading on the day they are due |
| Calendar | A CONMEBOL day carries a `CONMEBOL NIGHT` caption, its fixtures in the day's list, and `LIB` / `SUD` / `REC` filter chips beside the existing competition chips; the domestic cup marks `CDB`, `SCB`, `CAR`, `SCA` stay |
| Teams of interest | A stub club can be followed, watched and removed like any other; every stage draw re-syncs interest in the same step, so a followed club's new tie lands on `WATCH` before Continue can auto-sim it ([DR-20261130-01](dr-20261130-01)) |
| Results roundup | A CONMEBOL night's results group under their competition heading with the same score line, scorers and report door |
| Stats | `GOALS` and `ASSISTS` read each competition's own ledger; nothing sums across competitions |
| Encyclopedia | A hub per CONMEBOL competition — group board, results, scorer chart, fixtures ahead — beside the domestic hubs; every real BRA/ARG club and every stub opens a full page |
| Load sheet | The active-league badge names CONMEBOL the way it names Europe (`BSA+LIB`, `APD+APN+LIB+SUD+REC`) |

## Two continents, two podiums

In a **two-continent** save each hemisphere ends on its own **Cycle Podium**
([Multi-season](multi-season)): it titles the finishing hemisphere
(`SOUTH AMERICA SEASON COMPLETE`) and its door rolls only that hemisphere over,
while Europe keeps playing and the clock stays forward. The CONMEBOL honours sit
inside the South American Cycle Podium's block.

## New League

The `SOUTH AMERICA` region group sits beneath `EUROPE`, with Brazil and Argentina
as nation rows and **`CONMEBOL CLUB COMPETITIONS (2026)`** at the foot of the
block, sub-label `ADDS LIBERTADORES · SUDAMERICANA · RECOPA`. It defaults **on**
when Brazil or Argentina gets a floor, remembers a manual off, and is disabled in
place with `NEEDS A SOUTH AMERICAN NATION` while both nations are off. It is not a
competition in the cascade — a drop has nowhere to go — and it is fully
independent of the `UEFA CLUB COMPETITIONS` toggle, so a mixed save can run
either, both, or neither. A region `ALL` fill switches this control on with the
region's deepest floors ([UX — League season](ux/league-season) §New league).

The wizard's `SEASON START` picker (`EUROPE · JUL 2026` / `SOUTH AMERICA · JAN
2026`) chooses where the shared clock begins, with an auto default and an always-
available override ([Season](season) §Season Start, [UX — League season](ux/league-season)).

## Touch and desktop

Every control takes the same 44-unit tap target the rest of the season takes on a
touch pose, and no CONMEBOL action is hover-only. The group board folds from two
columns to one on a phone, each group card a scroll, and the bracket folds to one
round per screen with the same `BACK` history. Every club name opens its page by
tap and by keyboard.

## Constraints

The screens read the same registries the sim proves: field compositions and fixed
slots are [CONMEBOL access constraints](conmebol-access-constraints); the group
draw and the one-live-entry rule are `C-GEOM-02` in
[Season geometry constraints](season-geometry-constraints).
