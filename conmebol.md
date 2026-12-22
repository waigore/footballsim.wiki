# CONMEBOL club competitions

The South American counterpart to [UEFA club competitions](uefa): the Copa
Libertadores, the Copa Sudamericana and the Recopa Sudamericana run beside the
domestic leagues on the same season clock. The screens live in
[UX — CONMEBOL](ux/conmebol); the decision is
[DR-20261204-01](dr-20261204-01).

A save runs CONMEBOL when its **CONMEBOL toggle** is on — on by default whenever a
South American nation has a floor — and it is independent of the UEFA toggle, so
a mixed save runs both. The law year is **frozen at 2026**: season one plays the
2026 field, and every later season refills it from the season that just finished.

## The three competitions

| Competition (`id`) | Clubs | Shape | Winner enters next season |
|--------------------|------:|-------|---------------------------|
| Copa Libertadores (`LIB`) | 47 | F1–F3 two-leg qualifying, 8×4 group stage, R16–SF two legs, single-leg neutral Final | Group Stage (title-holder berth) |
| Copa Sudamericana (`SUD`) | 56 | intra-country single-leg F1, 8×4 group stage, Knockout Play-Offs, R16–SF two legs, single-leg neutral Final | Group Stage (title-holder berth) |
| Recopa Sudamericana (`REC`) | 2 | previous LIB champion v previous SUD champion, two legs in February | — |

The three are all `kind = "continental"`, `confederation = "CONMEBOL"`. A club
holds **at most one live CONMEBOL entry per season**; a `drop:` row is the named
exception (§Drops).

## Copa Libertadores (47 clubs)

| Stage | Field | Composition |
|-------|------:|-------------|
| First qualifying (`F1`) | 6 | one each from BOL, ECU, PAR, PER, URU, VEN; three two-leg ties |
| Second qualifying (`F2`) | 16 | 3 F1 winners + 13 entrants (2 BRA, 1 ARG, 2 CHI, 2 COL, 1 each BOL/ECU/PAR/PER/URU/VEN); eight two-leg ties |
| Third qualifying (`F3`) | 8 | 8 F2 winners; four two-leg ties → 4 group entrants; **4 losers drop to Sudamericana Group Stage** |
| Group stage (`GS`) | 32 | 28 direct (LIB title holder, SUD title holder, 5 BRA, 5 ARG, 2 each from the other 8 associations) + 4 F3 winners; 8 groups of 4 |
| Round of 16 (`R16`) | 16 | group winners seeded v runners-up; two legs, higher seed hosts leg 2 |
| Quarter-final, Semi-final | — | two legs, higher seed hosts leg 2 |
| Final (`F`) | 2 | one leg, neutral venue, late November |

- **Group draw.** Four pots of eight by the frozen 2026 CONMEBOL club ranking;
  the Libertadores title holder is **Pot 1, Seed 1**. Same-country clubs are kept
  apart, **except** an F3 winner, which may share a group with a same-country club
  because it sits in Pot 4.
- **Group order.** Points → goal difference → goals for → away goals for → CONMEBOL
  club ranking → club name.
- **Who advances.** 1st and 2nd (16 clubs) to R16; **3rd place (8 clubs) drops into
  the Sudamericana Knockout Play-Offs**; 4th is out.

## Copa Sudamericana (56 clubs)

| Stage | Field | Composition |
|-------|------:|-------------|
| First stage (`F1`) | 32 | 4 clubs each from BOL, CHI, COL, ECU, PAR, PER, URU, VEN, paired **inside their own association** (two single-leg ties per nation, 16 ties), straight to penalties |
| Group stage (`GS`) | 32 | 16 F1 winners + 6 BRA direct + 6 ARG direct + 4 LIB F3 losers; 8 groups of 4, no same-country clubs in a group |
| Knockout Play-Offs (`KOPO`) | 16 | 8 SUD group runners-up v 8 Libertadores group third-place clubs; two legs, SUD runner-up hosts leg 2, straight to penalties |
| Round of 16 (`R16`) | 16 | 8 SUD group winners v 8 KOPO winners; two legs |
| Quarter-final, Semi-final | — | two legs |
| Final (`F`) | 2 | one leg, neutral venue, late November, extra time then penalties |

Group winners go **straight to R16**; runners-up go to **KOPO**; 3rd and 4th are
out. The group order matches the Libertadores.

## Decider law

| Tie | Level after 90 / two legs |
|-----|---------------------------|
| Libertadores F1–F3, R16–SF | straight to penalties, **no extra time** |
| Libertadores Final | extra time, then penalties |
| Sudamericana F1 | straight to penalties, no extra time |
| Sudamericana KOPO, R16–SF | straight to penalties, no extra time |
| Sudamericana Final | extra time, then penalties |
| Recopa | extra time, then penalties |

There are **no away goals** anywhere. A first leg never plays extra time or kicks.
The engine owns a watched leg's result exactly as it does for UEFA and the domestic
cups ([DR-20261130-02](dr-20261130-02)).

## Recopa Sudamericana

Pairs the **previous Libertadores champion** against the **previous Sudamericana
champion** — two distinct clubs. Season one reads the frozen 2025 winners; season
two and later read the champions of the season that just finished.

Played over **two legs in February**: the Sudamericana champion hosts leg 1, the
Libertadores champion hosts leg 2. A level aggregate after leg 2 goes to extra
time, then penalties.

## Access

Fixed CONMEBOL association slots, frozen at 2026:

| Association | Libertadores places | Sudamericana places |
|-------------|--------------------:|--------------------:|
| Brazil (`BRA`) | 7 | 6 |
| Argentina (`ARG`) | 6 | 6 |
| The other eight (`BOL`, `CHI`, `COL`, `ECU`, `PAR`, `PER`, `URU`, `VEN`) | 4 each | 4 each |

- **Title-holder extra berth.** A Brazilian or Argentine Libertadores or
  Sudamericana winner grants its association an **extra** Libertadores group-stage
  berth **without** taking a domestic place; any domestic overlap cascades **down
  the domestic table**, so no club is displaced. A winner from a stub association
  **pulls its authored reserve stub** instead, so no club is ever minted at
  runtime.
- **Frozen ranking.** Pots and qualifying seeding read the frozen 2026 CONMEBOL
  club ranking shipped in the seed. The ranking does not roll during a save.
- **Stubs.** Six associations ship playable leagues (Brazil, Argentina, Colombia,
  Uruguay, Ecuador, Chile — [DR-20261222-05](dr-20261222-05)). The four that do not
  (`BOL`, `PAR`, `PER`, `VEN`) carry **36 authored stubs** — nine per association:
  4 Libertadores, 4 Sudamericana and 1 title-holder reserve. A stub is a club record with a name, an association,
  colours and a playable rating band, exactly as a UEFA or cup stub is; it draws,
  plays, can be followed and watched, and can win. It is not licensed data.

## Drops

A dropped club is one live entry in the lower competition and a dead entry in the
higher one — the `drop:` exception to the one-entry rule:

| From | To | Count |
|------|----|------:|
| Libertadores Third qualifying (`F3`) | Sudamericana Group stage | 4 |
| Libertadores Group stage, 3rd place | Sudamericana Knockout Play-Offs (`KOPO`) | 8 |

## Registration, bans and money

- **Transfer windows.** Brazil follows the CBF windows, Argentina the AFA windows,
  both data-driven alongside the existing associations
  ([Registration and associations](registration)). A cross-continent deal is
  governed by the **buying** club's window, exactly as a cross-association deal is.
- **No non-EU cap, no labour permit.** Non-EU classification is an EU-association
  rule. A Brazilian or Argentine club runs neither the non-EU cap nor the
  labour-permit floor.
- **CONMEBOL squad lists.** 25 slots, under-21 exempt, with **no non-EU cap** and a
  **subsequent registration of up to three names before R16**, mirroring the UEFA
  List A rule.
- **Bans and cup-ties are one CONMEBOL pool**, separate from the UEFA pool: a
  player fielded in the Libertadores or Sudamericana is barred from another
  CONMEBOL club for that season's competition, and a CONMEBOL red is served in the
  next CONMEBOL fixture.
- **Domestic discipline** keeps the house yellow table (five by 19, ten by 32,
  fifteen by the last matchday), like every other domestic league.
- **Money.** Prizes are paid in **GBP**, the one base unit
  ([Finances](finances)): a group win bonus, a per-round knockout pot and the
  Recopa winner and runner-up share. Brazil's and Argentina's league prize curves
  and revenue knobs live in `data/market_rules.json` with the rest.

## Season one's priors

Season one plays the frozen 2026 field: the 2026 entrants per association, the
frozen 2026 club ranking, and the frozen 2025 Libertadores and Sudamericana
champions as the Recopa pair and as the 2026 group-stage title holders. Later
seasons refill every field from the finished season and re-pair the Recopa.

## Out of scope

State championships, the Copa do Nordeste, the Copa Verde, provincial cups,
Brazilian Série C and D, Argentine Primera B and Federal A, the FIFA Club World
Cup and the Intercontinental Cup. No per-club currency and no live FX.

## Constraints

Field compositions, fixed slots and the title-holder berth are
[CONMEBOL access constraints](conmebol-access-constraints); the group draw and
the one-live-entry rule are `C-GEOM-02` in
[Season geometry constraints](season-geometry-constraints); no club on two dates
is [Fixtures constraints](Fixtures-constraints).

## For agents

- Code: `LeagueContinental` facade over `LeagueUefa*` and new `LeagueConmebol*`;
  `LeagueGroupStage` (8×4 double round-robin); `LeaguePrizeSettle`, `SquadList`.
- Data: `data/pl_snapshot.json` and `data/pl_seed.sqlite` carry the fields,
  ranking and 36 stubs; `confederation` is a rules key.
- Controlled by `save_meta["conmebol"]` (`"on"`/`"off"`), fully independent of
  `save_meta["uefa"]`.


## Qualification projection

The 2026 statute is fixed: Brazil sends 7 to the Libertadores and 6 to the Sudamericana,
Argentina 6 and 6, and the Recopa is the Libertadores winner against the Sudamericana
winner. The **Rules & qualification** screen reads that statute from the save and projects
the field the rollover would install — the BSA and APD tables in finishing order, the
carried-over entrants that fill the rest, and the Recopa pair — without writing the
membership. `CONMEBOL OFF` reads from the save, and carried slots say `CARRIED OVER`.
`C-CONM-08` checks the projection against `LeagueConmebolEntries.regenerate`.

## Multi-nation regeneration and prize money (DR-20261222-02)

After season one, `LeagueConmebolEntries` and `CompetitionProjectionConmebol` rebuild Libertadores (`GS`, `F2`, `F1`), Sudamericana (`GS`, `F1`), and Recopa (`F`) across all ten CONMEBOL associations. Active top flights fill their slots from finished league tables and domestic cup winners (`CDB`, `CAR`, `CCO`, `CAU`, `CEC`, `CCH`), Libertadores and Sudamericana title holders are seated first, each in an extra Libertadores group-stage berth, and the association's domestic places are then filled from its table. A holder therefore never uses up a domestic place, an association holding both titles gains two berths, and the group stage always has 28 direct entrants. Inactive associations rebuild their authored stub pools in frozen-ranking order, leaving out any title holder; the reserve stub backfills its place.

Each completed round settles dedicated CONMEBOL prize money (`LIB`, `SUD`, `REC`) from `data/market_rules.json` — group-stage participation, group-stage match-win bonuses, knockout round pots, and champion bonuses — paid exactly once per club per season (`C-CONM-09`).
