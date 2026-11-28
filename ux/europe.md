# UX — Europe

| Field | Value |
|-------|-------|
| **Purpose** | Follow the three continental competitions beside the domestic leagues: browse Europe, read its tables, follow the qualifying path and its drops, watch a UEFA night, run a draw, and finish on a continental podium |
| **Entry** | A season's left panel → `EUROPE`, always present; a save that does not run the UEFA club competitions reads a hub that says so |
| **Exits** | `BACK` walks the Europe page history and stops at its root; `CONTINUE` advances the shared clock from the Europe hub exactly as it does from Today's Fixtures |
| **Rules** | [UEFA club competitions](uefa) |

Europe is a **first-class destination, not a filter on the domestic pages**. A
European night belongs on the same clock as a domestic matchday, but the player
who opens Europe is asking a different question — who is in it, who is through,
who dropped — and no domestic surface answers that.

## Screens

| Screen | Contents |
|--------|----------|
| Europe hub | The save's continental state at a glance: one card per competition with its stage (`QUALIFYING Q2`, `LEAGUE PHASE MD 5`, `KNOCKOUT PLAY-OFF`, `FINAL`), its next UEFA night and the count of clubs still in it; `TONIGHT` listing the day's UEFA fixtures with their result, or `OPEN` before kick-off; `BACK` top-left, `CONTINUE` top-right |
| League phase | The competition's own stage page carries the table. `#`, club, `P`, `W`, `D`, `L`, `GF`, `GA`, `GD`, `PTS`, with the top-eight band, the knockout play-off band (9th–16th seeded, 17th–24th unseeded) and the eliminated band (25th–36th) painted per place, and a legend reading that competition's own cut. Every table names its clubs in full ([DR-20261128-13](dr-20261128-13)). A club's fixtures ahead show under the row on tap; every row opens the club's team page |
| Qualifying | The competition's path as columns of ties, round by round, both clubs by full name and the aggregate. A loser carries a **drop badge** naming where it went — `↓ UEL Q3`, `↓ UECL PLAY-OFF` — and a club that dropped into this competition carries `← UCL Q3`. Played ties show both legs and any extra time or shootout; unplayed ones show the draw |
| Bracket | The knockout rounds as a bracket — the play-off round through to the final, and the qualifying rounds beside it — read as one round at a time from the stage rail. Each tie carries both legs with their scores, the aggregate, and any extra time or shootout; a played tie opens its report exactly as a domestic tie does; `BACK` top-left |
| Draw | The ceremony: pots on their own rail, one club revealed at a time with its pot and its new opponent, the fixture list filling in beside it. `SKIP` settles the whole draw at once and lands on the same competition. A draw already shown reads as a settled list with `RUN AGAIN` absent — a settled draw is not redrawn ([UEFA club competitions](uefa) draws) |
| Podium | `CONTINENTAL HONOURS` as its own block, separate from the domestic `EUROPEAN PLACES`: one line per European competition naming its winner and runner-up, the final's score and any shootout. Absent from a save that does not run Europe |

## Navigation

| From | To |
|------|-----|
| Left panel `EUROPE` | Europe hub |
| Europe hub → competition card | The competition's own stage — league phase, qualifying or bracket, whichever it is in |
| Europe hub → `TONIGHT` row | The report of a played UEFA fixture, or its pre-match briefing when `WATCH` is set |
| Qualifying → drop badge | The competition the club dropped into, at the round it entered |
| Table row, qualifying tie, bracket tie → club name | The club's team page |
| Calendar → a UEFA day | That night's fixtures, captioned `UEFA NIGHT` |

Europe keeps its own page history: `BACK` from a table returns to the hub, and
never leaks into the domestic pages' history.

## Where Europe meets the domestic pages

| Surface | European reading |
|---------|------------------|
| Today's Fixtures | UEFA fixtures appear under their own competition heading beside the domestic leagues, on the day they are due |
| Calendar | A European day carries a `UEFA NIGHT` caption and its fixtures in the day's list; the competition chips are [not yet shipped](#not-yet-shipped) |
| Teams of interest | A stub club can be followed and opened like any other |
| Results roundup | A UEFA night's results group under their competition heading and appear in the roundup with the same score line, scorers and report door |
| Stats | `GOALS` and `ASSISTS` read each competition's own ledger; nothing sums across competitions |
| Encyclopedia | A hub per competition — league-phase table, results, scorer chart, fixtures ahead — beside the domestic hubs |
| Podium | `CONTINENTAL HONOURS`, separate from `EUROPEAN PLACES` |

## New League

The wizard gains one toggle under its own `EUROPE` heading: **`UEFA CLUB
COMPETITIONS (2026/27)`**. It ships **off** for now: the engine's own default is
off and the wizard follows it, so a new save starts on the domestic clock
exactly as it did before Europe existed. Turning the toggle on adds `UCL`, `UEL`
and `UECL`. Defaulting it on is a product decision for the owner, not a code
gap.
Turning it off creates a domestic-only save; turning it on adds `UCL`, `UEL` and
`UECL` to the save's active competitions without touching the country cascade
below it. The toggle is not a competition in the cascade: it cannot be switched
on for one competition and off for another, because a drop has nowhere to go.

The load sheet's active-league badge names Europe the same way it names the
domestic leagues (`PL+UCL`, `SA+SB+UCL+UEL+UECL`).

## Draw ceremony

| Step | What the player sees and can do |
|------|-------------------------------|
| Pots | One rail per pot, clubs in coefficient order, each with its association |
| Reveal | One club at a time: its pot, its name, then its opponent beside it, the pair added to the fixture list on the right |
| Settle | `SKIP` at any point finishes the draw immediately; the ceremony's result is the draw's result, so skipping never changes the competition |
| Done | The settled list, with the competition's first UEFA night dated below it and a door into the stage |

The ceremony is **non-blocking by construction**: the draw is settled before the
ceremony opens, and the ceremony reads it. A player who reloads a save mid-season
sees the settled draw, never a half-run ceremony.

## Touch and desktop

Every control takes the same 44-unit tap target the rest of the season does on a
touch pose ([DR-20261128-02](dr-20261128-02)), and no European action is
hover-only. The league-phase table lists its columns the same way the domestic
table does, scrolls sideways rather than truncating a club name, and the bracket
folds to one round per screen on a phone with the same `BACK` history.

## Not yet shipped

| Surface | What ships now |
|---------|----------------|
| Draw ceremony | The settled draw only: pots, reveal and `SKIP` are not painted yet |
| WATCH chip | A continental fixture can be marked `WATCH` from Today's Fixtures or the calendar and `Continue` opens it; the Europe page itself has no chip yet |
| Calendar filters | The `UEFA NIGHT` caption ships; the `ALL` / `UCL` / `UEL` / `UECL` chips do not |
| Encyclopedia | The three competitions have no hub page yet |
| Painted bracket tree | Rounds are read as a list of ties, not as connected columns |
| Load badge | The load sheet's active-league badge still names only the domestic leagues |
