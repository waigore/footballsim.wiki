# UX — Transfer hub

| Field | Value |
|-------|-------|
| **Purpose** | The transfer market beside the season: which windows are open, what the market has done, who is available, and a deal's whole story with god's three verbs on it |
| **Entry** | the season screen's left panel `TRANSFERS` row (`nav:transfers`); the market is a page family of its own |
| **Exits** | `BACK` returns one step inside the market, then to the season page it was opened from |
| **Rules** | [Transfers](transfers), [Finances](finances), [Registration and associations](registration), [Market constraints](Market-constraints) |
| **Design** | [DR-20261128-23](dr-20261128-23) (records), [DR-20261128-28](dr-20261128-28) (god's verbs), [DR-20261129-05](dr-20261129-05) (bidding wars) |

The hub is a **reading surface**. It never starts a deal, never offers a
"manage my club" task and never asks the player to negotiate: the AI market
moves on its own and god intervenes. Code: `scripts/ui/league_transfer_sheet.gd`,
`league_news_sheet.gd`, `league_deal_sheet.gd`, `league_market_view.gd`,
`league_market_doors.gd`.

## Regions

The hub header reads `TRANSFERS` with the market day top-right, and `BACK`
top-left. The bands follow, in this order, top to bottom:

| Band | Rows | A row is |
|------|------|----------|
| `WINDOWS` | one per active association, in calendar order | a plate: the association's window name, and `OPEN · CLOSES <date>` in gold or `CLOSED · OPENS <date>` in dim |
| `ON LOAN` | up to **12** active loans | `player → loanee` with `ENDS <date>`; a `RECALL` button on god's loans, an `EXERCISE` button on an option, absent on a compulsory buy |
| `NEWS` | up to **8** headlines, newest first | a headline plate; it opens that deal's inspector |
| `FREE AGENTS` | up to **8**, best rated first | `name` plus `POS · OVR · last club`, a reading only |
| `TOP MOVERS` | up to **6** signed deals this season, biggest fee first | `FROM → TO` with `player · fee` on the right; it opens that deal's inspector |

- The `NEWS` caption carries the `OPEN FEED` door on its right, which pushes the
  **MARKET NEWS** sheet: the same band, up to **100** items, each row opening its
  deal.
- When every association window is shut, one dim line under the window band
  names the earliest opening (`THE WINDOW IS CLOSED · OPENS <date>`); the panel
  is never silent about a closed market.
- A closed window does not hide the bands: news, free agents and movers still
  read, because the market keeps moving outside a window only through the
  free-agent exception ([Transfers](transfers)).
- The `ON LOAN` band is god's **recall door**: `RECALL` brings a loaned man home
  on any date with no window, through the ordinary return path, so he can play
  for his parent at once. A loan carrying a compulsory buy shows no `RECALL`
  button — god uses the deal's hand trigger instead. A returned loan reopens that
  club's cap slots ([Transfers](transfers), [DR-20261130-06](dr-20261130-06)).
- The same band is god's **option door**: an **option** loan shows `EXERCISE`,
  which buys the man at the pre-agreed fee through the ordinary permanent path
  (normal cash and FFP, no obligation skip) and opens the conversion's deal
  inspector. Once the option has converted, its row opens that deal instead.
  A compulsory buy has no `EXERCISE` — it fires on its own
  ([Transfers](transfers), [DR-20261130-08](dr-20261130-08)).

### The deal inspector

`DEAL` header with the market day. One player's move reads top to bottom as a
board briefing:

| Block | Contents |
|-------|----------|
| **Player title** | the player's name once; it opens the player page |
| **Verdict strip** | state and human reason, dated on the right: `SIGNED · NO REFUSAL`, `AWAITING CLEARANCE · CLEARS <day>`, or `FAILED · THE BUYER CANNOT PAY`. `NO REFUSAL` is reserved for a clean signed deal; open and terminal deals read their own state |
| **Briefing** | one plain sentence for the state (`<player> moved from <from> to <to> for <fee> on <wage>`, `God blocked this deal...`, and so on) sourced from recorded deal fields only, never a live re-read |
| **Route \| Package** | wide screens sit route and package side by side; phones stack them in the same order. Route is `FROM → TO` with both country flags and club doors, reusing the war outcome card. Package leads with the fee, then `WAGE · YEARS`, with agent, bonus and sell-on as dim footnotes rather than peers of the fee |
| **Compliance** | real blockers first as red callouts; permit and cup-tied warnings stay visible in gold; passing gates collapse behind `DETAILS` and read in human words (no raw codes). `PAPER TRAIL` toggles the muted timeline; a signed deal opens it, a blocked deal keeps it closed |
| **God verbs** | unchanged, behind the `···` header menu |

The `DETAILS` and `PAPER TRAIL` toggles are independent, session-only (never
saved), and keep a 44-unit touch height.

The eight validator rows are the **pre-sign** pipeline of
[Transfers](transfers), in order: `window`, `club`, `terms`, `consent`, `cash`,
`wage_budget`, `ffp`, `list`. A free agent's `window` row reads `FREE AGENT`
because the exception satisfies it. A club in arrears fails its `list` step with
`arrears`, the gate refusing the registration ahead of the FFP check, and its
FINANCES block reads **IN ARREARS** with the shortfall. A full list is not a
refusal: the `list` step passes and the club block warns
`SIGNS UNREGISTERED · LIST_FULL`, so the signing is named as unregistered before
the deal ([DR-20261130-04](dr-20261130-04)).
Clearance is not a row: it is a state on the deal, and a pending clearance reads
`AWAITING CLEARANCE · CLEARS <day>` in the verdict strip and the timeline; a
clear that resolves after the buying window has shut still seals, and a refused
clearance reads `NO CLEARANCE` on the deal and the timeline
([Transfers](transfers), [DR-20261130-09](dr-20261130-09)). A move that will fail the labour permit
carries one warning row, `PERMIT` right-aligned `SIGNS UNREGISTERED · PERMIT 68 /
72` (gold, not red), so the cost is named before the deal; it never refuses the
deal ([Registration and associations](registration), [DR-20261130-03](dr-20261130-03)).
A cup-tied move keeps its `CUP-TIED` warning row; warnings stay visible on a
signed deal rather than hiding the compliance block.

**Sealed validation is a recorded verdict, not a live re-run.** On a `signed`
deal the validator rows read the seal, not the market today: `window` reads
`SEALED`; `club` checks the player's new club (the buyer); `terms` is a pure
re-check of the deal fields; and `consent`, `cash`, `wage_budget`, `ffp` and
`list` read `PASSED AT SIGNING`. A gate god forced keeps its override note
(`OVERRIDDEN BY GOD · WAGE BUDGET`, `OVERRIDDEN BY GOD · FFP`, `OVERRIDDEN BY
GOD · ARREARS`). A sealed deal therefore never re-presents seller-membership as
a red `not_at_club` failure. `failed` and `blocked` deals keep their live
pre-sign checks, where the player is normally still at the seller.

### God's three verbs, behind the header `···`

The inspector paints no god door. Its header carries a `···` control in the
top-right corner — always visible, never hover-only — and the three verbs drop
from it as a pinned menu:

| Verb | Pressing it | Disabled when |
|------|-------------|---------------|
| `FORCE THE DEAL` | signs the deal past consent, cash, wage budget, FFP and arrears, logging the matching override (`ffp_override`, `wage_budget_override`, `arrears_override`); on a deal queued for clearance it ends the wait the same day, skipping the random refuse and any closed window | the deal is already `signed`, or the window is shut for a fee-paying move |
| `BLOCK THE DEAL` | kills the instance and records a veto for this player and buyer this window | the same |
| `REWRITE TERMS` | re-runs the whole pipeline on the deal's own terms | the same |

Every verb raises a confirm that names what it will do (`FORCE THE DEAL?` /
`BLOCK THE DEAL?` / `REWRITE THE TERMS?`) before the sim runs; `CANCEL` and
`Esc` walk away without a write ([DR-20261208-01](dr-20261208-01)). The menu
closes on an outside press and on `Esc`.

When the doors are disabled the sheet says why in one line:
`THE WINDOW IS CLOSED · OPENS <date>`, or `A FREE AGENT MAY STILL SIGN` when the
free-agent exception is what keeps god's hand in. A refusal after a press is
written into the verdict strip, so the reason is never a silent no-op.

## Actions (incl. god-actions)

| Control id | Kind | Effect |
|------------|------|--------|
| `nav:transfers` (left panel) | door | opens the hub |
| `transfer:news` | door | pushes **MARKET NEWS** |
| `deal:<deal_id>` | row door | pushes the inspector for that deal |
| `market:menu` | header `···` | opens the board's god menu |
| `market:act:force` | menu row | raises the FORCE confirm → `MarketDeals.force` |
| `market:act:block` | menu row | raises the BLOCK confirm → `MarketDeals.block` |
| `market:act:rewrite` | menu row | raises the REWRITE confirm → `MarketDeals.rewrite` on the deal's terms |
| `player:<player_id>` | row door | opens the player page |
| `back` | door | one step back in the market's own history |

**The market keeps its own page history.** Hub → feed → inspector → `BACK`
returns to the feed, then the hub, then the season page that opened it. The nav
stack stores the mode and the open deal id, so a restored page reopens the same
inspector.

## States

| State | How it reads |
|-------|--------------|
| **default** | the four bands, the feed door, the doors enabled on an actionable deal |
| **empty** | `The window has not moved yet.` under `NEWS`, and on a feed with no items |
| **closed window** | every window plate reads `CLOSED · OPENS <date>`, one dim line names the earliest opening, and a fee-paying deal's doors are disabled with the reason |
| **free agent** | the inspector's `window` row reads `FREE AGENT`, and the doors stay live while the window is shut |
| **deal gone** | `That deal is no longer in the book.` and `BACK` only |
| **refused press** | the verdict strip carries the verb's outcome `state:reason`; nothing else on the page changes |

## Platform notes

- The hub is a **scrolling sheet**, not a grid: bands are full-width rows inside
  the standard scroll contract ([UX](ux)), and every row is a whole-width target
  (≥48 dp on touch, ≤44 dp on desktop pointer).
- No control is hover-only: `OPEN FEED`, the rows and the three doors are all
  pressable, and the disabled reason is text on the page rather than a tooltip.
- Long club, player and association names truncate mid-word at the row's right
  inset; the right-hand value column never steals the left label's space.
- Nothing here is hover-dependent, so the desktop and phone readings are the
  same page with a larger row pitch on touch.

## The war band — LIVE INTEREST

Bidding wars make the hub's core surface **live interest**: a meaningful bid
opens a war, rivals join and raise until window eve, and the seller picks. The
`LIVE INTEREST` band sits between `WINDOWS` and `NEWS`: one row per live war —
the player, the bidding clubs, the standing high bid and `CLOSES <date>`, sorted
by fee — and every row opens the **negotiation sheet**. Wars that closed inside
the last 7 days sit under the open ones as `war_closed` rows reading their
outcome. A live war row carries the seller's country flag.

The **NEWS** band is the same feed as the market-news sheet: each row is one
event, a war row opens its negotiation sheet (`war:<id>`), a plain deal row
opens the inspector (`deal:<id>`), and an FFP sanction row opens the club page
(`club:<id>`), so no headline is a dead end. The FFP rows are club-only and
state a change: `<CLUB> UNDER FFP EMBARGO`, `<CLUB> CLEARS FFP EMBARGO`,
`<CLUB> BOOKED −<points> FOR NEXT SEASON`, and `GOD CLEARS <CLUB>'S −<points>`.
Each is written once per change (dedupe `ffp|<club>|<season>|<kind>`), so a club
that sits in breach is announced once and a club that oscillates is announced
each time it really changes. The same war rows appear
on the Continue roundup digest, where a still-open war reads `STILL IN DEMAND`
so interest opened days earlier stays visible.

## Starred players pin every band

A player on the save's shortlist ([Players of Interest](season#players-of-interest))
is pinned above non-starred rows in every band — `LIVE INTEREST` (within open
wars and within recent closed wars separately), `ON LOAN`, `NEWS`, `FREE
AGENTS`, `TOP MOVERS`, `OPEN FEED` and the Continue day digest — while peer
order holds inside each partition. Pinning runs **before** page slicing, so a
starred player outside the old top-N cap still surfaces on page 1.

- Every band shows inline `< PREV · PAGE X / Y · NEXT >` when its total exceeds
  the page size (`LIVE INTEREST` 8, loans 12, news 8, free agents 8, movers 6,
  `OPEN FEED` 25); the controls hide on a single page.
- The digest expands past `DIGEST_ROWS` when a day holds more starred items than
  the cap, so no starred headline is dropped.
- A pinned row carries a gold left edge and gold ink. Club-only FFP rows carry
  `player_id = ''` and are never pinned.
- Presentation only: `MarketNewsWrite.worthy()`/`prune()`, deal outcomes, fees,
  rumour generation and market AI are unchanged.

## The negotiation sheet — TRANSFER NEGOTIATIONS

The chrome title is **TRANSFER NEGOTIATIONS**; the simulator keeps its noun
(`market_war`, `MarketWars`, the `war:<id>` door). The sheet reads one of two
layouts from the war's state: **open** while bidding runs, **outcome** once it
has closed. The player name under the chrome opens the player page; every club
name is a club door.

### Open layout

While `state = open` the sheet answers who is selling, what he costs, who is
bidding and when the window shuts:

- **status line** — `OPEN · CLOSES <date>` under the player name.
- **seller card** — the owning club, left and prominent, with its country flag,
  note `SELLER · ASK` and the asking fee on the right; `NO ASK` when the seller
  has set none.
- **bids** — the caption `BIDS` with `<n> LIVE` on the right, then the top three
  live bids as **bubbles** on the right. A bubble's width carries the live fee,
  normalised against this war's own maximum (`fee / max fee`), so the biggest
  offer reads biggest. The note line
  reads, in order: `LEAD` on the single highest live bid, the versus-ask token
  when there is an ask (`AT ASK`, or signed money with its percent in brackets —
  `+£1.2M (+5%)`, `−£0.6M (−3%)`), `SELECTED` once picked, then the terminal bid
  state (`WON`, `LOST`, `WITHDRAWN`). A withdrawn or lost bid dims. The seller
  fit score is never shown. Tapping a bubble **selects** the bid (gold ring) —
  it never signs anything.
- **sole bidder** — one live bid also captions `SOLE BIDDER` above the bubbles.
- **more** — `ALL <n> BIDS` expands the remaining bidders to a table of full
  rows; `TOP 3 ONLY` folds it back.
- **`···` menu** — `FORCE WINNER` (needs a selected bid) and `BLOCK WINDOW`,
  each behind a confirm that names the bidder, the fee and the player. A block
  kills the war and vetoes that player for **every** buyer that window.
- `TAP A BID TO SELECT · USE ··· TO FORCE OR BLOCK` spells the gesture out.

Wide windows put the seller card in a left column and the bids right; phone
widths stack seller, bids and timeline in one column. A full war is taller than a
phone screen, so the sheet scrolls inside the standard scroll contract.

### Outcome layout

Once `state` is `settled`, `collapsed` or `blocked` the auction chrome is gone.
The sheet answers what happened instead of showing an empty bid board:

- **status line** — `SOLD · <date>`, `COLLAPSED · <date>` or `BLOCKED · <date>`.
  A terminal war never appends a future `CLOSES` date.
- **outcome card** — for a sale it paints `SELLER → BUYER` with both country
  flags, then one metrics band: `ASK <fee>` (omitted when there is no ask),
  `FEE <fee>`, and the delta as signed money with its percent (`−£0.6M (−3%)`,
  `AT ASK` when the fee matches). A full-width **`OPEN DEAL`** door opens the
  winning deal's inspector; it is disabled only when the war has no deal.
- **collapsed and blocked** — the same card paints a headline instead: the human
  collapse reason (`NO BIDS`, `SEASON ENDED`, `NO VALID BID REMAINED`,
  `TERMS COULD NOT BE SIGNED`, `BIDDING COLLAPSED`), the blocked veto
  `THIS PLAYER IS VETOED FOR EVERY BUYER THIS WINDOW`, or
  `THIS NEGOTIATION EXPIRED`. There is no `OPEN DEAL`.
- **footer** — `THIS NEGOTIATION IS CLOSED · OPENED <date>`.

The outcome card never shows a `BIDS` caption, an `N LIVE` count, bid bubbles,
the seller ask card as a peer of a bid, or the god `···` menu.

### Timeline

The `TIMELINE` block follows both layouts, one row per event: `OPENED` with the
opening buyer, `JOINED`, `RAISED`, `WITHDREW` with the buyer name only, `SOLD`
with the buyer name only — never a raw deal id —, `COLLAPSED` with its reason,
and `BLOCKED`. Deal access is the `OPEN DEAL` door
only.

A resolved war stays readable in the hub for **7 days** after it closes, then
leaves the band. The lifecycle, both weight matrices and the tunables are pinned
in [DR-20261129-05](dr-20261129-05); the schema, AI and the news kinds shipped
with the war ([Transfers](transfers)).
