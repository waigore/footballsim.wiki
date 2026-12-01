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

`DEAL` header with the market day. One player's move, in four blocks:

| Block | Contents |
|-------|----------|
| **Title + state line** | the player's name; then `state · reason · date`, where a deal with no refusal reads `NO REFUSAL` |
| `TERMS` | `PLAYER`, `FROM`, `TO`, `FEE`, `WAGE`, `YEARS`, `AGENT`, `BONUS`, `SELL-ON` — each a label with its value right-aligned |
| `VALIDATION` | the eight validators in engine order, each `OK` in gold or its reason code in red; a permit warning row reads its bar |
| `TIMELINE` | one line per event: `date  state`, with the reason in dim on the right |

The eight validation rows are the pipeline of
[Transfers](transfers), in order: `window`, `club`, `terms`, `consent`, `cash`,
`wage_budget`, `ffp`, `list`. A free agent's `window` row reads `OK` with the
note `free agent` because the exception satisfies it. A club in arrears fails
its `list` step with `arrears`, the gate refusing the registration ahead of the
FFP check, and its FINANCES block reads **IN ARREARS** with the shortfall. A full
list is not a refusal: the `list` step passes and the club block warns
`SIGNS UNREGISTERED · LIST_FULL`, so the signing is named as unregistered before
the deal ([DR-20261130-04](dr-20261130-04)).
Clearance is not a row: it is a state on the deal, and a pending clearance reads
`CLEARANCE · CLEARS <day>` in the state line and the timeline; a clear that
resolves after the buying window has shut still seals, and a refused clearance
reads `NO CLEARANCE` on the deal and the timeline
([Transfers](transfers), [DR-20261130-09](dr-20261130-09)). A move that will fail the labour permit
carries one warning row, `PERMIT` right-aligned `SIGNS UNREGISTERED · PERMIT 68 /
72` (gold, not red), so the cost is named before the deal; it never refuses the
deal ([Registration and associations](registration), [DR-20261130-03](dr-20261130-03)).

### God's three verbs

| Door | Pressing it | Disabled when |
|------|-------------|---------------|
| `FORCE` (primary) | signs the deal past consent, cash, wage budget, FFP and arrears, logging the matching override (`ffp_override`, `wage_budget_override`, `arrears_override`); on a deal queued for clearance it ends the wait the same day, skipping the random refuse and any closed window | the deal is already `signed`, or the window is shut for a fee-paying move |
| `BLOCK` | kills the instance and records a veto for this player and buyer this window | the same |
| `REWRITE` | re-runs the whole pipeline on the deal's own terms | the same |

When the doors are disabled the sheet says why in one line:
`THE WINDOW IS CLOSED · OPENS <date>`, or `A FREE AGENT MAY STILL SIGN` when the
free-agent exception is what keeps god's hand in. A refusal after a press is
written into the state line, so the reason is never a silent no-op.

## Actions (incl. god-actions)

| Control id | Kind | Effect |
|------------|------|--------|
| `nav:transfers` (left panel) | door | opens the hub |
| `transfer:news` | door | pushes **MARKET NEWS** |
| `deal:<deal_id>` | row door | pushes the inspector for that deal |
| `god:force:<deal_id>` | god door | `MarketDeals.force` |
| `god:block:<deal_id>` | god door | `MarketDeals.block` |
| `god:rewrite:<deal_id>` | god door | `MarketDeals.rewrite` on the deal's terms |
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
| **free agent** | the inspector's `window` row reads `OK · free agent`, and the doors stay live while the window is shut |
| **deal gone** | `That deal is no longer in the book.` and `BACK` only |
| **refused press** | the state line carries the verb's outcome `state:reason`; nothing else on the page changes |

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
by fee — and every row opens the **war sheet**. Wars that closed inside the last
7 days sit under the open ones as `war_closed` rows reading their outcome.

The **NEWS** band is the same feed as the market-news sheet: each row is one
event, a war row opens its war sheet (`war:<id>`), a plain deal row opens the
inspector (`deal:<id>`), and an FFP sanction row opens the club page
(`club:<id>`), so no headline is a dead end. The FFP rows are club-only and
state a change: `<CLUB> UNDER FFP EMBARGO`, `<CLUB> CLEARS FFP EMBARGO`,
`<CLUB> BOOKED −<points> FOR NEXT SEASON`, and `GOD CLEARS <CLUB>'S −<points>`.
Each is written once per change (dedupe `ffp|<club>|<season>|<kind>`), so a club
that sits in breach is announced once and a club that oscillates is announced
each time it really changes. The same war rows appear
on the Continue roundup digest, where a still-open war reads `STILL IN DEMAND`
so interest opened days earlier stays visible.

The **war sheet** is the inspector's sibling, with the same skeleton:

- **title** — the player and `open · closes <date>`, or the outcome
  (`settled`, `collapsed`, `blocked`, `expired`);
- **RANKED BIDS** — the seller's ranking with each bidder, fee, kind (`permanent`,
  `loan`, `free_agent`), clause flag, wage split for a loan, and the bid state;
- **TIMELINE** — every bid, raise, withdrawal and the resolution, on the day it
  happened;
- **doors** — `FORCE WINNER` and `BLOCK WINDOW`; a block kills the war and vetoes
  that player for **every** buyer that window, and the reason is written on the
  page like any other god press.

A full war — the registry allows six bidders at most — is taller than a phone
screen, so the sheet scrolls inside the standard scroll contract: `RANKED BIDS`,
`TIMELINE` and both doors keep their full width and tap height at 360 dp, and a
door scrolled into view stays pressable rather than only drawn.

A resolved war stays readable in the hub for **7 days** after it closes, then
leaves the band. The lifecycle, both weight matrices and the tunables are pinned
in [DR-20261129-05](dr-20261129-05); the schema, AI and the news kinds shipped
with the war ([Transfers](transfers)).
