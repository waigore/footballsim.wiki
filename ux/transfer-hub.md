# UX — Transfer hub

| Field | Value |
|-------|-------|
| **Purpose** | Watch the market, read a club's money and a player's contract, and force, block or rewrite a deal — without managing a club |
| **Entry** | The season's left panel → `TRANSFERS`, when the save runs the market |
| **Exits** | `BACK` walks the hub's page history and stops at its root; `CONTINUE` advances the shared clock from the hub exactly as it does from Today's Fixtures |
| **Rules** | [Transfers](transfers), [Finances](finances), [Registration and associations](registration), [Market AI](market-ai) |
| **Status** | specified — rules accepted in [DR-20261128-23](dr-20261128-23)…[DR-20261128-31](dr-20261128-31), code landing by level |

The market is a **destination, not a filter on the league pages**. A god-player
asks who is moving, what a club can spend and whether a deal is legal; no league
table answers any of the three. The surfaces are league sheets, the same contract
the cups and Europe pages use.

There is **no "my club"**, no inbox and no tasks anywhere in this tree. Every
surface is global to the save, and every god action is available from it without
a club being selected first ([DR-20261128-28](dr-20261128-28)).

## Screens

| Screen | Contents |
|--------|----------|
| Transfer hub | The save's market at a glance: a **window band per association** (open with its closing date, or closed with its opening date), the day's news and rumours, the free-agent list with each player's last club, and the top movers by fee. A closed window reads as a disabled panel with its reason and its opening date — never a silent no-op |
| Deal inspector | One deal end to end: the two clubs and the player, the terms (fee, wage, bonuses, clauses, sell-on, agent fee, solidarity), a timeline of its states, the validator checklist with the reason code of any refusal, and the god doors `FORCE` / `BLOCK` / `REWRITE`. A clearance-pending deal reads its state and date |
| Club finances | Cash, wage bill, FFP headroom and the ledger tail for one club, each figure in the player's currency setting |
| Club squad | The list state (`REGISTERED` or `PROVISIONAL`), slots used and the ceiling, homegrown and association-trained counts, and each player's registration state (`registered`, `pending`, `ineligible`, `unlisted`) with a permit flag where there is one. When the next submission would go over, a projection line names the date and how many exemptions lapse (`NEXT LIST 1/9/2026 · 26 / 25 · 2 EXEMPT TURN 21`). On a provisional club's player page the `UNLIST` door leaves him off the list to repair the quota |
| Player contract | Wage, expiry, status, release clause, option years and value, plus the deal that last moved him |
| Player history | Career and transfer history: each spell with its club, dates and fee; a mid-season mover shows both clubs' season lines |
| News sheet | A capped feed of rumours and done deals, each item a door to the inspector, the player and his club |
| Roundup digest | The day's deals inline in the existing Continue roundup, non-modal, never blocking the next day |

## Actions

| Action | Where | Effect |
|--------|-------|--------|
| `FORCE` | Deal inspector | Signs the deal skipping consent, cash and FFP; still refuses a closed window, and still signs a full-list player `ineligible` |
| `BLOCK` | Deal inspector | Kills the deal and vetoes that player to that buyer for the rest of the window |
| `REWRITE` | Deal inspector | Re-runs the whole validator pipeline; it can fail |
| Currency | Settings | Switches the display between GBP, EUR, USD and AUD; no stored amount moves |
| Follow a club | A club name | The long-press Teams of Interest card, unchanged. A **player** name does not raise it — the shortlist follows clubs only ([UX §Holding a club name](ux#holding-a-club-name)) |

- God enters fees, wages and clauses **in the selected currency**; the value
  converts once to pounds.
- The display currency is chosen in `Main menu → Settings`; the club FINANCES
  block carries no currency switch ([DR-20261224-06](dr-20261224-06)).
- Force, block and rewrite are never hover-only, and every one confirms its
  outcome in a sheet rather than a toast.

## States

| State | Reading |
|-------|---------|
| Window open | the band names the closing date and the deal doors are live |
| Window closed | the band names the opening date; the panel is disabled with its reason |
| No deals yet | the feed says the window has not moved, not "nothing here" |
| Busy | Continue raises a `RESOLVING THE MARKET` progress band, chunked by association |
| Refused | the inspector names the reason code (`list_full`, `homegrown_min`, `permit`, `ffp`, `window_closed`, `clearance`) |
| Ineligible | the player reads signed-but-unselectable, with the reason |
| Provisional | the club's list is over its ceiling; new signings are refused `list_full`, and leaving a player off the list reads him `UNLISTED` |

## Platform notes

- Every surface is a sheet: `layout`, `draw_body`, `draw_chrome`, a
  `LeagueView.sheets()` entry, a `LeaguePanel.ITEMS` row, an id prefix in
  `LeagueDoors.press` and a nav row.
- Targets are at least 44 dp on touch; no critical action needs hover; overflow
  scrolls on both desktop and touch; the scroll body is the band between the
  fixed header and the fixed bottom bar.
- A phone shows fewer rows and scrolls; no column is clipped and no reading is
  shrunk.
- A UI suite loads a canned `ui-fixture` save, not a live season
  ([DR-20261128-31](dr-20261128-31)).

## Navigation

| From | To |
|------|-----|
| Left panel `TRANSFERS` | Transfer hub |
| Transfer hub → feed item | Deal inspector |
| Transfer hub → free-agent row | Player contract |
| Transfer hub → top mover | Deal inspector |
| Club finances → a ledger line | Its deal, where it has one |
| Club squad → a player | Player contract |
| Player contract → history | Player history |
| Any club or player name | The encyclopedia page, unchanged |
| Roundup digest → a deal | Deal inspector |
