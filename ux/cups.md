# UX — Cups

| Field | Value |
|-------|-------|
| **Purpose** | Follow a country's domestic cups from the draw to the final: read the bracket, watch a cup night, run the draw ceremony, and finish on a podium that names the cup winners |
| **Entry** | A season's left panel → `CUPS`, when the save runs that country's domestic cups |
| **Exits** | `BACK` walks the cup page history and stops at its root; `CONTINUE` advances the shared clock from the cup hub exactly as it does from Today's Fixtures |
| **Rules** | [Domestic cups and supercups](domestic-cups) |
| **Shipped** | The panel row, the cups hub, each cup page with its round rail, watched cup ties, `DOMESTIC HONOURS` on the podium, the wizard's per-country toggle ([DR-20261128-22](dr-20261128-22)) |

Cups are a **first-class destination, not a filter on the league pages**. A cup
night belongs on the same clock as a league matchday, but the player who opens
the cups is asking a different question — who is still in it, who is through, who
plays whom next — and no league table answers that.

The cup surfaces are the same surfaces Europe uses ([UX — Europe](ux/europe)),
one copy for the domestic game. They are described here; where they differ, the
difference is named.

## Screens

| Screen | Contents |
|--------|----------|
| Cups hub | The save's domestic cup state at a glance: one card per cup and supercup of each active country, with its stage (`ROUND 1`, `ROUND OF 16`, `SEMI-FINALS`, `FINAL`), the date of its next cup night, and the count of clubs still in it. A separate `PRE-SEASON` section underneath lists the active friendly tournaments (Audi Cup, Emirates Cup, International Champions Cup and hosted nation cups), each card showing its name, current stage or winner, next date and club count and opening its Friendly Tournament Hub ([Friendlies (pre-season)](friendlies)). `TONIGHT` lists the day's cup fixtures with the same `AUTO` / `WATCH` grammar the league hub uses. The pending-draw door appears when a draw has been settled but not yet shown. `BACK` top-left, `CONTINUE` top-right |
| Cup hub | One competition on its own page: the stage rail (every round, played and ahead), the draw door, the next tie with both clubs by full name, and the list of that cup's fixtures. A supercup opens on its single match or its semi-final pair |
| Bracket | The knockout rounds as a bracket, the first round at the edge through to the final. Each tie carries its legs and scores, the aggregate, and any extra time or shootout. An unplayed tie reads its date; a played one carries a `▶` that opens its report. **Shipped as:** the cup page's round rail — every round with its tie count and how many are played, and the round's fixtures listed below it; the painted tree is ahead. A cup tie takes the same `WATCH` engine the league does ([DR-20261128-22](dr-20261128-22)). The tie, its report and the podium print the same 120-minute score, `PENS a–b` and winner, because the engine owns the kicked decider the player watched ([DR-20261130-02](dr-20261130-02)) |
| Draw | The ceremony: pots on their own rail, one club revealed at a time with its pot and its new opponent, the fixture list filling in beside it. Every pair row keeps fixed name columns whatever the pot label says: the pot label takes one column sized by the widest pot in that list, the home name takes the home band, the `v` sits on the row's midline and the away name is right-aligned to the far inset ([Results grid](ux/league-season#results-grid), [DR-20261203-11](dr-20261203-11)). `SKIP` settles the whole draw at once and lands on the same cup. A draw already shown reads as a settled list with `RUN AGAIN` absent — a settled draw is not redrawn. **Ahead:** a draw is currently settled before the cup page opens, so the page reads the settled list and the reveal is not yet painted |
| Podium | `DOMESTIC HONOURS` as its own block: one line per cup and supercup naming its winner and runner-up, the final's score and any shootout. Absent from a save that does not run that country's cups |

## Navigation

| From | To |
|------|-----|
| Left panel `CUPS` | Cups hub |
| Cups hub → cup card | That cup's hub |
| Cups hub → `PRE-SEASON` card | Friendly Tournament Hub |
| Today's Fixtures / Results / Calendar competition heading | That competition's in-season hub (league table, domestic cup hub, continental stage hub or Friendly Tournament Hub); playable fixtures and club names inside the hub open their report or club page |
| Cup hub → draw door | The draw ceremony for the round waiting to be drawn |
| Cup hub → stage rail | The bracket, positioned at that round |
| Cup hub / bracket → tie | The report of a played tie |
| Tie → club name | The club's team page |
| Calendar → a cup day | That night's fixtures, captioned with the cup |

Cups keep their own page history: `BACK` from a bracket returns to the cup hub,
and never leaks into the league pages' history.

## Where cups meet the league pages

| Surface | Cup reading |
|---------|-------------|
| Today's Fixtures | Cup fixtures appear under their own competition heading beside the leagues, on the day they are due |
| Calendar | A cup day carries the cup's caption, its fixtures in the day's list, and the cup chip beside the existing competition chips; pre-season friendly cups and tournaments appear as `FRIENDLY` / cup names, and their clickable headings open the Friendly Tournament Hub while one-off `FRIENDLY` headings stay plain ([Friendlies (pre-season)](friendlies)) |
| Teams of interest | A stub club can be followed and removed like any other; its cup fixtures appear on Today's Fixtures with the cup's own caption, and the cups hub, the cup page and the bracket mark an interest-held tie `FOLLOWED` exactly as the league hub does ([DR-20261130-01](dr-20261130-01)) |
| Results roundup | A cup night's results group under their competition heading and appear in the roundup with the same score line, scorers and report door |
| Stats | `GOALS` and `ASSISTS` read each competition's own ledger; nothing sums across leagues and cups |
| Encyclopedia | A hub per cup — results, scorer chart, fixtures ahead — beside the domestic hubs. A cup hub has no table; it has a bracket |
| Podium | `DOMESTIC HONOURS`, one line per cup |

## New League

The wizard adds one toggle under each active country's heading:

| Toggle | Default | What it does |
|--------|---------|--------------|
| `DOMESTIC CUPS — ENGLAND` | on | Adds the FA Cup, Carabao Cup and Community Shield |
| `DOMESTIC CUPS — SPAIN` | on | Adds the Copa del Rey and Supercopa |
| `DOMESTIC CUPS — GERMANY` | on | Adds the DFB-Pokal and DFL-Supercup |
| `DOMESTIC CUPS — ITALY` | on, when `SA` ships | Adds the Coppa Italia and Supercoppa Italiana |

The toggle is not a competition in the league cascade: it cannot be switched on
for one cup and off for another inside a country, because a cup winner feeds one
access list. A country with no active league cannot switch its cups on. A
region's `ALL` fill turns its cups on and clears its remembered cups-off choices;
a per-nation `CUPS` tweak after that stays until the next fill or clear on the
region ([UX — League season](ux/league-season) §New league).

The load sheet's active-competition badge names cups the way it names Europe:
`PL+FAC+EFLC+CS`, `LL+CDR+SCE`, `BL+DFBP+DFLS`.

## Draw ceremony

| Step | What the player sees and can do |
|------|-------------------------------|
| Pots | One rail per pot or section: the drawn pools, each club with its association and division |
| Reveal | One club at a time: its pot, its name, then its opponent beside it, the pair added to the fixture list on the right |
| Settle | `SKIP` at any point finishes the draw immediately; the ceremony's result is the draw's result, so skipping never changes the competition |
| Done | The settled list, with the cup's first night dated below it and a door into the bracket |

The ceremony is **non-blocking by construction**: the draw is settled before the
ceremony opens, and the ceremony reads it. A player who reloads a save mid-season
sees the settled draw, never a half-run ceremony.

## Touch and desktop

Every control takes the same 44-unit tap target the rest of the season does on a
touch pose ([DR-20261128-02](dr-20261128-02)), and no cup action is hover-only.
The bracket is a horizontal rail on desktop and a round-by-round stack on a
phone; both read the same ties, and neither drops a round.

_See [UX — Visual rubrics](ux-visual-rubrics) for the shots this screen is graded
on._
