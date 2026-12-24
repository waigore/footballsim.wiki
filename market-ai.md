# Market AI

The world sim runs a market whether or not the player touches it: clubs value
players, shortlist, bid, negotiate and sign across the season, on about 150 deals
a window. The same numbers drive the UI, so a player never reads a valuation the
AI disagrees with. The screens live in [UX — Transfer hub](transfer-hub); the sandbox contract is
[DR-20261128-31](dr-20261128-31).

## Valuation

A value is a **band by overall**, multiplied by age, contract years left, form
and position:

| OVR | Value |
|-----|------:|
| 85+ | 90m |
| 80–84 | 45m |
| 75–79 | 22m |
| 70–74 | 10m |
| 65–69 | 4.5m |
| 60–64 | 1.8m |
| below 60 | 0.4m |

- The **ask** is value × need; a **bid** is value × a discount. Both are
  deterministic from the same inputs.
- A weekly wage is the value in millions × 2200, floored at the player's current
  wage × 1.05 — a renewal never cuts a wage.
- Every band, multiplier and boundary is pinned by a unit test at its edge,
  because the band table is the whole valuation.
- **Form is the save's own.** The form multiplier reads `matches` with an `apps`
  fallback and, while a save is bound, uses only the player's simulated season
  line from `league_player_stat`; zero simulated appearances return neutral
  `1.0`, so real-world form never moves a simulated value or wage ask. Unbound
  pages still read the snapshot season
  ([DR-20261224-04](dr-20261224-04)).

## Shortlists and needs

- One **shortlist index per date**, built once and read by every club. A club
  evaluates about **50 candidates**, never all 4,300.
- Need comes from position-group depth and quality against the tier median.
- A club's budget is `cash − reserve`, so a club can want a player it cannot
  afford and does not bid.
- The wage offer is capped at the club's remaining `wage_budget` room, rounded
  down to the wage step; when the cap would fall below the player's current
  wage or the wage floor, the AI walks away instead of proposing a deal the
  ceiling would refuse ([DR-20261129-06](dr-20261129-06)).
- **The AI may buy past its ceiling.** A full list never blocks a bid. The club
  prefers to shed before bidding when it wants the new man to play at once, and
  at each submission it sheds back to the ceiling; when no legal shed exists it
  still buys for depth and the deal records that the man is not registered this
  window. A shed-eligible player is marked available and any acceptable bid is
  taken, and a club that has just paid off a release counts that cost against the
  budget it bids from ([DR-20261130-04](dr-20261130-04)).
- The **seller** accepts on fee, its own group depth and the player's OVR rank.
  The **player** consents on wage and the buying club's reputation.

### Prospects and development loans (DR-20261223-04)

- **Prospect track.** On about a quarter of its attempts (seeded per club and
  day), a top-flight European club, or a club in a bridge league (Portugal,
  Belgium, the Netherlands, Austria, Spain's second tier), looks for prospects
  instead of an upgrade: senior players aged 21 or under whose potential is at
  least 3 above its median rating. Each candidate scores his potential above
  that median times a weight: 3 for a multi-club or affiliation feeder, 2 for
  a scouting-pact feeder, 1.5 for a transfer corridor and 1 otherwise, plus a
  little seeded noise. The corridors are Brazil → Portugal, Spain, England,
  France, Italy, Netherlands, Belgium; Argentina, Uruguay, Colombia, Ecuador,
  Chile → Spain, Italy, Portugal, Belgium, Netherlands, England, Austria. The
  best 50 go through the normal pick, and no fit falls back to the normal
  shortlist. A young South American bought this way may be loaned straight
  back to his club
  ([Transfers](transfers#south-america--europe-pipelines-dr-20261223-04)).
- **Development loans.** On each day some window is open, about 1% of
  European clubs (seeded per club and day) try to loan out one player: the
  lowest-rated player aged 21 or under rated more than 4 below the club
  median, otherwise, when the club is over its non-EU cap, its lowest-rated
  non-EU player. The first stop is a linked feeder whose link allows loans;
  otherwise a seeded club from a bridge league in another country whose
  median rating is at most 2 above the player's. The loan runs 300 days on
  the normal loan rules (window, caps, terms), and the parent pays the link's
  wage share (50% otherwise).

### Australian clubs: salary cap, marquee and visa slots

An A-League Men club shortlists inside the Australian registration rules
([Registration and associations](registration), [DR-20261222-03](dr-20261222-03)):

- **Visa slots.** A candidate who would take the club past 5 foreign ("visa")
  players, or past 2 foreign players under 20, is skipped. Once the visa slots
  are full the club only shortlists local players — Australians for an
  Australian club, Australians or New Zealanders for a New Zealand club.
- **Salary cap.** A candidate whose wage would push the registered wage bill
  past the **A$3.0m** (£1,500,000) cap, net of the one marquee, is skipped, as
  is one who would take the list past 23.
- **Marquee-grade only above the cap.** A candidate who would become the club's
  highest earner — and so take the marquee slot outside the cap — is shortlisted
  only when his overall is at least the club's second-best overall, so above-cap
  money goes to real upgrades.
- Players another club has marked available are still tried first. The checks
  use the same registration tally the window close uses, so the AI never signs a
  player it would then have to unlist.

## Activity

| Rule | Value |
|------|-------|
| Deals per club per day | about 0.028 |
| Deals per window | 100–150 |
| Rounds | 1–3, across consecutive dates |

- A rumour is written when a deal reaches `negotiating` and is worth at least 5m
  or involves a top-6 reputation club; news on `signed`, `blocked`, `failed` and
  `forced` ([Transfers](transfers)).
- Before each fixture date every club is topped up to **11 available plus a
  goalkeeper**, from free agents, with news. A club is never stranded by a
  market it did not win: the top-up skips the wage ceiling and the arrears gate,
  and a signing that owes nothing also skips the cash validator
  ([DR-20261129-07](dr-20261129-07)).

## Wars

A **meaningful bid** opens or joins a war instead of sealing: `fee ≥ war.min_fee`
(5m), a top-6 reputation buyer, a clause-met bid, or a loan carrying an
obligation ([DR-20261129-05](dr-20261129-05)). Below the threshold the same-day
bilateral seal is unchanged — that is the volume the market keeps.

| Step | When | What the AI does |
|------|------|------------------|
| **open / join** | a bidding club's market tick | the need and budget matrices decide whether it bids; a meaningful bid opens the war, a second club joins it |
| **raise** | once per bidder per day | one raise of 4% of the player's value, only while it can still afford the fee and stay inside `wage_budget` |
| **withdraw** | any day it is outbid past its ceiling | a bidder whose reasoning fee passes 1.15 × value withdraws and reads `withdrawn` |
| **resolve** | the war's eve | the seller scores every active bid — fee against ask dominant, buyer reputation minor, domestic plus, derby rival minus — and picks a winner |
| **early accept** | after 3 quiet days with one bidder | the sole bidder is accepted instead of waiting |
| **caps** | always | at `max_live` (60), `max_per_club` (3) or `max_bidders` (6) a club **waits or loses the player**; it never falls back to a same-day seal |

- **Wage is not a seller term.** It is the player's consent gate, and a loan bid
  weighs its obligation and its wage split rather than a fee.
- **The AI never recalls a loan.** A parent club run by the computer waits for
  the loan's agreed end date, or the season-end backstop, and a loaned player is
  never sold through his parent while the loan is live
  ([Transfers](transfers), [DR-20261130-06](dr-20261130-06)).
- **But the AI may buy an option by need.** On a market day, an **option** loan
  is exercised when the loanee club has a positive need severity for the man's
  position group — the same read the permanent-bid flow uses — and can meet the
  buy fee under normal cash and FFP. An option never auto-fires from a trigger,
  pays the ordinary gates (no obligation skip), and is left alone on flat need or
  an unaffordable fee ([Transfers](transfers), [DR-20261130-08](dr-20261130-08)).
- **The derby term is English-only:** `PreMatchCopy.DERBIES` lists seven pairs, so
  outside England the term is zero rather than implied.
- **Resolve is one tick**, inside the same Continue budget, and the winner commits
  through `MarketDealCommit` like any other signing; the losers leave no `deal`
  rows behind.
- The war news kinds are `interest_open`, `bid_raised`, `bid_withdrawn`,
  `war_resolved`, `war_collapsed` and `war_blocked`, and a forced winner reuses
  `forced`; each row opens its war sheet ([Transfers](transfers)).

## Determinism and the clock

- RNG is keyed `(save seed, "market", date, key)`. `LeagueSeason.rng` is **never
  consumed**, so a market tick cannot shift a match's outcome.
- The clock advances one calendar day at a time, so a window that opens and
  closes between fixture dates still runs
  ([Registration and associations](registration)). `ADVANCE TO DATE` steps the
  same stack day by day with Auto forced.

## Performance

- Continue budget: **150 ms typical, 400 ms ceiling**, chunked by association,
  with a progress band reading `RESOLVING THE MARKET`.
- The market never blocks the screen and never silently skips a day.

## What market AI does not do

- No hidden information: the AI reads no squad, wage or deal the player cannot
  read.
- No full scan per club, no unbounded loop, no per-frame work.
- No intelligence beyond its own inputs — the same seed and the same world give
  the same window.

## For agents

- Code: shortlist index, valuation, negotiating rounds and squad-completeness
  top-up under `scripts/sim/market/`; the market domain in
  `tests/impact_map.toml`.
- Rules landed by #439; code by #450 (L11–L12), #452 (L14) and #473 (L18).
