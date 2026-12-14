# UX — Europe

| Field | Value |
|-------|-------|
| **Purpose** | Follow the three continental competitions beside the domestic leagues: browse Europe, read its tables, follow the qualifying path and its drops, watch a UEFA night, run a draw, and finish on a continental podium |
| **Entry** | A season's left panel → `EUROPE`, when the save runs the UEFA club competitions |
| **Exits** | `BACK` walks the Europe page history and stops at its root; `CONTINUE` advances the shared clock from the Europe hub exactly as it does from Today's Fixtures |
| **Rules** | [UEFA club competitions](uefa) |

Europe is a **first-class destination, not a filter on the domestic pages**. A
European night belongs on the same clock as a domestic matchday, but the player
who opens Europe is asking a different question — who is in it, who is through,
who dropped — and no domestic surface answers that.

## Screens

| Screen | Contents |
|--------|----------|
| Europe hub | The save's continental state at a glance: one card per competition with its stage (`QUALIFYING Q2`, `LEAGUE PHASE MD 5`, `KNOCKOUT PLAY-OFF`, `FINAL`), its next UEFA night and the count of clubs still in it; `TONIGHT` listing the day's UEFA fixtures with their result, or `OPEN` before kick-off, laid out on the league hub's [Results grid](ux/league-season#results-grid) — two equal columns when the window fits them, one when it does not, rows filling left to right under the `TONIGHT` caption; the pending-draw door when a draw has been settled but not yet shown; `BACK` top-left, `CONTINUE` top-right |
| League phase | One tab per competition. `#`, club, `P`, `W`, `D`, `L`, `GF`, `GA`, `GD`, `PTS`, with the top-eight band, the knockout play-off band (9th–16th seeded, 17th–24th unseeded) and the eliminated band (25th–36th) painted per place, and a legend reading that competition's own cut; the caption above the table names the whole Article 18 tiebreak — `PTS · GD · GF · AWAY GF · WINS · AWAY WINS · OPPONENTS · DISCIPLINE · COEFFICIENT` — and an expanded row shows the club coefficient that broke the tie when the chain reaches it. Every table names its clubs in full ([DR-20261128-13](dr-20261128-13)). A club's fixtures ahead show under the row on tap; every row opens the club's team page |
| Qualifying | The competition's path as columns of ties, round by round, both clubs by full name and the aggregate. A loser carries a **drop badge** naming where it went — `↓ UEL Q3`, `↓ UECL PLAY-OFF` — and a club that dropped into this competition carries `← UCL Q3`. Played ties show both legs and any extra time or shootout; unplayed ones show the draw |
| Bracket | The knockout rounds as a bracket, play-off round at the edge through to the final. Each tie carries both legs with their scores, the aggregate, and any extra time or shootout; a `WATCH` chip sits on an unplayed tie and a `▶` on a played one, opening the report exactly as a domestic tie does; `BACK` top-left. The tie, its report and the podium print the same 120-minute score, `PENS a–b` and winner, because the engine owns the kicked decider the player watched ([DR-20261130-02](dr-20261130-02)) |
| Draw | The ceremony: pots on their own rail, one club revealed at a time with its pot and its new opponent, the fixture list filling in beside it. `SKIP` settles the whole draw at once and lands on the same competition. A draw already shown reads as a settled list with `RUN AGAIN` absent — a settled draw is not redrawn ([UEFA club competitions](uefa) draws) |
| Entrants | The competition's field as a list of rounds, newest first, each club named with its association, its pot band and the place that earned it: `EPS`, `UCL TITLE HOLDER`, `UEL TITLE HOLDER`, `LEAGUE PLACE`, `CUP WINNER`, `CASCADE FALLBACK`, `CARRIED OVER`, `STUB SLOT`. A title holder that already qualified through its league vacates its slot instead of passing it down, so the champions path is rebuilt; the list says so once at its head — `TITLE HOLDER ALREADY QUALIFIED · PATH REBUILT` — and the changed rounds are then read, not inferred |
| Qualification | One pushed sheet for the association tapped in `RANKINGS`, or for a competition from the hub's `QUALIFICATION` chip: the association's live season + 1 bundle with every entry round and its source, `CARRIED OVER` entrants for an inactive shipped nation, `STUB ASSOCIATION` for a seeded stub, `CUP ONLY` for Liechtenstein and `NO ENTRY` for Russia, plus the read-only EPS / title-holder context. `BACK` returns to `RANKINGS` and never leaks into Europe page history ([DR-20261210-01](dr-20261210-01)) |
| Rankings | The live five-season association order beside the competitions: `RANK`, `ASSOCIATION`, `FIVE-SEASON`, `THIS SEASON`, `PLACES N+1`, `PLACES N+2`. Both horizons are the point — `N+1` is the shape in force for the incoming season, `N+2` the shape the current results are building and still provisional — so a place moves in view before it moves in the draw. The top two single-season associations carry `EPS`; Liechtenstein reads `CUP ONLY`; Russia reads `NO ENTRY` and sorts last without a rank |
| Podium | `CONTINENTAL HONOURS` as its own block, separate from the domestic `EUROPEAN PLACES`: one line per European competition naming its winner and runner-up, the final's score and any shootout. Absent from a save that does not run Europe |

## Coefficient readings

The rankings sheet, the club page and the pots all read one ledger, so the
figures explain each other rather than each surface inventing its own number.

| Surface | Reading |
|---------|---------|
| Club page | `UEFA COEFFICIENT`: the club's five-season total, its seeding value `max(club, 0.20 × association)` and the association total it borrows from, the two figures side by side rather than blended. A club lifted by the floor says so — `LIFTED BY · ASSOCIATION FLOOR · 0.20 × …` |
| Pot ceremony and pots sheet | Clubs in seeding-value order, each with its association, no pot reading a stored band; the Champions League title holder is seeded into pot one |
| Rankings sheet | The same five-season and single-season coefficients that set the base access list and the EPS race, so a place count can be explained from the numbers beside it |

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
| Calendar | A European day carries a `UEFA NIGHT` caption, its fixtures in the day's list, and the `ALL` / `UCL` / `UEL` / `UECL` filter beside the existing competition chips |
| Teams of interest | A stub club can be followed, watched and removed like any other; every one of its UEFA fixtures keeps the same `WATCH` grammar, and the Europe hub, the qualifying columns and the bracket mark an interest-held tie `FOLLOWED` exactly as the league hub does ([DR-20261130-01](dr-20261130-01)) |
| Results roundup | A UEFA night's results group under their competition heading and appear in the roundup with the same score line, scorers and report door |
| Stats | `GOALS` and `ASSISTS` read each competition's own ledger; nothing sums across competitions |
| Encyclopedia | A hub per competition — league-phase table, results, scorer chart, fixtures ahead — beside the domestic hubs |
| Podium | `CONTINENTAL HONOURS`, separate from `EUROPEAN PLACES` |

## New League

The wizard gains one toggle under its own `EUROPE` heading: **`UEFA CLUB
COMPETITIONS (2026/27)`**, defaulting **on** whenever the feature is available.
Turning it off creates a domestic-only save; turning it on adds `UCL`, `UEL` and
`UECL` to the save's active competitions without touching the country cascade
below it. The toggle is not a competition in the cascade: it cannot be switched
on for one competition and off for another, because a drop has nowhere to go. A
region `ALL` fill switches this control on with the region's deepest floors
([UX — League season](ux/league-season) §New league).

The load sheet's active-league badge names Europe the same way it names the
domestic leagues (`PL+UCL`, `SA+SB+UCL+UEL+UECL`).

## Draw ceremony

| Step | What the player sees and can do |
|------|-------------------------------|
| Pots | One rail per pot, clubs in seeding-value order, each with its association; the Champions League title holder is seeded into pot one |
| Reveal | One club at a time: its pot, its name, then its opponent beside it, the pair added to the fixture list on the right |
| Settle | `SKIP` at any point finishes the draw immediately; the ceremony's result is the draw's result, so skipping never changes the competition |
| Done | The settled list, with the competition's first UEFA night dated below it and a door into the stage |

The reveal list reads the same name bands as every other fixture list: a draw row
places its pot, then the home name, then the `v` on the row's midline, then the
away name right-aligned to the row's far inset
([Results grid](ux/league-season#results-grid), [DR-20261203-11](dr-20261203-11)).

The ceremony is **non-blocking by construction**: the draw is settled before the
ceremony opens, and the ceremony reads it. A player who reloads a save mid-season
sees the settled draw, never a half-run ceremony.

## Touch and desktop

Every control takes the same 44-unit tap target the rest of the season does on a
touch pose ([DR-20261128-02](dr-20261128-02)), and no European action is
hover-only. Every coefficient figure — on the rankings sheet, the club page and
the entrants list — is reachable by tap and by keyboard. The league-phase table
lists its columns the same way the domestic table does, scrolls sideways rather
than truncating a club name, and keeps its column heads readable while the rows
scroll — scrolling with them until the clip top, then sticking until the table
ends ([DR-20261209-02](dr-20261209-02)) — and the bracket folds to one round per
screen on a phone with the same `BACK` history.
