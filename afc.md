# AFC Continental Competitions

The Asian counterpart to [UEFA club competitions](uefa) and
[CONMEBOL club competitions](conmebol): the **AFC Champions League Elite** and
the **AFC Champions League Two** run beside the Australian, Japanese and South
Korean leagues. The decision is [DR-20261223-02](dr-20261223-02); the screens
follow on the UX sub-issue of container #2290.

A save runs the AFC competitions when its **AFC toggle**
(`AFC CLUB COMPETITIONS (2026/27)`, adds ACL Elite and ACL Two) is on. It is on
by default whenever an Asia-Oceania nation (Australia, Japan or South Korea) is
active, and it is independent of the UEFA and CONMEBOL toggles. The access law
is **frozen at 2026/27**: season one plays the real 2026/27 field, and every
later season refills it from finished domestic seasons.

## The two competitions

| Competition (`id`) | Clubs | Shape | Final |
|--------------------|------:|-------|-------|
| AFC Champions League Elite (`ACLE`) | 36 entrants, 32 in the league stage | August single-leg preliminary stage; September–February league stage in two zones of 16 (8 matches each); March two-leg Round of 16 inside each zone; April–May centralised single-leg **Finals** (quarter-finals, semi-finals, final) where East meets West | 1 May 2027, single leg, centralised neutral venue in Saudi Arabia |
| AFC Champions League Two (`ACL2`) | 35 entrants, 32 in the group stage | August single-leg preliminary stage; September–December group stage, 4 West groups (A–D) and 4 East groups (E–H) of 4; February–April two-leg Round of 16, quarter-finals and semi-finals inside each zone | 15 May 2027, single leg, **always West v East** |

Both are `kind = "continental"`, `confederation = "AFC"`. A club holds **at most
one live AFC entry per season**; an ACL Elite preliminary loser that drops into
ACL Two is the one exception (§Drops).

## East and West

Every association belongs to one zone for every stage up to the Finals (ACL
Elite) or the final (ACL Two):

- **West:** West, Central and South Asia — Saudi Arabia, UAE, Qatar, Iran,
  Uzbekistan, Iraq, Jordan, Bahrain, Oman, India, Turkmenistan, Kuwait.
- **East:** East Asia, South-East Asia and Australia — Japan, South Korea,
  Thailand, China, Australia, Malaysia, Vietnam, Singapore, Hong Kong,
  Cambodia, Indonesia, Philippines.

A West club never meets an East club before the ACL Elite quarter-finals or the
ACL Two final.

## Access (fixed 2026/27 table)

Slots come from the AFC's 2026/27 slot allocation and never move during a save
(the AFC ranking does not roll). `LS` = ACL Elite league stage, `PS` = ACL Elite
preliminary stage, `GS` = ACL Two group stage, `PS2` = ACL Two preliminary stage.

**West**

| Rank (AFC) | Association | LS | PS | GS | PS2 |
|-----------:|-------------|---:|---:|---:|----:|
| 1 | Saudi Arabia (`KSA`) | 4 | 1 | 1 | — |
| 4 | United Arab Emirates (`UAE`) | 3 | 1 | 1 | — |
| 5 | Qatar (`QAT`) | 3 | — | 1 | — |
| 6 | Iran (`IRN`) | 2 | — | 1 | — |
| 9 | Uzbekistan (`UZB`) | 1 | 1 | 1 | — |
| 12 | Iraq (`IRQ`) | 1 | — | 1 | — |
| 13 | Jordan (`JOR`) | — | 1 | 1 | — |
| 16 | Bahrain (`BHR`) | — | — | 2 | — |
| 17 | Oman (`OMA`) | — | — | 2 | — |
| 18 | India (`IND`) | — | — | — | 2 |
| 20 | Turkmenistan (`TKM`) | — | — | — | 1 |
| 21 | Kuwait (`KUW`) | — | — | 1 (Challenge League berth) | 1 |
| | **Total** | **14** | **4** | **12** | **4** |

**East**

| Rank (AFC) | Association | LS | PS | GS | PS2 |
|-----------:|-------------|---:|---:|---:|----:|
| 2 | Japan (`JPN`) — playable | 4 | 1 | 1 | — |
| 3 | South Korea (`KOR`) — playable | 3 | 1 | 1 | — |
| 7 | Thailand (`THA`) | 3 | — | 1 | — |
| 8 | China (`CHN`) | 2 | — | 1 | — |
| 10 | Australia (`AUS`) — playable | 1 | 1 | 1 | — |
| 11 | Malaysia (`MAS`) | 1 | — | 1 | — |
| 14 | Vietnam (`VIE`) | — | 1 | 1 | — |
| 15 | Singapore (`SGP`) | — | — | 2 | — |
| 19 | Hong Kong (`HKG`) | — | — | 2 | — |
| 23 | Cambodia (`CAM`) | — | — | 2 | — |
| 25 | Indonesia (`IDN`) | — | — | — | 1 |
| 27 | Philippines (`PHI`) | — | — | — | 1 |
| | **Total** | **14** | **4** | **13** | **2** |

**Field arithmetic (every season):**

| Stage | West | East | Total |
|-------|-----:|-----:|------:|
| ACL Elite preliminary stage | 4 (2 ties) | 4 (2 ties) | 8 |
| ACL Elite league stage | 14 direct + 2 preliminary winners = **16** | 14 + 2 = **16** | **32** |
| ACL Two preliminary stage | 4 (2 ties) | 2 (1 tie) | 6 |
| ACL Two group stage | 12 direct + 2 ACL Elite preliminary losers + 2 preliminary winners = **16** | 13 + 2 + 1 = **16** | **32** |

The Kuwaiti **Challenge League berth** stands in for the AFC Challenge League
winner (that competition is out of scope): an authored Kuwaiti club holds it
every season.

## Who fills each place

Each association fills its places from one ordered list: all its `LS` places
first, then `PS`, then `GS`, then `PS2`.

### Playable nations

| Association | `LS` | `PS` | `GS` | Pass-down |
|-------------|------|------|------|-----------|
| Japan | J1 League 1st–4th | J1 5th | Emperor's Cup winner | A cup winner already placed, or the cup turned off, passes `GS` to the next J1 club not already placed (6th, then 7th…). A `JPN-*` stub winner keeps it. |
| South Korea | K League 1 1st–3rd (final order, Final A above Final B) | K League 1 4th | Korea Cup winner | Same rule: a placed winner or the cup off passes `GS` to 5th, then 6th… A `KOR-*` stub winner keeps it. Gimcheon Sangmu is an ordinary club and may take any place ([DR-20261222-08](dr-20261222-08)). |
| Australia | Highest **eligible** club on the A-League Men regular-season ladder | Next eligible club | Australia Cup winner | A cup winner already placed, or the cup off, passes `GS` to the 3rd eligible club. A lower-league stub winner keeps it. |

- **New Zealand clubs never take an Australian place.** Wellington Phoenix and
  Auckland FC are skipped at every step — `LS`, `PS`, `GS` and every pass-down —
  so each Australian place goes to the next eligible **Australian** club on the
  ladder. They stay eligible for the Premiers' Plate, the Finals Series and the
  Championship ([DR-20261222-03](dr-20261222-03)). AFC entry rules do not count
  clubs from another association.
- **A club never takes two places.** It keeps the higher one, and the lower
  place passes down that association's order.
- **The Finals Series does not decide places.** Australia reads the
  regular-season ladder only.
- This table **replaces** the display-only Asian bands of
  [DR-20261222-07](dr-20261222-07) (J1 1st–3rd / 4th) and
  [DR-20261222-08](dr-20261222-08) (K League 1 1st–2nd / 3rd): Japan and Korea
  now fill the real 2026/27 counts. Australia's shape is unchanged; its old
  `ACLE PO` band is the preliminary stage and now reads `ACLE PS`.

### Inactive associations

The 21 associations without a playable league enter **authored clubs** — 53 in
all (34 West, 19 East), one per place in the tables above. Saudi Arabia, the
UAE, China and India use their real ratings where the EA FC sheet already has
them; every other club is a synthesised stub (name, association, colours and a
playable rating band), exactly as a UEFA or CONMEBOL stub. Stubs draw, play, can
be followed and watched, and can win. Every season an inactive association
re-enters the same clubs in the same authored order, so its entries never
change except through the title-holder rule below. No club is minted at runtime.

## Title holders

AFC entry rule 3.6: the ACL Elite title holder gets an ACL Elite league-stage
place and the ACL Two title holder gets an ACL Elite preliminary place. In the
game they **always use one of their own association's places**, so every count
above stays exact:

1. **ACL Elite holder → its association's first `LS` place.** If it already
   holds a place, it moves up to the first `LS` place and the clubs it jumps
   each move down one. If it holds no place, it is inserted there, every club
   below moves down one (`LS` → `PS` → `GS` → `PS2`), and the last club in the
   list drops out.
2. **ACL Two holder → its association's first `PS` place**, by the same insert
   and move-down rule — unless it already holds an `LS` place, which it keeps.
3. **Borrowed place.** If the holder's association has no place of the kind it
   needs (an ACL Elite holder from Jordan or Vietnam; an ACL Two holder from an
   association with no `PS`), it takes the last place of that kind belonging to
   the lowest-ranked association in its zone that has one (`LS`: Iraq / Malaysia;
   `PS`: Jordan / Vietnam). The displaced club moves into its own association's
   `GS` place, and that association's `GS` club drops out.
4. The ACL Elite holder is seated first, then the ACL Two holder. The ACL Elite
   holder is the **top seed** of its zone's league stage; the ACL Two holder is
   the lowest seed of its association in the preliminary stage (AFC rule
   3.13.1).

The real AFC would add an extra place in case 3; the game borrows one instead
so that every field stays at exactly 16 + 16.

## ACL Elite

### Preliminary stage (August)

Single-leg ties inside each zone, 11 August in season one. Seeds follow the
association rank (the ACL Two holder last within its association); seed 1 meets
seed 4 and seed 2 meets seed 3, and two clubs from the same association never
meet when another pairing works. The higher seed hosts. A level match plays
extra time, then penalties. The two winners per zone go to the league stage;
the **losers drop into their zone's ACL Two group stage**.

### League stage (September–February)

Two leagues of 16, **West** and **East**. Each club plays **8 matches against 8
different clubs from its own zone, 4 at home and 4 away**, and never a club from
its own association.

- **Pots.** The ACL Elite holder is seed 1; then the direct entrants are seeded
  by taking one club from each association in AFC rank order, round after round
  (JPN 1st, KOR 1st, THA 1st… then JPN 2nd…); the two preliminary winners are
  the lowest seeds. Seeds 1–4 are Pot 1, 5–8 Pot 2, 9–12 Pot 3, 13–16 Pot 4.
- **Schedule.** Each club meets two clubs from every pot, one at home and one
  away (the UEFA Swiss pattern run separately in each zone with the save seed).
  If association clashes leave no valid draw, the solver relaxes the
  two-per-pot rule before it ever pairs two clubs from one association.
- **Table order:** points → goal difference → goals scored → wins → fewest
  disciplinary points → seeded drawing of lots. (The AFC's penalty shoot-out
  between two level clubs who met on the last matchday is left out.)
- **Who advances:** 1st–8th in each zone to the Round of 16; 9th–16th are out.

| Matchday | West (season one) | East (season one) |
|---------:|-------------------|-------------------|
| 1 | 14–15 Sep 2026 | 15–16 Sep 2026 |
| 2 | 12–13 Oct | 13–14 Oct |
| 3 | 26–27 Oct | 27–28 Oct |
| 4 | 2–3 Nov | 3–4 Nov |
| 5 | 23–24 Nov | 24–25 Nov |
| 6 | 7–8 Dec | 1–2 Dec |
| 7 | 8–9 Feb 2027 | 9–10 Feb 2027 |
| 8 | 15–16 Feb | 16–17 Feb |

### Round of 16 (March, inside each zone)

Fixed pairings, no draw: 1st v 8th, 2nd v 7th, 3rd v 6th, 4th v 5th in each zone.
Two legs; the lower-placed club hosts leg 1. **No away goals**; a level
aggregate plays extra time, then penalties, after leg 2. Season one: 1–17 March
2027.

### Finals (April–May, centralised)

All seven matches are single legs at one neutral venue (Saudi Arabia holds the
hosting rights through 2029). Every Finals match uses neutral match modifiers,
even for a Saudi club. A level match plays extra time, then penalties.

- **Quarter-finals are always East v West.** The best-placed league-stage
  survivor in each zone is that zone's top seed; the two top seeds sit in
  opposite halves and can only meet in the final. If the West top seed is the
  higher (better league-stage place; then better league-stage record):
  QF1 West top v East, QF2 West v East, QF3 East top v West, QF4 East v West
  (mirrored when the East top seed is higher); the other clubs are drawn with
  the save seed.
- **Semi-finals:** QF1 winner v QF2 winner; QF3 winner v QF4 winner.
- **Final:** the two semi-final winners, 1 May 2027 in season one. The Finals
  run 23 April–1 May 2027.

The ACL Elite champion enters next season's league stage as title holder. The
FIFA Club World Cup and Intercontinental Cup places are out of scope.

## ACL Two

### Preliminary stage (August)

Single-leg ties inside each zone (West 12 August, East 31 August in season one),
seeded and hosted like the ACL Elite preliminaries. West: India's first club v
Kuwait, Turkmenistan v India's second club (same-association clubs kept apart).
East: Indonesia v Philippines. Extra time, then penalties. Losers are out.

### Group stage (September–December)

32 clubs in 8 groups of 4: **Groups A–D West, E–H East**, a home-and-away round
robin (6 matchdays, season one 15 September–9 December 2026). Four pots of four
per zone by association rank; two clubs from one association never share a
group.

- **Group order:** points → head-to-head points → head-to-head goal difference
  → head-to-head goals scored (re-applied to any clubs still level) → goal
  difference → goals scored → fewest disciplinary points → seeded drawing of
  lots.
- **Who advances:** 1st and 2nd (16 clubs); 3rd and 4th are out.

### Knockouts (February–April, inside each zone)

- **Round of 16** (9–18 February 2027): each group winner is drawn against a
  runner-up from **another group of the same zone**; the runner-up hosts leg 1.
  Ties R16-1 to R16-4 are West, R16-5 to R16-8 East.
- **Quarter-finals** (March): R16-1 v R16-2 winners, R16-3 v R16-4, R16-5 v
  R16-6, R16-7 v R16-8; the first-named hosts leg 1.
- **Semi-finals** (6–14 April): QF1 v QF2 (West), QF3 v QF4 (East).
- Every round is two legs, **no away goals**, extra time then penalties after
  leg 2.

### Final (May)

The West semi-final winner v the East semi-final winner, one match on 15 May
2027 in season one. The AFC chooses the venue by bidding; the game hosts it at
the ground of one finalist picked by a seeded draw. Extra time, then penalties.
The ACL Two champion takes an ACL Elite preliminary place next season (§Title
holders).

## Drops

| From | To | Count |
|------|----|------:|
| ACL Elite preliminary stage losers | ACL Two group stage, same zone | 2 West + 2 East |

The dropped club is one dead ACL Elite entry and one live ACL Two entry.

## Calendar and cycles

ACL Elite and ACL Two belong to the **August–May** cycle (the one Europe and
Japan share). On a save where no other August–May competition is active they
form that cycle on their own. The 2026/27 season opens on 11 August 2026 under
either Season Start epoch, and later seasons keep the same month-days.

- **June rollover.** The August–May rollover closes the finished AFC season
  (titles, prizes, holders) and opens the next one empty.
- **The AFC draw, 1 August.** The new field is built on 1 August, before the
  preliminaries. Each association reads its **most recently archived** season
  at that moment:

  | Nation | Cycle | Season ends | Rolls | Feeds |
  |--------|-------|-------------|-------|-------|
  | Japan | August–May | J1 6 June | June | the **upcoming** autumn (2026/27 J1 → ACL 2027/28) |
  | Australia | July–June | Grand Final 5–6 June | 15 June | the **upcoming** autumn (2026/27 A-League Men → ACL 2027/28) |
  | South Korea | calendar year | play-offs 5 December | December | the **following** autumn (2026 K League 1 → ACL 2027/28; the 2026/27 AFC season had already started in August 2026) |

  A cycle that has not archived a newer season by 1 August contributes from its
  previous archive. An active nation with no archive yet (for example Korea on
  a July 2026 start) re-enters its season-one clubs.
- **Mid-campaign rollovers do not touch AFC entries.** A Korean club relegated
  in December, or any club whose own league rolls over mid-campaign, keeps its
  AFC entry until its AFC season ends.
- **Levain Cup byes.** Japan's four Levain Cup byes go to the Japanese clubs
  entered at the AFC draw (ACL Elite or ACL Two), best previous J1 finish first,
  topped up from the previous J1 table ([Domestic cups and supercups](domestic-cups)).
- Fixture clashes are handled by the shared no-club-on-two-dates rule
  ([Fixtures constraints](Fixtures-constraints)).

## Season one's field (frozen 2026/27)

Season one plays the real 2026/27 entrants. The ACL Elite holder is **Al-Ahli**
and the ACL Two holder is **Gamba Osaka** (2025/26 champions).

| Stage | West | East |
|-------|------|------|
| ACL Elite `LS` | Al-Ahli, Al-Nassr, Al-Hilal, Al-Qadsiah (KSA); Al Ain, Shabab Al Ahli, Al Wasl (UAE); Al Sadd, Al-Gharafa, Al-Shamal (QAT); Esteghlal, Tractor (IRN); Neftchi (UZB); Al-Quwa Al-Jawiya (IRQ) | Kashima Antlers, Vissel Kobe, Kashiwa Reysol, Kyoto Sanga (JPN); Jeonbuk Hyundai Motors, Daejeon Hana Citizen, Pohang Steelers (KOR); Buriram United, Port, Ratchaburi (THA); Shanghai Port, Beijing Guoan (CHN); Newcastle Jets (AUS); Johor Darul Ta'zim (MAS) |
| ACL Elite `PS` | Al-Ittihad (KSA), Al Jazira (UAE), Pakhtakor (UZB), Al-Hussein (JOR) | Gamba Osaka (JPN, ACL Two holder), Gangwon FC (KOR), Adelaide United (AUS), Công An Hà Nội (VIE) |
| ACL Two `GS` | Al Taawoun (KSA), Al Wahda (UAE), Al-Rayyan (QAT), Gol Gohar (IRN), Nasaf (UZB), Al-Shorta (IRQ), Al-Faisaly (JOR), Al-Muharraq, Al-Khaldiya (BHR), Al-Seeb, Al-Nahda (OMA), Al-Kuwait (KUW, Challenge League berth) | Machida Zelvia (JPN), FC Seoul (KOR), BG Pathum United (THA), Shanghai Shenhua (CHN), Melbourne Victory (AUS), Kuching City (MAS), Thể Công–Viettel (VIE), Lion City Sailors, Tampines Rovers (SGP), Kitchee, Tai Po (HKG), PKR Svay Rieng, Phnom Penh Crown (CAM) |
| ACL Two `PS2` | East Bengal, Goa (IND), Arkadag (TKM), Al-Arabi (KUW) | Persib (IDN), Manila Digger (PHI) |

The game plays every season-one match itself, so results differ from the real
2026/27 competitions. A season-one entrant that is not a seeded club is
authored as a stub.

## Registration, bans and money

- **No foreign-player cap.** AFC lists and matchday squads have no foreign or
  non-EU limit and no labour-permit floor. The domestic matchday caps (J1 5,
  J2 4, K League 1 5, K League 2 4, A-League Men visa limits) **do not apply** in
  ACL Elite or ACL Two matches.
- **AFC squad list.** Up to 25 players and 18–23 in a matchday squad. The AFC's
  six homegrown places are left out in v1.
- **Bans are one AFC pool**, separate from the UEFA and CONMEBOL pools: an AFC
  red card is served in the club's next AFC match, and yellow cards count only
  in AFC matches.
- **Prize money** is paid in pounds ([Finances](finances) §AFC prize money).

## Out of scope

The AFC Challenge League, the AFC ranking moving association slot counts
between seasons, the FIFA Club World Cup, the Intercontinental Cup, the AFC
six-homegrown list rule, the AFC's 5% Dream Asia Foundation retention, club
licensing refusals, and playable leagues for any association other than Japan,
South Korea and Australia.

## Constraints

The `afc-access` predicates `C-AFC-01..07` (entrant counts, zone separation,
East v West Finals, no New Zealand entrant, regeneration without duplicates,
idempotent prizes) live on [AFC access constraints](afc-access-constraints),
modelled on [CONMEBOL access constraints](conmebol-access-constraints). The
oracle audits the field after every AFC draw. No club on two dates is
[Fixtures constraints](Fixtures-constraints).

## For agents

- Competition IDs `ACLE`, `ACL2`; `confederation = "AFC"`; zones `west` /
  `east`; controlled by `save_meta["afc"]` (`"on"`/`"off"`), independent of
  `uefa` and `conmebol`.
- Proposed code (container #2290): `LeagueAfc`, `LeagueAfcEntries`,
  `LeagueAfcLeaguePhase` (per-zone Swiss), `LeagueAfcState`,
  `CompetitionProjectionAfc`, `LeagueGroupStage` reuse for ACL Two,
  `MarketPrize` / `LeaguePrizeSettle` for prizes, `SeasonHemisphere` for the
  1 August draw; seed in `tools/seed/afc_seed_data.py`; continental toggle in
  `data/league_regions.json` (`asia_oceania`).
- Sources: AFC Champions League Elite 2026/27 Competition Regulations
  (Articles 6–10, 52–53); AFC Champions League Two 2026/27 Competition
  Regulations (Articles 6–10, 52–53); AFC Club Competitions Entry Regulations
  (Edition 2026), Articles 3.6–3.15; AFC 2026/27 slot allocation (published
  24 April 2026, with the ACL Elite expansion to 32); AFC Competitions Calendar
  July 2026 – June 2027.
