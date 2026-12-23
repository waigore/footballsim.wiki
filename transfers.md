# Transfers (god-mode market)

A save runs a working transfer market across its active associations: every
player holds a contract, every club holds money and a squad list, and clubs buy,
sell and loan beside the season clock. The screens live in
[UX — Transfer hub](transfer-hub); the records and the deal lifecycle are
recorded in [DR-20261128-23](dr-20261128-23).

The market is part of the **world sim**, not a career mode (see §Posture).

## Posture

The player is **god-like over a league, and manages no club**.

- There is no club to manage, no inbox, no tasks and no "my club". The market is
  not a Football Manager career and no surface offers one.
- What god can do is **force**, **block** or **rewrite** a deal while a window is
  open, from the Transfer Hub or a deal's inspector. The verbs are in §God's
  three verbs; the whole matrix is [DR-20261128-28](dr-20261128-28).
- Everything else the market does is **world-sim AI**: clubs value players,
  shortlist and negotiate on their own ([Market AI](market-ai)).
- A deal the player never touches still happens, and a window can pass without
  god's hand on it. Agency is the ability to intervene, not the duty to run a
  squad.

Cup-tied is **live**. Registration stays per competition, and cup-tied is a
selection filter over those rows, not a new registration state
([Registration and associations](registration), [DR-20261129-09](dr-20261129-09)).

## The three records

A move is not one row. Employment, eligibility and the event are separate
records, and only the deal is an event ([DR-20261128-23](dr-20261128-23)):

| Record | Answers | Lives as |
|--------|---------|----------|
| **Contract** | who employs him, for how long, for what wage, on what terms | `player_contract` |
| **Registration** | which competitions he may be picked in, for which club | registration row per `competition_id` |
| **Deal** | what happened between two clubs and when | `deal` with a state and a timeline |
| **War and bid** | who is contesting a player, until when, and at what | `war` and `market_bid` rows; the winner becomes a `deal` ([DR-20261129-05](dr-20261129-05)) |

- **`player.club_id` is the club he is registered to and plays for.** It is what
  the squad, the XI, the scoreline and the encyclopedia read. A loan moves it to
  the loanee; the return restores it.
- **`player_contract.club_id` is the employer.** It is the club that pays his
  wage and owns his registration. During a loan the two differ: the parent keeps
  the contract, the loanee holds the registration.
- Injuries and suspensions (`league_absence`, `league_discipline`) re-home on
  every move, so a mover's absence follows him to his new club. A ban also
  re-scopes when the move leaves its competition: a league ban moves to the new
  club's league, a cup ban to that country's cups, a UEFA ban to any UEFA
  competition; a red or second-yellow ban crosses associations, but a
  yellow-accumulation ban voids on a cross-association move ([Suspensions](suspensions),
  [DR-20261130-05](dr-20261130-05)).
- A move keeps the per-club stat key, so a mid-season mover holds a line for
  each club ([DR-20261128-23](dr-20261128-23)).

**Every player holds one.** A save bootstraps a contract for every player when
it is created, never on load: a wage from his rating and his club's own revenue
anchor, a term of one to four years keyed from `(seed, player_id)`, an option
year on roughly a third of them, and a clause of two years' wages. A club's wage
bill never exceeds 55% of its anchor ([Finances](finances),
[DR-20261128-32](dr-20261128-32)).

## The deal lifecycle

One state machine and one validator pipeline commit every permanent, loan and
free-agent move in a single transaction.

| State | Meaning |
|-------|---------|
| `proposed` | a club has named a target |
| `negotiating` | terms are being exchanged; a rumour may be written |
| `agreed` | both clubs and the player have said yes |
| `clearance_pending` | an association change waits for clearance (1–5 days) |
| `signed` | the contract is signed; the money may move |
| `withdrawn` | a party walked away; nothing moved |
| `failed(reason)` | a validator refused; nothing moved |
| `blocked` | god vetoed it; nothing moved |

`clearance_pending` is optional and only appears on a move between
associations.

**Commit order, in one transaction:** re-validate, move the money, write the
contract, write the registration, write the history, stamp the market day.
`signed` is written inside that transaction, so a rolled-back commit moves no
cash and leaves no `signed` deal. Every write in it is checked: a contract or
registration write that fails rolls the whole commit back. News is a projection
written after commit. ([DR-20261129-04](dr-20261129-04).)

**Validators, in order**, each with a reason code:

1. the window is open, or the free-agent exception applies;
2. the player is still at the from-club and is not in another live deal;
3. the terms are complete;
4. the player consents;
5. the buying club has the cash;
6. the projected annual wage fits the club's `wage_budget`;
7. the buying club passes its FFP check;
8. the acquisition rules the list layer still owns — arrears and the registration gate — never list occupancy or a floor shortfall ([DR-20261130-04](dr-20261130-04));
9. international clearance, where it applies.

The `wage_budget` step is accepted design that lands with
[#598](https://github.com/waigore/footballsim/issues/598); the arrears refusal
is live inside step 8 ([#599](https://github.com/waigore/footballsim/issues/599)):
a move into a club in arrears fails there with reason `arrears`, ahead of the
registration's FFP check, and nothing moves. The list above stays the target
order from [DR-20261129-04](dr-20261129-04), which names the steps at their
position so the pipeline never reshuffles when they land.

**The pipeline is pre-sign.** The DEAL inspector shows these steps live while a
deal is open or terminal, but a `signed` deal reads the recorded seal verdict
instead: it must never re-present seller-membership as a live `not_at_club`
failure just because the player now sits at the buyer. `failed` and `blocked`
deals keep the live checks because no move committed. See
[UX — Transfer hub](transfer-hub#the-deal-inspector).

Money moves **only** on `signed`. A failed clearance leaves every balance
unchanged. A signing that cannot be registered — no slot, a floor shortfall, a
failed permit — still signs the deal and moves the fee, but the player is
written unregistered with the blocking reason and the XI never picks him. The
list ceiling is **not** a validator: a full list never refuses a transfer or a
loan-in ([Registration and associations](registration),
[DR-20261130-04](dr-20261130-04), [DR-20261130-03](dr-20261130-03)).

`signing` is not `playing`: a signed player may still be `pending`,
`ineligible` or `unlisted` on a competition list, and the XI never picks him
then ([Registration and associations](registration)).

## Bidding wars

A **meaningful bid** opens a war instead of sealing a deal: `fee ≥ war.min_fee`
(5m), or a top-6 reputation buyer, or a clause-met bid, or a loan carrying an
obligation. Anything below that keeps the same-day bilateral seal, which is what
keeps about 150 deals a window. The whole contract is
[DR-20261129-05](dr-20261129-05); the properties are
[C-DEAL-03](Market-constraints).

| War state | Meaning |
|-----------|---------|
| `open` | at least one active bid; it closes on the first bidder's window eve |
| `settled` | the seller picked; the winner's deal is materialised and committed |
| `collapsed` | every bid withdrew, or no active bid stood on the eve |
| `blocked` | god vetoed the player for that window |
| `expired` | the eve passed unresolved; a guard state, never a silent drop |

The season settle collapses any war still `open` with reason `season_end`, so a
war never survives into the next season even if its window never reached an eve.

| Bid state | Meaning |
|-----------|---------|
| `active` | standing |
| `withdrawn` | the bidder walked away; nothing moved |
| `lost` | a rival won |
| `won` | picked; the deal is materialised |
| `blocked` | god's block ended the war under it |
| `invalid` | a validator refused it at resolve |

- **Exclusivity is per war, one live war per player.** Open is open-or-join and
  idempotent, so the old "not in another live deal" rule reads as "not in another
  live war" ([DR-20261129-05](dr-20261129-05)). The gate cuts both ways: a live
  war refuses a bilateral seal with `live_war`, and a live deal refuses a new
  war with `live_deal`.
- **The war closes on the first bidder's window eve**, not the seller's: the war
  stores that `window_id` and `closes_on`, a bid from a shut association is
  refused `window_closed` at join, and every bid re-validates its own window at
  resolve. The seller's window is not a gate.
- **Sole bidder after 3 quiet days** is accepted early — no join and no raise for
  three days ends the wait.
- **A clause-met bid settles the next day** unless god blocks it: one day of
  notice is the window god gets.
- **Resolve is one tick:** the seller scores the active bids by
  [the seller matrix](dr-20261129-05), the winner is materialised as a deal and
  commits through the same pipeline, and the losers read `lost` in the same
  transaction. Money moves only in that commit.
- **Caps never degrade.** A club at `max_per_club`, a war at `max_bidders`, or a
  world at `max_live` waits or loses the player; it never falls back to a
  same-day seal.
- A settled war stays readable in the hub for **7 days**
  ([UX — Transfer hub](transfer-hub)).

### War news

Every war event writes one feed row, and the row carries `war_id`, so it opens
that war's sheet rather than a dead end.

| Event | Kind |
|-------|------|
| a bid opens interest | `interest_open` |
| a rival joins, or a bidder raises | `bid_raised` |
| a bidder walks away | `bid_withdrawn` |
| the seller picks a winner | `war_resolved` |
| the war dies with no active bid | `war_collapsed` |
| god vetoes the player for the window | `war_blocked` |
| god forces a winner | `forced` (the ordinary forced-signing voice) |

- **One headline per event.** A war row is keyed `war_id|kind|bidder_id`; while
  a deal carries `war_id`, the plain `rumour` and `signed` rows are suppressed,
  so a resolved war reads once instead of as a war line and a deal line.
- **The Continue digest** lists the day's headlines plus one row per still-open
  war (kind `war_live`, never stored), newest activity first, so interest opened
  days ago stays visible until it settles. Rows stay inside the 500-row season
  cap and the usual prune.

### Interest News sagas

Interest News (the followed-club inbox) presents one card per transfer saga with
dated plain-English stages instead of separate milestone tiles. A saga key is
`war|war_id` when the deal carries a war id, otherwise `deal|deal_id`; a war
deal's `UNREGISTERED` registration stage joins the war card rather than opening
a sibling deal card. Registration news is deduped per saga key, so two failing
deals for the same player and club each keep their own failure stage. When a
war deal clears from `clearance_pending` to `signed`, the saga emits a
`Cleared and signed — move completed` stage. No backfill is done for older
club-only `UNREGISTERED` rows; they stay orphan one-stage cards. Loan event
kinds stay out of saga scope in v1. `Live Interest` on the transfer hub is
unchanged. The UI is [UX — League season](ux/league-season#toi-news-saga-cards)
and the record is [DR-20261215-01](dr-20261215-01).

## Free agents

A player whose contract has ended is a free agent the day after his `end_date`.
He may be **registered outside a window** — that is the free-agent exception
([DR-20261128-27](dr-20261128-27)). A deal that moves a fee is in-window only.
A free-agent signing runs the same validator pipeline with the window check
satisfied by the exception.

The **end-of-season review** decides who reaches that point. An expiring player
is kept if he is one of his club's eleven highest rated or above his
competition's median rating: an option year is exercised first (+10% wage, one
year), otherwise the club renews him on a two-year term at the same wage. When
the +10% step would pass the club's `wage_budget`, the option still extends the
term but the wage stays where it is ([DR-20261129-06](dr-20261129-06)). God may
force or decline an option, and a declined contract expires even if the club
wanted him ([DR-20261128-32](dr-20261128-32)).

## Loans

A loan is a **temporary registration**: the parent keeps the contract, the
loanee holds `player.club_id`, and the return restores both.

| Term | Rule |
|------|------|
| Dates | start and end, inside a window |
| Wage split | the two ledger shares sum exactly to the weekly wage; the parent pays the remainder |
| Fee | optional |
| Buy term | **obligation**, **option** or **none**, each at a pre-agreed buy fee |
| Caps | 6 in, 6 out, 2 from any one club per season (tunable); a [club link](feeder-structures) may raise the pair cap to its own ceiling (at most 4) |
| Obligation triggers | `appearances_n`, `club_promoted`, `league_position`, `season_end` |

**Three buy terms** ([DR-20261130-08](dr-20261130-08)):

- **obligation** — when its trigger fires, conversion is automatic through the
  permanent path. It commits even if the loanee's cash goes negative; the FFP and
  embargo consequence follows.
- **option** — never auto-fires from a trigger alone. It converts only when god
  exercises it by hand, or the market AI elects to buy on a market day while the
  loan is active. The AI buys when the loanee club has a positive need for the
  man's position group (the same severity read used for permanent bids) **and**
  can meet the fee under normal cash and FFP rules — an option gets **no**
  obligation cash or FFP skip. Flat need or an unaffordable fee leaves the option
  alone ([Market AI](market-ai)).
- **none** — no buy path.

**What each obligation trigger measures** (obligations only; ignored on an
option):

| Trigger | Fires when |
|---------|-----------|
| `appearances_n` | the man's current-season `apps` for the **loanee club only**, summed across every competition that club plays, reach `n` (minimum 1). A pitch entry is a start or a used substitute; unused bench and friendlies never count. |
| `league_position` | the loanee's **domestic league has no unplayed fixtures left** and his final table place is `≤ n`. A mid-season climb never converts. |
| `club_promoted` | the season settle records that club **promoted** into a higher tier (after its play-off or play-out). A live table place alone never fires it. |
| `season_end` | the loanee's **domestic league has no unplayed fixtures left**. It does not wait for every other competition in the save. |

- The same window, registration and clearance gates apply as for a permanent
  move; an obligation skips window, cash and FFP, an option pays both.
- A loan ends on its **agreed end date**, or at the **season end** when that is
  earlier. A loanee whose club has no games left stays until his date, as in
  real football; the old "no fixtures left" clock is gone
  ([DR-20261130-06](dr-20261130-06)).
- Each market day a live buy-out is settled **before** the return: if the
  obligation signs, the loan converts and does not return; a buy-out that fails
  (list or arrears) does not block the return that day. An option the AI buys
  converts the same way.
- **God can recall** an active loan on any date, with no window. Recall runs the
  ordinary return path — the loanee registration closes, the parent and the
  player's club are restored, history is written, the wage split stops that day —
  and stamps a god reason on the loan, so the recalled man can play for his
  parent straight away. A recall is **refused while a compulsory buy is live**
  (god uses the hand trigger or the EXERCISE door when a buy-out is the intent);
  an optional buy does not fire on a recall. The door is on
  [UX — Transfer hub](transfer-hub).
- **No AI recall:** a parent club run by the computer waits for the natural end
  (but it may exercise an option by need, above).
- **No sale through the parent while the loan is live:** a deal naming the
  parent as seller is refused `not_at_club`. This is a simplification — real
  clubs can sell a loaned player; recall, or wait, then sell.
- A returned loan reopens that club's **in, out and pair slots** for the rest of
  the season, matching FIFA's "at any given time" cap. The cap numbers do not
  change here.

## Clauses, sell-ons, agents and solidarity

| Term | Rule |
|------|------|
| Release clause | a fee at or above the clause signs **without seller consent**, when the buyer can register and the window is open; god may still force consent |
| Sell-on | a share of the next permanent sale goes to the former club; the buyer pays gross and the seller distributes. Young upward sales carry one by default ([pipelines](#south-america--europe-pipelines-dr-20261223-04)), and a club never pays a sell-on to the club buying from it |
| Agent fee | a ledger cost on the deal |
| Signing bonus | a contract cost, paid on `signed` |
| Solidarity | 5% of the fee spread over `player_history` spells aged 12–23 |
| Training compensation | a flat age-band fee on a first professional move |

Seeded players have no history, so `homegrown_club_id` is the seed club and
solidarity is meaningful only for youth-generated players. No career history is
invented to make the arithmetic look older.

## International clearance

- Clearance applies **only** to a move between associations (England, Spain,
  Germany, Italy). A domestic move never enters it.
- Agree is allowed only while the buying association's window is open. After the
  clubs agree, the deal pends for a **deterministic 1–5 days**, keyed by the
  deal; the registration row reads `pending`. Cash, the contract and `signed`
  stay frozen until a later seal commits.
- **The window is checked when clearance starts, not when it finishes.** On the
  clear day the deal resolves once, and the buying window is **not** re-checked:
  a deal agreed on the last window day may still clear and seal after the window
  has shut. A successful clear seals through the ordinary commit that same day.
- One deterministic refuse, at the published fail share, fails the deal with
  `NO CLEARANCE`, closes the pending row and moves nothing.
- God may **block** the pending deal (the usual veto, nothing moves) or
  **force** it: force ends the wait the same day, skips the random refuse and
  seals through the force matrix, and never re-imposes a closed window on a deal
  that entered in-window. A failing list still lands `signed` and `ineligible`.
  **Rewrite** re-runs the pipeline as today.
- The deal inspector and the player's transfer block read
  `CLEARANCE · CLEARS <day>` while pending. A refuse reads `NO CLEARANCE` on the
  deal and the timeline. Agree attempted with a shut window still reads
  `WINDOW CLOSED` — that is an enter failure, not a late-clear failure.
- There is no FIFA TMS screen: clearance is a state on the deal and one line on
  the inspector. Dates and failure rates are data-driven.

## God's three verbs

| Check | Normal | Obligation | Force |
|-------|--------|------------|-------|
| window | refuse | skip | **refuse** (skip when the deal already cleared in-window) |
| club | refuse | player must be at the loanee | refuse |
| terms | refuse | refuse | refuse |
| consent | refuse | skip | skip |
| cash | refuse | skip | skip |
| wage_budget | refuse | skip | skip + stamp |
| ffp | refuse | skip | skip + stamp |
| list | refuse | refuse | signed + `ineligible` |
| arrears | refuse | refuse | skip + stamp |
| clearance wait | resolve on `clears_on` | skip | **end now, skip the refuse** |

The `wage_budget` row ([DR-20261129-06](dr-20261129-06)) and the `arrears` row
([DR-20261129-07](dr-20261129-07)) are live; every other row is live today. The predicates behind them are tracked on
[Market constraints](Market-constraints). A completeness top-up (a squad below
eleven) signs with the `completeness` note instead of being refused, so the gate
can never leave a club unable to field a side.

**Force** is the only verb that skips a check to sign; **block** kills the
instance and records a veto for this player and buyer this window; **rewrite**
re-runs the whole pipeline. A force can never bypass the window, and a list
failure still signs but leaves the player `ineligible`. The whole matrix is
[DR-20261128-28](dr-20261128-28); the atomicity that binds it is
[DR-20261129-04](dr-20261129-04). A closed
window disables the panel with the reason and the opening date; it is never a
silent no-op. The matrix is [DR-20261128-28](dr-20261128-28).

### God's verbs on a war

While a war is open, god holds two:

| Verb | Effect | Still refused |
|------|--------|---------------|
| **force winner** | picks a bidder and materialises his bid as the deal; the commit runs the normal pipeline | the window, and the list checks — a forced signing may still land `ineligible`; force never clears a permit |
| **block window** | kills the war and records a **player-level veto for that window for every buyer**, not just the bidders | nothing is signed under it, and a clause sale cannot slip through the next day |

- **The force floor is intact.** Force never skips the window and never picks the
  player for a list: a force winner is still refused `window_closed`, and a
  forced signing with a failing list check signs and reads `ineligible`.
- A block is a **player-level veto for the window**, not a per-buyer one: that is
  the difference from the deal-level `block`, whose veto is scoped
  `(player, buyer, window)`.
- Both verbs are recorded on the war's timeline, and a resolved war stays
  readable in the hub for 7 days ([UX — Transfer hub](transfer-hub)).

## Cup-tied and the lists

- Registration is **per competition** from the first season: domestic leagues,
  UCL, UEL and UECL now, and each cup when its tie state exists.
- Cup-tied is **live**: appearances are recorded from pitch entry
  (`fixture.competition_id` with `match_event`), and the strongest XI and engine
  skip a barred player. The deal inspector names `cup_tied` as information, never
  a refusal; force never clears it. The rules are on
  [Registration and associations](registration) §Cup-tied.
- A UEFA List A reopens after the league phase for a subsequent registration
  until 4 February, taking up to three new names; the cup-tied exception needs
  the player actually on that list after the subsequent submission, not merely
  signed after the phase ([Registration and associations](registration)
  §Squad lists, [DR-20261130-07](dr-20261130-07)).
- Squad-list parameters, homegrown, association-trained, the nationality table
  and permits are on
  [Registration and associations](registration).

## South America → Europe pipelines (DR-20261223-04)

- **Default sell-on.** A player aged 22 or under bought from the buyer's
  linked feeder carries the link's sell-on rate. An unlinked South America →
  Europe sale carries a seeded 10%, 15% or 20%. Other sales carry none.
- **Buy-and-loan-back.** When a European club buys a South American aged 17 to
  20 who is under 18 or rated below the median of the buyer's senior squad, the
  sale and a return
  loan to the seller commit together, or not at all: if the loan is refused
  (for example by a loan cap), the whole sale rolls back. The buyer keeps the
  only contract and pays the whole wage. The loan ends at the selling league's
  season end (early to mid December in South America), or on the 18th
  birthday for an under-18 if that is later, never less than 28 or more than
  330 days after signing. It is the one loan that is not cut short at the
  season end. The player is registered at the seller until it ends. A sale won
  in a transfer war gets the same check when the war settles.
- **FORCE BUY + LOAN BACK.** On a live permanent deal, god can force the sale
  and loan the player straight back to the seller. It follows the force column
  above, so it still needs an open window.
- **Deal sheet.** A loan-back deal shows "LOANED BACK TO *club* UNTIL *date*"
  under its verdict, then "LOAN-BACK TO *club* ENDED · NOW WITH THE BUYER".
- Development loans and the prospect track are on [Market AI](market-ai);
  the residency clock is on [Registration](registration).

## First option

A [club link](feeder-structures) with **first option** on (affiliations by
default) gives the parent club first refusal on the feeder's players
([DR-20261222-06](dr-20261222-06)).

- When a war opens, or another club joins one, for a player at that feeder,
  the parent bids the current leading fee on the buyer's terms, provided it has
  the cash. This happens once per war.
- Before the war resolves, the parent raises its bid to the current lead again
  if it can pay.
- When the seller ranks bids, a parent bid level with the best rival bid comes
  first. A lower parent bid gets no help.
- The war log records a `first_option` event, and Interest News shows the
  parent's bid with the FIRST OPTION reason.
- The parent never matches its own bid, and the option does nothing when the
  parent is itself the buyer.

## What the market does not do

- **Academy players are not for sale.** Youth stage in a separate academy roster
  with no senior contract, registration or market entry until promoted; a deal or
  loan targeting an academy player is refused with `academy_player`
  ([Player development](player-development), [DR-20261208-07](dr-20261208-07)).
- **No live FX.** One pound base unit; display currency is a setting, not a rate
  movement ([Finances](finances), [DR-20261128-24](dr-20261128-24)).
- **No UEFA financial rule set.** FFP is domestic only
  ([Finances](finances), [DR-20261128-29](dr-20261128-29)).
- **No mid-season seed refresh, no pre-theme save migration.** The schema
  arrives in new saves only ([DR-20261128-30](dr-20261128-30)).

## For agents

- Code: `scripts/sim/market/` (one verb per subsystem), `scripts/data/market_*`;
  UI sheets under `scripts/ui/market_*`.
- Rules landed by #439; code by #440–#454 and #473.
- Sandbox contract: [DR-20261128-31](dr-20261128-31).
- Each refusal is a **reason code** the inspector and the player page print:
  `window_closed`, `not_at_club`, `live_deal`, `live_war`, `terms_incomplete`,
  `refused_consent`, `no_cash`, `wage_budget`, `arrears`, `ffp`, `list_refused`,
  `list_full`, `homegrown_min`, `association_trained_min`, `italy_club_min`,
  `italy_association_min`, `non_eu_cap`, `no_non_eu_place`, `no_clearance`,
  `god_blocked`. A code is stable; the sentence around it is copy. `permit` is
  **not** a refusal code: it is the registration verdict and never stops a deal
  ([DR-20261130-03](dr-20261130-03)).
- Shipped in L5 (#444): the `deal` and `player_registration` rows, the state
  machine, the validator pipeline, the one-transaction commit, the clearance
  wait, god's three verbs through the same engine, the player page's TRANSFER
  block and `market_sim deal`.
- Shipped in L6 (#445): the `player_loan` row, the wage split, the 6/6/2 caps,
  the four obligation triggers through the permanent path, the return with its
  history and re-home, and `market_sim loan`.
- Shipped with #730: the end date plus season-end backstop, buy-out before
  return, the god recall with its obligation refusal and god reason, the refused
  parent sale, and caps reopening on return ([DR-20261130-06](dr-20261130-06)).
- Shipped in L7 (#446): release-clause consent, sell-on, agent and bonus costs,
  solidarity over youth spells, training compensation on a first move,
  `homegrown_club_id` as the seed club and `market_sim clauses`.
- Shipped in L8 (#447): clearance as `clearance_pending` with a `pending`
  registration, the buying-association window-close failure, a deterministic
  length and outcome, and `market_sim clearance`. The list check always passes
  until #448.
- Shipped with #599: `club_finance.in_arrears` written by the month tick, the
  `arrears` refusal in the registration gate (ahead of FFP) and at the deal's
  list step, the completeness exemption, the durable `arrears_override` stamp on
  a forced signing, the club page's IN ARREARS line and
  `market_sim ledger --arrears` ([DR-20261129-07](dr-20261129-07)).
- Shipped with #775: FFP sanctions are spelled end to end — six points from the
  `deduction_points` knob, judged once at the season settle (after prize/TV and
  the division moves, before the season index moves), one row per breach season,
  booked into the domestic league the club now plays and applied there once at
  the next table start; a recovery before settle voids the row; god's confirm-once
  **CLEAR PENDING** voids an unapplied row in place (`voided`, `voided_on`, `god`)
  without lifting a live embargo; and MARKET NEWS writes one club-only line per
  state change (`ffp_embargo`, `ffp_lift`, `ffp_book`, `ffp_clear`) opening the
  club page ([Finances](finances), [DR-20261201-02](dr-20261201-02)).

## South American calendar-year windows (DR-20261222-02)

All ten CONMEBOL associations (`BRA`, `ARG`, `BOL`, `CHI`, `COL`, `ECU`, `PAR`, `PER`, `URU`, `VEN`) use a calendar-year rhythm: primary pre-season window (`01-05` to `03-31`) and mid-season window (`07-01` to `09-02`).
