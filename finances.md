# Finances

Every club holds cash, a reputation and a ledger: every movement of money in the
market is a row, and nothing moves by a side effect. The screens live in
[UX — Transfer hub](transfer-hub). Currency display and the FFP measure are
recorded in [DR-20261128-24](dr-20261128-24) and
[DR-20261128-29](dr-20261128-29); the Settings currency switch is
[DR-20261224-06](dr-20261224-06).

## One pound, four displays

Money is stored in **one base unit: the pound**, as integer amounts. There is no
per-club or per-association currency and no live exchange rate.

| Setting | Value |
|---------|-------|
| Stored unit | GBP, integer |
| Display | a global app-wide setting: GBP (default), EUR, USD, AUD |
| Fixed rates | `1 GBP = EUR 1.17 = USD 1.27 = AUD 2.00`, from `data/market_rules.json` |
| Where the setting lives | `Prefs` — `user://prefs.cfg`, section `ui`, key `currency` |

- Display converts at render: one decimal of millions at or above 1m, whole
  thousands below, ledger lines in whole units. Historical lines re-display at
  the current setting; a stored amount never changes.
- **Input** — god enters fees, wages, bonuses and clauses in the selected
  currency. The value converts once to base units, rounded half-up, and the deal
  records the entered amount, its currency and the rate.
- **Rules stay in pounds.** FFP thresholds, wage budgets, valuation bands and
  prize money are evaluated in pounds, so compliance is identical in all four
  settings. The display setting can never make a club compliant.
- **Where the player switches it** — `Main menu → Settings` carries a
  `CURRENCY` row below `MATCH VIEW`, with one segment per configured code in
  default-first order: `£ GBP`, `€ EUR`, `$ USD`, `A$ AUD` (generated from
  `data/market_rules.json`, never a hard-coded list). The active code is gold;
  clicking or tapping another segment writes only `ui/currency` and re-renders
  every money surface at the new setting. Nothing stored moves. Club pages no
  longer carry a currency row in their FINANCES block
  ([DR-20261224-06](dr-20261224-06)).

## Club finance

`club_finance`, one row per club:

| Column | Meaning |
|--------|---------|
| `cash` | spendable balance, in pounds |
| `reputation` | 0–100; recomputed at rollover from tier, capacity and last place |
| `revenue_base` | the club's season revenue anchor |
| `wage_budget` | the season wage ceiling |
| `in_arrears` | 1 while the club's cash sat below zero at the last month tick |
| `updated_on` | the market day the row was written |

Reputation drives valuation, wages, youth quality and the FFP base. A club's
`cash` and `wage_budget` bind every deal: **a deal that would need more cash than
a club holds fails its cash validator**, and **a deal whose projected annual wage
bill would pass `wage_budget` fails its wage-budget validator** with reason code
`wage_budget` ([DR-20261129-06](dr-20261129-06)).

The projected bill is the club's active bill, minus that player's own wage where
the club already holds him, plus the new weekly wage × 52. God **force** signs
through it and stamps `wage_budget_override` on the deal's timeline; obligations
and a completeness top-up (a squad below eleven) skip the check. A club at its
ceiling therefore sells before it buys — the printed number is the ceiling it
really is, not a label.

## Arrears

A club whose cash is **below zero after a month tick** is **IN ARREARS**
(`club_finance.in_arrears`). The flag is written in the same transaction as the
month's commercial and wage lines, so it always agrees with the cash that tick
posted; the first tick with `cash >= 0` clears it.

- **One consequence:** an incoming registration is refused with reason code
  `arrears`, ahead of the FFP check, for as long as the flag is set. A deal
  fails at its list step with `arrears` and nothing moves.
- **Exempt:** the squad-completeness top-up — a club is never stranded by a
  market it did not win, so a top-up that owes nothing also skips the cash
  validator — and **force**, which signs and stamps `god = force` plus one
  `deal_event` row with reason `arrears_override` inside the commit transaction.
- **Obligations are not exempt:** a loan conversion still refuses `arrears`
  unless it is forced. **Renewals stay allowed** — they are not registrations.
- **No points deduction.** FFP owns that sanction. The repair is the market:
  sell, or sell under force.
- The club page's FINANCES block reads **IN ARREARS** with the shortfall beside
  the cash line.

([DR-20261129-07](dr-20261129-07); predicates `C-ARREARS-01` and `C-ARREARS-02`.)

## Revenue

| Source | Rule |
|--------|------|
| Gate | capacity × attendance factor (0.92 base, ±0.06 by form) × tier ticket price |
| Commercial | a monthly sum |
| Prize | one line per crown, on the shape that competition pays by (below) |

## Prize by competition

Every competition that crowns a winner pays prize money, and each payment is
**one `kind=prize` ledger line** whose counterparty names the competition and the
place or round it paid for: `PL:1` for a league place, `FAC:R4` for a cup round,
`FAC:champion` for the cup itself, `UCL:place:7`, `UCL:win:<fixture>`,
`UCL:R16`. There is no separate competition TV line; the pool is the whole
payment ([DR-20261129-08](dr-20261129-08); predicates `C-PRIZE-01` and
`C-PRIZE-02`).

| Shape | Pays | When |
|-------|------|------|
| Domestic league | place curve `pool × (0.5 + 0.5 × (clubs − place + 1) / clubs)` | season end, at the rollover |
| Domestic cup and supercup | a round pot split between the clubs that played the round, plus the champion share | the day the round settles |
| UEFA | league-phase place curve, a per-win bonus after each league-phase win, a pot per knockout round | phase end, per result, and each round's settle |
| CONMEBOL | a group-win bonus in the Libertadores and Sudamericana, a pot per knockout round, and the Recopa winner and runner-up share | per group result, each round's settle, and the Recopa final |

Brazil's and Argentina's league place curves and their cups' round pots live in
`data/market_rules.json` beside the European ones, in **pounds** like every other
amount ([CONMEBOL club competitions](conmebol),
[DR-20261204-01](dr-20261204-01)).

Pools, the cup round weight and the UEFA place pool, win bonus and knockout pots
all live in `data/market_rules.json` §`prize` as balance knobs. `LL2` has its own
named pool instead of the default. A crown pays once: the settle hooks are
idempotent on club, counterparty and season, so replaying a round or reopening a
save never books a second line.

Bootstrap puts opening cash at **15% of `revenue_base` plus projected prize**,
and every club's wage bill at **or under 55% of revenue**. No club opens in
breach ([DR-20261128-26](dr-20261128-26)). It runs in the save's first write,
beside the contracts, so a new save is funded before its first fixture; the
shipped seed itself is never rewritten. Until the ledger owns
`revenue_base`, the anchor is the club's own stadium arithmetic —
`capacity × home fixtures × tier ticket price × tier multiplier`, from
`data/market_rules.json` ([DR-20261128-32](dr-20261128-32)).

## The ledger

`club_ledger`, one row per movement, season-scoped:

| Column | Meaning |
|--------|---------|
| `season_index` | which season the line belongs to |
| `date` | the market day |
| `kind` | `gate`, `commercial`, `prize`, `fee`, `wage`, `agent`, `solidarity`, `training`, `ffp`, `affiliation` |
| `amount` | signed, in pounds |
| `counterparty` | the other club, association or the league |
| `player`, `deal` | the subject, where the line has one |

- Volume is about **9k rows per season**; there is no pruning before roughly 20
  seasons.
- **Amortisation** is the fee spread across the contract's seasons on the
  buyer's books, and it is not a cash movement. A fee F over N years posts N
  slices: `floor(F/N)` for each of the first `N-1` seasons and
  `F - (N-1)·floor(F/N)` for the last, so the slices sum to exactly F. The first
  slice posts in the deal's own season, not the season the save happens to be
  in, and each later season boundary posts the next slice once. A permanent sale
  or release stops the schedule: the unposted slices are voided and the remaining
  book value is written off once in the disposal season, so the deal totals
  exactly F over its life. There is no proration in v1 — a January signing takes
  a full slice in its signing season. ([DR-20261129-04](dr-20261129-04).)
- A wage line is written each market day for each player's share; a loan writes
  two lines that sum to the weekly wage.

## FFP

A domestic rolling **three-year** test. A club's measure is

    football earnings = revenue − wages − amortisation − agent fees

- Per-association thresholds and rolling-year parameters.
- Each `club_ledger.kind` is total and single-valued against the measure:
  `gate`, `commercial` and `prize` are revenue; `wage` is a cost; `agent` (which
  also carries the signing bonus today) is a cost; `fee`, `sell_on`,
  `solidarity`, `training`, `ffp` and `affiliation` are capital and sit outside the measure;
  `amortisation` is a cost. The assignment is the rules decision recorded in
  [DR-20261129-04](dr-20261129-04), not a code shortcut.
- **The commit test costs the deal the way it posts**: the annual amortisation
  of the fee, the wage bill ×52, the agent fee, the signing bonus, and the
  solidarity and training shares. A deal with no fee and a £5m bonus is costed
  at £5m, so nothing the deal posts can slip through the headroom gate; the
  measure above is unchanged and still treats the capital kinds as capital.
  ([Market constraints](Market-constraints): `C-FFP-02`, `C-FFP-03`.)
- **Domestic only.** UEFA entrants are not assessed against a UEFA rule set
  ([DR-20261128-29](dr-20261128-29)).
- **Two sanctions:** an embargo that refuses incoming registrations (`ffp`)
  while the club is non-compliant, and a **six-point** deduction booked in
  `season_penalty` and applied once at the next table start. The six is the
  published `deduction_points` knob, not a literal.
- **When the points book.** A breach is judged **once at the season settle /
  FFP sanctions step**, after the settle has paid the final prize and TV money
  and moved promotion and relegation, and before the season index moves. That
  step reads the season that just ended and books one row for the **next**
  season. A club that recovers before settle books nothing, and any unapplied
  row a month tick left behind is voided; a mid-season dip that heals leaves no
  phantom −6, and a club whose prize money clears the line is not punished. The
  month tick keeps the embargo live but never books.
- **One row per breach season.** A second consecutive breach books another six
  for the season after; rows never stack inside one target season. The book step
  is idempotent — a breach gets one refreshed row, a compliant club has its
  next-season row voided — so a pending row exists exactly when the club was in
  breach at the last settle.
- **Which table.** Points land on the club's **domestic league** for that save;
  cups and UEFA never take the hit. The row follows the club: it is booked
  against the league it is in once the settle has moved it, and at the target
  season's table start it is applied to the club's current domestic league
  (re-pointing the row if two disagree), so a promoted or relegated club starts
  the league it plays on −6. A deduction never lands in a table the club is not
  in; a club with no active domestic league keeps the row unapplied.
- **Apply once.** At that next season's table start the pending row applies once
  and survives every recompute.
- **God can clear a pending row.** The FINANCES block offers a confirm-once
  **CLEAR PENDING** that voids one unapplied row **in place** (`voided`,
  `voided_on`, `god`), so a reload cannot resurrect it and the same breach season
  cannot re-book. Clearing never lifts a live embargo — repairing headroom is
  still how registrations reopen — and a club still in breach at the next settle
  books the season after.
- **Season one is monitored only**: no club is sanctioned in its first season,
  even one above a threshold.
- Checks run at deal commit, at each window open, at each month tick, at the
  settle book step and once after the rollover. A blocked deal names FFP and its
  reason code; the finance sheet shows the same headroom the commit check uses.
  MARKET NEWS writes one club-only line per FFP state change — embargo start,
  embargo lift, the settle book, and god's clear — each opening the club page.
  The last state is remembered in `club_finance.ffp_state` (`<season>:<state>`);
  the team page never reads it and always derives the live state.

## What the player reads

The club's **FINANCES** block shows cash, wage bill, FFP headroom, reputation and
the ledger tail, plus **IN ARREARS**
and the shortfall while the flag is set. The block carries no currency switch;
the display currency is chosen in `Main menu → Settings`. While a club is over
the line it adds
**EMBARGO · HEADROOM <amount>**; after a book and before apply it adds
**PENDING −<points> · NEXT SEASON** and a **CLEAR PENDING** door (both rows
appear when both are true, embargo first). The deal inspector
itemises the fee, agent fee, signing bonus, sell-on and solidarity shares; the
league podium names the prize each crown actually paid — the league champion's
place money beside its points, a cup's champion share on its honours line, a
continental winner's total on its row — and a competition that paid nothing shows
no money at all.

## What finances do not do

- No share prices, no stadium building, no sponsorship negotiation, no owner
  board. Money is a constraint on the market, not a management game.
- No live FX and no per-club currency.
- No UEFA financial rule set, and no FFP sanction inside a club's first season.

## For agents

- Code: `club_finance`/`club_ledger` in the save, the revenue and amortisation
  stubs under `scripts/sim/market/`, the currency formatter in `scripts/data/`.
- Rules landed by #439; code by #442 (L3), #449 (L10) and their siblings.
- Shipped in L3 (#442): the opening envelope, gate and month stubs, the prize
  and TV curve at rollover, amortisation, the four-currency display and the club
  page's FINANCES block.
- Shipped in L4 (#597): prize by competition — the league place curve without a
  TV twin line, cup and supercup round pots plus the champion share paid as each
  round settles, and UEFA place, per-win bonus and knockout pots. Code:
  `scripts/sim/market/market_prize.gd` owns every amount from the rules data,
  `scripts/sim/league/league_prize_settle.gd` owns the shape and the participant
  list. Isolated run: `tools/market_sim.sh prize`.
- Shipped in L10 (#449): the rolling three-year measure is the finance sheet's
  headroom and the commit check's value; per-association allowed loss; the
  embargo on incoming registrations; the `season_penalty` deduction applied once
  at the next table start. Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- ffp --inject deduction`
  ([DR-20261128-41](dr-20261128-41)).

## CONMEBOL prize money (DR-20261222-02)

Copa Libertadores, Copa Sudamericana, and Recopa Sudamericana pay dedicated prize money from `data/market_rules.json` (`prize.conmebol`): group-stage participation per club, group-stage win bonuses per match, knockout round pots split among participants, and a champion bonus on completion of the final. Each payout is idempotent per club, counterparty tag, and season (`C-CONM-09`).

## Australian salary cap, AUD display and windows (DR-20261222-03)

- **Fixed AUD conversion:** `1 GBP = AUD 2.00` in `data/market_rules.json` (`A$3,000,000 = £1,500,000` exact integer pounds, zero rounding drift). `AUD` (`A$`) joins `GBP / EUR / USD` in the Settings `CURRENCY` row while stored ledger amounts stay in GBP. The `ALM` salary-cap line always renders the statutory `A$3.0M` ceiling and A$ headroom regardless of global display currency.
- **A$3.0m hard cap + 1 marquee:** Enforced at the registration layer ([Registration and associations](registration)) separately from `club_finance.wage_budget` (`C-WAGE-01`). All other salary-cap concessions are removed. Seeded `ALM` clubs open compliant at or under `£1,500,000` net of 1 marquee. Over-cap signings land unregistered (`salary_cap`) rather than refused as deals; persistent breaches at season settle book a **−6 pt** next-season penalty.
- **Champions bonus:** Regular-season league prize money pays by final regular-season rank at settle; the Grand Final winner earns an additional Champions bonus (20% of the league pool) when `FINALS_GF` settles.
- **Transfer windows (Football Australia):** `24 June – 15 September 2026` and `12 January – 8 February 2027` (same month-days in generated seasons); free agents any time.

## Custom club finances (DR-20261222-04)

A [custom club](custom-clubs) placed in a save starts from the same formulas as
seeded clubs, worked out for the league it joins: revenue base is the normal
revenue for its stadium size times its stature's revenue scale (Minnow 0.65×,
Modest 0.85×, Established 1.00×, Contender 1.15×, Giant 1.35×). Wage budget,
opening cash and reputation follow from that revenue base by the normal rules.
Optional finance overrides are set when placing the club into a league or
custom competition slot, never on the club file: a filled override replaces its
figure exactly and an empty one uses the league's computed default. Opening
contracts share out the club's final wage budget. From the first rollover the
club is treated like any other club ([DR-20261225-04](dr-20261225-04)).

## Affiliation retainers (DR-20261222-06)

An active strategic affiliation ([Feeder structures](feeder-structures)) pays
its annual fee at each season rollover: one `affiliation` line on the parent
(minus the fee, counterparty the feeder) and one on the feeder (plus the fee,
counterparty the parent). The pair posts at most once per season, the two lines
cancel out, and neither line carries a deal. Retainers are capital, so they sit
outside the FFP measure. A computer-made affiliation whose parent cannot afford
the fee ends at that rollover instead of paying ([Feeder network
constraints](feeder-network-constraints): `C-FEED-02`).

## Japanese prize pools, windows and query ceilings (DR-20261222-07)

- **Prize pools** (in `data/market_rules.json` §`prize`, stored in pounds like
  every other amount; there is no yen display in v1):

  | Competition | Pool |
  |-------------|-----:|
  | J1 League (`J1L`) | £20,000,000 |
  | J2 League (`J2L`) | £4,000,000 |
  | Emperor's Cup (`EMPC`) | £2,000,000 |
  | Levain Cup (`LEVC`) | £1,500,000 |

  The leagues pay by the normal place curve at the rollover; the cups pay a
  round pot and a champion share like every other domestic cup. The J1
  Promotion Play-offs pay no prize. Asian places are live and pay AFC prize
  money (§AFC prize money).
- **Transfer windows (Japan):** 29 June – 16 September 2026 and 1 February –
  3 March 2027 (same month-days in generated seasons); free agents any time.
- **Query-ceiling allowance:** adding Japan may raise the measured cold-open
  query count of the catalogue-wide surfaces (`wiki:cup`, `league:cup`,
  `league:bracket`, `league:cup_draw`, `league:cups`, `league:rules`,
  `league:setup`, `league:wizard`, `wiki:league`, `wiki:team`) by **at most
  +30**, only where actually measured. The tier-2 sweep then ratchets each
  surface back to measured + 2, and every surface at 0 must stay at 0.

## South Korean prize pools, windows and query ceilings (DR-20261222-08)

- **Prize pools** (in `data/market_rules.json` §`prize`, stored in pounds; there
  is no won display in v1):

  | Competition | Pool |
  |-------------|-----:|
  | K League 1 (`KL1`) | £8,000,000 |
  | K League 2 (`KL2`) | £1,500,000 |
  | Korea Cup (`KORC`) | £800,000 |

  The leagues pay by the normal place curve at the December rollover, reading
  the final K League 1 order (Final A 1st–6th, Final B 7th–12th). The Korea Cup
  pays a round pot and a champion share like every other domestic cup. The
  play-offs pay no prize; Asian places are live and pay AFC prize money
  (§AFC prize money).
- **Transfer windows (South Korea):** 1 January – 26 March and 20 June – 20
  July, inside one calendar year (same month-days every year); free agents any
  time.
- **Query-ceiling allowance:** adding South Korea may raise the measured
  cold-open query count of the catalogue-wide surfaces (`wiki:cup`,
  `league:cup`, `league:bracket`, `league:cup_draw`, `league:cups`,
  `league:rules`, `league:setup`, `league:wizard`, `wiki:league`, `wiki:team`)
  by **at most +30**, only where actually measured. The tier-2 sweep then
  ratchets each surface back to measured + 2, and every surface at 0 must stay
  at 0.

## Danish prize pools, market knobs and windows (DR-20261223-01)

- **Prize pools** (in `data/market_rules.json` §`prize`, stored in pounds like
  every other amount; there is no krone display in v1):

  | Competition | Pool |
  |-------------|-----:|
  | 3F Superliga (`DSL`) | £16,000,000 |
  | Betinia Liga (`DSL2`) | £2,000,000 |
  | DBU Pokalen (`DBP`) | £1,500,000 |

  The leagues pay by the normal place curve at the rollover, reading the
  band-locked final order (1–6 above 7–12). The DBU Pokalen pays a round pot and
  a champion share like every other domestic cup. The European play-off pays no
  prize; Danish European places are real UEFA entries.
- **Market knobs:** `DSL` multiplier 1.8 with a £17 ticket price and a £16M
  pool; `DSL2` 0.9 with £8 and £2M; `DBP` £1.5M; FFP default.
- **Transfer windows (Denmark):** 15 June – 2 September 2026 and 2 January –
  2 February 2027 (same month-days in generated seasons); free agents any time.

## Swedish prize pools, market knobs and windows (DR-20261223-03)

- **Prize pools** (in `data/market_rules.json` §`prize`, stored in pounds like
  every other amount; there is no krona display in v1):

  | Competition | Pool |
  |-------------|-----:|
  | Allsvenskan (`ASV`) | £16,000,000 |
  | Superettan (`SUP`) | £2,500,000 |
  | Svenska Cupen (`SVC`) | £2,000,000 |

  The leagues pay by the normal place curve at their December rollover. Svenska
  Cupen pays a round pot and a champion share like every other domestic cup, at
  the June rollover of its August–May cycle. The two-stage play-off pays no
  prize.
- **Market knobs:** `ASV` multiplier 1.8 with an £18 ticket price and a £16M
  pool; `SUP` 0.95 with £9 and £2.5M; `SVC` £2M; FFP default.
- **Transfer windows (Sweden):** 29 January – 25 March and 7 July – 31 August
  2026, both inside one calendar year (same month-days in generated years);
  free agents any time.

## Italian lower-tier market knobs (DR-20261225-19)

Serie C (`SC3`) and Serie D (`SD`) join the Italian pyramid with the existing
**ITA** association and registration rules. `MarketEligibility.ITALY` becomes
`["SA", "SB", "SC3", "SD"]`, so the same transfer windows, country maps and
limits (4 club-trained, 8 association-trained, 2 non-EU) apply from Serie A
through Serie D ([Registration and associations](registration)).

- **Market knobs** (in `data/market_rules.json`): `revenue.multiplier.SC3 = 1.0`
  and `.SD = 1.0`; `revenue.ticket_price.SC3 = 14` and `.SD = 14`;
  `prize.pool.SC3 = 4,000,000` and `.SD = 4,000,000` (the same values as
  `LL3`/`LL4`), with the default FFP.
- **Prize pools:** the Serie C (3×20) and Serie D (9×18) leagues pay by the
  normal place curve at the rollover, readable per group; the Coppa Italia pool
  is unchanged at 44 clubs, and the Supercoppa Italiana stays a two-club match.
- **Funding:** bootstrap still puts opening cash at 15% of `revenue_base` plus
  projected prize and wages at or under 55% of revenue; the lower tiers do not
  change the global envelope.
- **Windows (Italy):** 1 July – 1 September 2026 and 2 January – 2 February
  2027 (same month-days in generated seasons); free agents any time.

## Swiss prize pools, market knobs and windows (DR-20261225-21)

Switzerland joins with the **SFV** association and a two-tier pyramid, the
Swiss Super League (`SSL`, 12 clubs) over the Swiss Challenge League (`SCL`,
10 clubs), plus the 64-club Swiss Cup (`SC`). Both leagues use the standard
EU/EEA 25-man A-list with no non-EU cap or permit floor; FC Vaduz (`LIE`) reads
Switzerland's windows and market rules while in the Swiss pyramid
([Registration and associations](registration)).

- **Prize pools** (in `data/market_rules.json` §`prize`, stored in pounds):

  | Competition | Pool |
  |-------------|-----:|
  | Swiss Super League (`SSL`) | £20,000,000 |
  | Swiss Challenge League (`SCL`) | £3,000,000 |
  | Swiss Cup (`SC`) | £2,500,000 |

  The leagues pay by the normal place curve at the rollover, reading the
  band-locked final order (1–6 above 7–12). The Swiss Cup pays a round pot and
  a champion share like every other domestic cup. The Barrage pays no prize;
  Swiss European places are real UEFA entries.
- **Market knobs:** `SSL` multiplier 2.1 with a £22 ticket price and a £20M
  pool; `SCL` 1.05 with £10 and £3M; `SC` £2.5M; FFP default.
- **Transfer windows (Switzerland):** 1 July – 8 September 2026 and 15 January –
  15 February 2027 (same month-days in generated seasons); free agents any time.

## AFC prize money (DR-20261223-02)

ACL Elite and ACL Two pay the 2026/27 AFC amounts from `data/market_rules.json`
(`prize.afc`). Each US-dollar figure converts once at the fixed
`1 GBP = USD 1.27`, rounded half-up to whole pounds, and is stored in pounds
like every other amount ([AFC Continental Competitions](afc)).

| Payment (when it is paid) | ACL Elite (`ACLE`) | ACL Two (`ACL2`) |
|---------------------------|-------------------:|-----------------:|
| Preliminary travel subsidy (away club, each preliminary match) | $50,000 → £39,370 | $50,000 → £39,370 |
| Participation (each league-stage / group-stage club) | $800,000 → £629,921 | $300,000 → £236,220 |
| Win bonus (each league-stage / group-stage win after 90 minutes) | $100,000 → £78,740 | $50,000 → £39,370 |
| Reaching the Round of 16 | $200,000 → £157,480 | $80,000 → £62,992 |
| Reaching the quarter-finals | $400,000 → £314,961 | $160,000 → £125,984 |
| Reaching the semi-finals | $600,000 → £472,441 | $240,000 → £188,976 |
| Runner-up | $4,000,000 → £3,149,606 | $1,000,000 → £787,402 |
| Champion | $10,000,000 → £7,874,016 | $2,500,000 → £1,968,504 |

- **Draws pay nothing.** The AFC pays a bonus for wins only.
- **Each payment is made once** per club, per payment and per season, as the
  match or round that earns it settles, so replaying a settle never pays twice.
  The champion and runner-up are paid on top of every earlier payment. The
  AFC's 5% Dream Asia Foundation retention is left out.
- A champion that wins every league-stage match earns £629,921 + 8 × £78,740 +
  £157,480 + £314,961 + £472,441 + £7,874,016 = **£10,078,739** from ACL Elite.
- Asian prize money is club revenue like UEFA and CONMEBOL prize money, so it
  counts toward FFP. Australian clubs see the amounts in A$ when the AUD display
  is on; nothing stored changes.
- **Query-ceiling allowance:** adding the AFC competitions may raise the
  measured cold-open query count of the catalogue-wide surfaces (`wiki:cup`,
  `league:cup`, `league:bracket`, `league:cup_draw`, `league:cups`,
  `league:rules`, `league:setup`, `league:wizard`, `wiki:league`, `wiki:team`)
  and of the surfaces that paint live Asian bands or AFC fixtures
  (`league:hub`, `league:table`, `league:podium`, `league:calendar`) by **at
  most +30**, only where actually measured. New AFC hub surfaces start at
  measured + 2. The tier-2 sweep then ratchets each surface back to measured + 2,
  and every surface at 0 must stay at 0.
