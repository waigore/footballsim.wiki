# Registration and associations

A transfer is not complete until the player can be **picked**. Registration is
the eligibility layer, separate from the contract and the deal: per competition,
with squad slots, homegrown and association-trained quotas, and a labour-permit
layer that can leave a signed player ineligible. The screens live in
[UX — Transfer hub](transfer-hub); the three records are
[DR-20261128-23](dr-20261128-23), and the free-agent exception is
[DR-20261128-27](dr-20261128-27).

## Associations

Four associations ship: England (FA), Spain (RFEF), Germany (DFB) and Italy
(FIGC). An association owns its windows, its non-EU cap and its list parameters.

## Windows

The 2026/27 dates are real, per association; a later season's dates are
generated from the defaults and labelled `generated`.

| Association | Summer 2026/27 | Winter 2026/27 |
|-------------|----------------|----------------|
| England (FA) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Spain (RFEF) | 1 July – 1 September 2026 | 2 January – 2 February 2027 |
| Germany (DFB) | 1 July – 1 September 2026 | 1 January – 2 February 2027 |
| Italy (FIGC) | 1 July – 1 September 2026 | 2 January – 2 February 2027 |
| Generated season | 10 June – 1 September | 1 January – 2 February |

- Window state is **derived from the date and the rules**. There is no window
  state table; each deal stores the `window_id` it was signed in — the season and
  the window, `2026-27-summer`.
- A closed window answers with the day it opens, so the hub and the deal
  inspector can name it rather than refuse silently.
- **The Transfer Hub carries the board.** The season's TRANSFERS row opens a
  WINDOWS band, one row per association: `OPEN · CLOSES <day>` while the window
  is open, `CLOSED · OPENS <day>` when it is shut, plus a "the window is closed ·
  opens …" note under the band. It reads `MarketWindows.board(date)`; nothing is
  stored, so the hub cannot disagree with the deal engine.
- The market ticks every calendar date in `(from, to]`, so a window that opens
  and closes between two fixture dates still runs. `market_day` guards a reload,
  and the per-date draw is keyed `(save seed, "market", date, key)`.
- The **buying club's** association window governs a cross-association deal: on
  1 January an English buyer may sign from Spain, and a Spanish buyer may not
  sign from England until 2 January.
- Free agents are registrable outside a window; a deal that moves a fee is
  in-window only ([DR-20261128-27](dr-20261128-27)).
- Stub cup entrants are not market participants.

## Squad lists

Lists are **per competition**, keyed on `competition_id`: the domestic leagues,
the three UEFA competitions now, and each cup when its tie state exists.

| Parameter | Rule |
|-----------|------|
| Slots | 25 per list |
| Homegrown | 8 in a domestic list; 4 association-trained in a UEFA list |
| U21 exemption | a player under 21 consumes no slot |
| Non-EU cap | La Liga 3, Serie A 2, Bundesliga 0, England a GBE-style points check |
| Italy homegrown | 4 club-trained plus 4 association-trained (tunable) |

- **Homegrown:** a seeded player counts as club-trained at his seed club; no
  career history is invented to manufacture a quota.
- **Season one is provisional.** Every contracted player is auto-registered, and
  a club whose squad breaks a quota is marked `provisional`. `provisional` does
  not block play — the alternative was a save where most clubs were illegal on
  day one.
- **Lists freeze at window close.** A registration outside a window is refused.
- **A UEFA list is this list.** The Champions League, Europa League and
  Conference League carry the same 25 slots under their own `competition_id`,
  with four association-trained places and **no non-EU cap** — the cap is an
  association rule and stays on the domestic list. Association-trained means the
  player's association matches the club's; no career history is invented to
  manufacture the quota. A stub entrant has no squad to publish, so its playable
  eleven is registered automatically, and **force never skips a list or a
  permit** ([UEFA club competitions](uefa)).

## Two layers: the list and the permit

| Layer | What it checks | On failure |
|-------|----------------|------------|
| Labour (permit) | a non-EU player's right to work in the association | the player signs and reads `ineligible`; the deal is not voided |
| List (slot) | slots, homegrown, association-trained, non-EU cap | the registration is refused with `list_full`, `homegrown_min` and its siblings |

- A **permit failure never voids a deal.** It signs the player and leaves him
  unselectable, which is the honest reading: he is employed and cannot play.
- Selection filters on registration state. The strongest XI and the match engine
  ignore `pending` and `ineligible` players.
- Registration rows are written by the deal engine with `kind` (permanent or
  loan) and no caps, so loans, clauses and later levels extend the row without
  rewriting the engine.

## Cup-tied

**Deferred.** Cups and Europe are playable, so registration is per competition
from the start, and a player may hold a row for each. Cup-tied — a player who
appeared for another club in a competition being unselectable in it — is a later
rule flip with **no schema change**: `match_event` and `fixture.competition_id`
already give per-competition appearances.

## What the player reads

A club's **SQUAD** block shows slots used, homegrown count, each player's
registration state and any permit flag; the deal inspector's validation
checklist names the list or permit reason a move was refused.

A club that is in Europe also shows a **UEFA list** block under its squad: one
section per competition it entered, headed with the slots used out of 25
(`CHAMPIONS LEAGUE LIST · 18 / 25`), then the list state, the
association-trained count against its floor of four, and every registered player
with whether he is association-trained and whether he is exempt as under 21. The
block reads the same registration rows the deal engine writes, so a player the
list refused reads `INELIGIBLE` there and is passed over by the eleven.

## What landed

The **UEFA list engine** (L9's first slice) registers every continental entrant
at the boot: a real club's whole squad, a stub entrant's playable eleven. The
list states are `registered`, `provisional` (the squad breaks the slot cap on day
one, and still plays), and `ineligible` (a signing the list refused). A signing
past a full list is refused with `list_full`; a god **force** signs him anyway
and leaves him `ineligible`, so the deal completes but the eleven cannot pick
him. Under-21 players take no slot. A refused domestic registration also refuses
the club's UEFA rows, so the two lists cannot disagree about the same signing.

## For agents

- Code: registration rows in the save, the list and permit validators in
  `scripts/sim/market/`, `StrongestXI` and the match-engine filter.
- UEFA list (part of L9): `SquadList` (`scripts/sim/market/squad_list.gd`) reads
  its parameters from `data/market_rules.json` §`list.uefa`, bootstraps the rows
  in `LeagueSeasonBoot`, is consulted by `MarketDealRules.list_check` and writes
  through `MarketDeals._write_registration`. The club page block is
  `WikiTeam.uefa_lists`.
- Windows (L4): `MarketWindows` (`scripts/data/market_windows.gd`) reads
  `data/market_windows.json`; `MarketTick.walk` ticks every calendar date.
  Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- windows --date 2026-09-02`.
- Domestic lists and permits (rest of L9): `MarketEligibility` owns the counts,
  `MarketRegistration` owns the rows, the season-one bootstrap and the window
  freeze; `MarketDealRules.list_check` asks it after the UEFA lists; a permit
  failure writes `ineligible`; `StrongestXI` drops him. The club page block is
  `WikiRegistration`/`WikiTeam`. Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- register --competition PL --inject homegrown_min`
  ([DR-20261128-42](dr-20261128-42)).
- Rules landed by #439; code by #443 (L4), #447 (L8), #448 (L9) and #454 (L17).
