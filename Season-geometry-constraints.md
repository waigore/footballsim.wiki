# Season geometry constraints

The season's membership and access invariants: which clubs belong to which
league, which enter Europe and which cup pools they fill. This page is the prose
source of truth. The machine view is `data/season_geometry_constraints.json`, and
the repo mirrors this page at `data/season_geometry_constraints.md`, so both move
in the same change. The checker `python
tools/check_season_geometry_constraints.py --check --print-summary` fails when an
ID is on one side and not the other, when an ID repeats, when an entry has
neither tiers nor a deferral, or when a tier is not A, B or C.

The geometry reads club membership and competition entries but does not own
them: the pyramid swap ([Season](season)), the European entry regeneration
([UEFA club competitions](uefa)) and the cup pool rebuild ([Domestic cups and
supercups](domestic-cups)) are the writers, and this domain only proves their
result.

## The predicates

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | sandbox and tests now; debug builds assert |
| B | Seeded property fuzz | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/season_geometry/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-GEOM-01 | Every active league competition holds exactly the club count its rules declare. Colombia (Primera A 20, Primera B 16), Uruguay (16, 14), Ecuador (16, 10) and Chile (16, 16) are calendar-year tiers held to the same count. Scotland's SPFL League One (`SL1`) and League Two (`SL2`) are 10-club tiers held to the same count. Italy holds Serie A 20, Serie B 20, Serie C three groups of 20 (60) and Serie D nine groups of 18 (162), with every Serie C and Serie D group at its declared size. Switzerland holds the Swiss Super League (`SSL`) at 12 clubs and the Swiss Challenge League (`SCL`) at 10. | A, B, C |
| C-GEOM-02 | A club holds at most one live continental entry **per confederation**; a `drop:` row is the named exception. | A, C |
| C-GEOM-03 | A club relegated out of the deepest active tier keeps its membership: no club sits outside a known league tier. The Portuguese reserve side sent out of the closed LP2 floor is the named exception: it reads RELEGATED and lives in the lower-tier cup pool. Scotland's `SL2` sits on a closed floor of one: the tenth club reads RELEGATED and stays in the tier. In Italy, Serie D is the deepest tier: its bottom two per group read RELEGATED and keep their membership; when Serie D is inactive, Serie C's bottom keeps membership; no club sits outside a known tier. In Switzerland, the Swiss Challenge League sits on a closed floor of one: 10th reads RELEGATED and keeps its membership, with the Promotion League cup stubs only. | A, B, C |
| C-GEOM-04 | A promotion and relegation pair swaps equal sizes, and every branch of a conditional swap is equal: a direct promotion against a direct relegation, and a play-off winner against the conditional relegation (the Dutch nacompetitie, the French Ligue 2 stepladder plus Ligue 1 barrage, the Portuguese two-leg 16th-vs-eligible-LP2 play-off, the Belgian Challenger Pro League two-leg semi-finals plus two-leg final, the Scottish four-club SPFL ladder, the Norwegian OBOS-ligaen step ladder against Eliteserien's 14th, and the two independent Czech two-leg barrages (Chance Liga 15th against the second eligible Chance Národní Liga club, 14th against the third, so one, two or three clubs swap each way) are the conditional cases; a Belgian U23 side never takes a promotion or play-off place, and a senior relegated into the U23's tier stamps RELEGATED · SENIOR ARRIVES; a Greek reserve B side never takes a promotion place and a senior relegated into Super League 2 stamps RELEGATED · SENIOR ENTERED THE TIER). The Colombian, Uruguayan, Ecuadorian and Chilean calendar-year pairs swap two clubs each way directly at season end. Italy's adjacent pairs swap equal sizes: Serie A↔Serie B 3↔3; Serie B↔Serie C 4↔4 (three Serie C group winners plus the `serie_c_twelve` winner against Serie B 18–20 plus the Serie B play-out loser); Serie C↔Serie D 9↔9 (three Serie C 20th-placed clubs plus the six Serie C play-out losers against nine Serie D group winners); every branch is equal, including a U23 replacement promotion. Scotland's four-tier cascade swaps equal sizes at every adjacent pair: `SPL`↔`SCH` one automatic each way (with the `scottish_playoff` winner against `SPL` 11th as the conditional branch), `SCH`↔`SL1` one automatic each way plus the `scottish_lower_playoff` winner against `SCH` 9th (one club each way or none), and `SL1`↔`SL2` one automatic each way plus the same bracket against `SL1` 9th (one club each way or none); a save may run any contiguous run. Switzerland's direct `SSL` 12th↔`SCL` 1st swap is one each way, and the conditional `swiss_barrage` swaps equal sizes: 1 up / 1 down when `SSL` 11th wins (the direct swap only), 2 up / 2 down when `SCL` 2nd wins. | A, C |
| C-GEOM-05 | Cup pool membership matches the designed seeding rules: per-round counts, no double entry, real clubs (the Coupe de France's staggered Round 8 of 92 and Round of 64 of 18, the Taça de Portugal's 24/16/18 stagger, the Croky Cup's 32/16 stagger with the U23 exclusion, the Scottish Cup's 40/12 stagger (10 Championship, 10 League One, 10 League Two and 10 tier-5 stubs in round one, 12 Premiership at the round of 32) and the Scottish League Cup's 22/5 UEFA-bye fields (5 real League One, 10 Championship and 7 non-UEFA Premiership in round one, 5 UEFA Premiership byes), the Greek Football Cup's 50-club stagger (14 Super League 1 clubs at the round of 32 and 36 round-one entrants including 13 eligible Super League 2 clubs, with no reserve B side), the MOL Cup's 48-club stagger (16 Chance Liga clubs at the round of 32 and 32 round-one entrants: the 14 eligible Chance Národní Liga clubs and 18 stub slots, with neither reserve B side; Czechia plays no super cup), the ÖFB-Cup's 64-club round one (12 Austrian Bundesliga clubs, the 12 eligible 2. Liga clubs and 40 Regionalliga stub slots, with none of the four reserve sides; Austria plays no super cup), the Puchar Polski's 64-club round one (18 Ekstraklasa clubs, 18 I liga clubs and 28 II/III liga stub slots), the Copa Colombia's 36-club stagger (the bottom 8 Primera B clubs at round one; 20 Primera A and 8 Primera B clubs at the round of 32), the Copa AUF Uruguay's 32-club round one (16 Primera, 14 Segunda and 2 interior stub slots), the Copa Ecuador's 32-club round one (16 Serie A, 10 Serie B and 6 Segunda Categoría stub slots), the Copa Chile's 32-club round one (16 Primera División and 16 Primera B clubs; Colombia, Uruguay, Ecuador and Chile play no super cup), the DBU Pokalen's 58-club stagger (52 round-one entrants: the 34 lower-league stubs, the 12 Betinia Liga clubs and the bottom six Superliga clubs; the top six Superliga clubs at round two, with the previous winner taking the sixth's round-two slot and dropping the sixth to round one when they finished outside the prior top six; Denmark plays no super cup), and the Trophée des Champions, Supertaça, Taça da Liga, Belgian Super Cup and Superpuchar Polski two-club fields are such pools), and the Coppa Italia's 44-club field (8 Serie A in the round of 16, 12 Serie A + 16 Serie B in round 1, and 4 lowest eligible Serie B clubs plus 4 non-promoted non-U23 Serie C qualifiers in the 4-tie preliminary round; season one's Serie C qualifiers are Catania, Potenza, Ravenna and Union Brescia; no Serie C stub remains, no U23 enters, and the field stays 44 when a U23 reaches Serie B or Serie C is inactive, and the Swiss Cup's 64-club round-one field holds every `SUI` club in `SSL`/`SCL` plus exactly 43 `SUI-*` stubs, never FC Vaduz, and stays 64 whether Vaduz sits in `SSL` (11 + 10 + 43) or `SCL` (12 + 9 + 43), with no Super Cup). | A, C |
| C-GEOM-06 | Cup hosting follows the round's rule: a draw round keeps the first club drawn at home whatever the tiers, only a lower round moves the lower-tier club home, a `lower_two` round moves it only when the second club drawn is two divisions lower, a `champion` round (the Superpuchar Polski) puts the club that entered as league champion at home whichever club is drawn first, the FA Cup's first five proper rounds are marked draw, and the Swiss Cup keeps `lower` hosting through the semi-finals with a neutral Stadion Wankdorf final and no Super Cup. | A, B |
| C-GEOM-07 | The six nacompetitie entrants are exactly four period places plus two by place, with no ineligible, duplicate or Jong club, and every period place is substituted inside its own period. | A, B |
| C-GEOM-08 | Each association's entrants fill its access shape once each, the `playoff` slot kind is filled from the play-off winner only for the Netherlands, Austria and Denmark (so a Portuguese rank-6, Belgian rank-8, Scottish live-rank, Greek rank-12 or Polish rank-15 fill reads the league table), each association reads its own cup, the UEL cup slot is unique per association (so every shipped nation's cup winner holds one slot), the Dutch cup fallback names the 5th (citing C-GEOM-02 for no double entry), and the Austrian play-off field never holds the ÖFB-Cup winner: the bye is the best Championship Group club from 4th down, the semi-final is the next Championship Group club away at the best Qualification Group club over one leg, and the bye club hosts the first leg of the two-leg final. The Danish play-off pairs the highest free Championship-round club (1st–6th) hosting the highest free Qualification-round club (7th–12th) in one leg, never double-enters the DBU Pokalen winner (7th shifts to 8th when 7th won the cup), awards the berth to the guest by walkover when all six top clubs are taken, and skips with UEFA OFF or NO CONTINENTAL SLOT AT THIS RANK when UEFA is off or the live rank has no `playoff` slot. Switzerland's rank-17 shape is `UCL Q2CH = SSL 1st`, `UEL Q2 = SC winner`, `UECL Q2MP = next two eligible SSL clubs`; a `SUI` place pick or cascade fallback never selects a `LIE` club (a Vaduz qualifying finish passes the place down the `SSL` order), while the `LIE` `CUP_ONLY` `UECL Q2MP` slot selects FC Vaduz every season. | A |
| C-GEOM-09 | Spain is a four-tier cascade. La Liga 2 sends four down to Primera Federación and Primera Federación promotes four up (two group champions plus two cross-group ladder winners); Primera Federación sends five per group (ten) down to Segunda Federación and Segunda Federación promotes ten up (five group champions plus five ladder winners). Each adjacent pair swaps equal sizes, and a save may run any contiguous run. | A, B, C |
| C-GEOM-10 | A reserve side never shares its senior's tier and never holds a promotion or play-off place: Spain auto-drops its filial one tier when the senior enters it (and no filial enters La Liga); Portugal sends the filial out of the closed LP2 floor as RELEGATED with the reason SENIOR ENTERED THE TIER and refills the tier from below so it keeps its declared size; Belgium sends the U23 out of the playable CPL as RELEGATED with the reason SENIOR ARRIVES and runs the tier one club smaller, with no refill (and no U23 enters the Croky Cup); Greece bars its reserve B sides from promotion (a place passes down the eligible order), sends a filial out of Super League 2 as RELEGATED with the reason SENIOR ENTERED THE TIER when its senior is relegated, and refills the division to 16 from senior Gamma Ethniki stubs, with no B side promoted or added; Czechia does the same for Slavia Prague B and Baník Ostrava B in the Chance Národní Liga (no promotion or barrage place, out with SENIOR ENTERED THE TIER, refill to 16 from senior MOL Cup stubs, never a B-named stub), and Austria does the same for FC Liefering, Rapid Wien II, Sturm Graz II and Austria Wien II in 2. Liga (no promotion place, out with SENIOR ENTERED THE TIER, bottom three out as RELEGATED, refill to 16 from senior ÖFB-Cup stubs); Italy's Serie A U23 sides never sit in Serie A, never share their parent's tier, are skipped in the eligible order when the destination is not strictly below the parent, and on unavoidable cohabitation auto-drop one tier with the reason SENIOR ENTERED THE TIER while the receiving and vacated tiers keep their exact counts; an SD expulsion activates one seeded reserve stub and keeps SD at 162. | A |
| C-GEOM-11 | Domestic projection for final standings matches `LeaguePyramid`, `LeagueDirectSwap`, `LeaguePromotion`, `LeagueSpainPyramid` and `LeagueItalyPyramid` automatic movers, filial skips, cohabitation drops, `serie_c_twelve`, the six Serie C play-outs and the Coppa Italia qualifier selection with zero mutation. | A |
| C-GEOM-12 | A split league partitions its locked table into disjoint bands. Band size, legs per pair and rounds per band are that league's own: every pre-split fixture has played, the bands are disjoint and exhaustive, each band's rounds stay inside the band, and no fixture crosses a band. A locked band plays no extra round. Scotland's two halves of six (five rounds, one meeting per pair), Greece's bands of four, four and six after matchday 26 (six, six and ten extra matchdays, two meetings per pair, middle band on half points rounded up), and Czechia's Chance Liga bands of six, four and six after matchday 30 (five extra matchdays in the top and bottom bands, one meeting per pair, top three seeds hosting three, the middle four locked), and Austria's Bundesliga groups of six and six after matchday 22 (ten extra matchdays, two meetings per pair, every point carried, 1–6 always above 7–12), and K League 1's Final A and Final B of six and six after matchday 33 (five extra matchdays, one meeting per pair, ties inside a band on goals scored before goal difference), Denmark's 3F Superliga and Betinia Liga bands of six and six after matchday 22 (ten extra matchdays, two meetings per pair, every point carried, 1–6 always above 7–12), and Switzerland's `SSL` halves of six after matchday 33 (five extra matchdays, one meeting per pair, every point carried, 1–6 always above 7–12) are the proved cases. | A, B, C |
| C-GEOM-13 | Turkey's 1. Lig play-off ladder is a valid geometry: where a tier carries `turkey_playoff`, the league declares 20 clubs over 38 matchdays with two automatic promotions, five play-off places, a closed floor of four and no direct relegation, and the tier above relegates three so the ladder fills the third promotion. | A |
| C-GEOM-14 | Norway's OBOS-ligaen step ladder is a valid geometry: where a tier carries `norway_step_ladder`, the league declares 16 clubs over 30 matchdays with two automatic promotions, four play-off places, a closed floor of two and no direct relegation, and the tier above relegates two with one relegation play-off place so the ladder winner meets Eliteserien's 14th. | A |
| C-GEOM-15 | Poland's I liga play-off is a valid geometry: where a tier carries `poland_pl1`, the league declares 18 clubs over 34 matchdays with two automatic promotions, four play-off places (3rd hosts 6th and 4th hosts 5th in single-leg semi-finals, the higher regular-season seed hosts the single-leg final), a closed floor of three and no direct relegation, and the tier above relegates three so the play-off winner fills the third promotion; the play-off is skipped on an Ekstraklasa-only save. | A |
| C-GEOM-16 | A closed league is a valid geometry: where a tier carries `closed`, it declares no promotion, promotion play-off, relegation, relegation play-off, play-out or floor places, it is the only tier in its country chain and never joins a promotion or relegation pair, and its `finals` block takes six qualifiers through a single-leg elimination final (3rd hosts 6th, 4th hosts 5th), two-leg semi-finals and a single-leg grand final. | A |
| C-GEOM-17 | The Australia Cup pool is a valid geometry: where `AUC` is seeded, all 32 clubs enter the round of 32, no other round is pre-seeded, and no New Zealand club enters. | A, C |
| C-GEOM-18 | The live Finals Series is a well-formed bracket: each drawn round holds the ties its `finals` block names, seeded from the final ladder and the winners of the round before (the higher-placed club hosts a single-leg tie, the lower-placed club hosts the first leg of a two-leg tie), no round is drawn before the round ahead of it is won, every winner played the tie, and once the Grand Final is won the season records exactly one Premiers (1st on the ladder) and one Champions (the Grand Final winner); before then it records none. | A, B, C |
| C-GEOM-19 | Japan's J2 play-off is a valid geometry: where a tier carries `japan_playoff`, the league declares 20 clubs over 38 matchdays with two automatic promotions, four play-off places, a closed floor of three and no direct relegation, and the tier above relegates three; its play-off law is single-leg semi-finals (3rd hosts 6th, 4th hosts 5th) and a single-leg final hosted by the higher seed, with no extra time or penalties and the higher seed through when level after 90 minutes; a built bracket holds exactly those ties, every tie is hosted by the higher seed and won by the side ahead (the higher seed when level), and the final's winner is the promoted club. | A, B, C |
| C-GEOM-20 | Japan's cup pools are a valid geometry: where `EMPC` is seeded, every J1 and J2 club enters together in its league-entry round (the last round its rules seed: round one for the 64-club field where all clubs enter at once), any earlier seeded round holds only stub slots and no later round is pre-seeded; where `LEVC` is seeded, its 60-club field puts exactly four J1 clubs in the second round, each an AFC entrant or a previous J1 top-four finisher, and every other entrant is a J1 or J2 club or a stub slot; Japan ships no super cup. | A, B, C |
| C-GEOM-21 | The A-League Men's projected Asian places are a valid geometry: only an Australian club holds an AFC band, so a New Zealand club never does whatever its ladder place, and the league holds at most two AFC Champions League Elite places (league stage, then play-off) and one AFC Champions League Two place. | A, B, C |
| C-GEOM-22 | The K League promotion-relegation play-off is a valid geometry: where a tier carries `korea_playoff`, it declares 14 clubs with one automatic promotion, four play-off places and no relegation, and K League 1 declares 12 clubs with one direct relegation and two relegation play-off places; its ladder law is single-leg ties (4th hosts 5th, then 3rd hosts that winner) with no extra time or penalties and the higher place through when level; its cross-tier law is two-leg ties (K League 1 11th v K League 2 2nd, K League 1 10th v the ladder winner) opened at the K League 2 club, with no away goals, extra time on the second leg, then penalties, and a foreign cap of four; a built bracket holds exactly those ties, the aggregate is the sum of its legs, every tie is won by the side ahead or by the shoot-out, and the clubs it promotes and relegates are the cross-tier winners and the K League 1 clubs they beat. | A, B, C |
| C-GEOM-23 | The Korea Cup pool is a valid geometry: where `KORC` is seeded, the round of 32 holds every K League 1 club and every K League 2 club once plus six K3/K4 stub slots; no other round is pre-seeded, the field is 32 clubs, and South Korea ships no super cup. | A, B, C |
| C-GEOM-24 | Pyramid links are a valid geometry: the pyramid registry (the shipped chains plus each league competition's `link` rules object) seats every competition in at most one chain and never leaves a chain empty; every declared link resolves (a `standalone` link opens a fresh chain, an `attach_below` link hangs under its parent's bottom tier, a `replace_tier` link takes a shipped tier's slot, and no link sits in a cycle); and every adjacent active pair has exactly one settle path: a direct swap (the lower tier has no play-off format or `argentina_apn` and the upper tier has no relegation play-off), a play-off ladder, or the Bundesliga relegation tie. | A, B, C |
| C-GEOM-25 | Rule-driven splits are a valid geometry: every active league whose rules declare `split_after` and that no shipped split module owns locks its table into the bands its rules declare (`split_bands`, or equal `split_size` bands) once the pre-split rounds are complete; the bands partition the league with each club in exactly one band at its declared size; every post-split fixture pairs two clubs of the same band; and the post-split field holds each band's round-robin once, or twice when the rules leave room for a home-and-away round. | A, B, C |
| C-GEOM-26 | Sourced cups are a valid geometry: every active cup whose rules carry `entrant_sources` seats, in each source's round, every club of each league an `all_of_league` or `tier_range` source names; and every entrant of the cup is explained by a source in its round (a club of a named league, a `top_n_of_league` club of its league, an `explicit_clubs` club, a stub of the `stub_pool` nation), save at most one unexplained club per `cup_winner` slot. | A, B, C |
| C-GEOM-27 | The DBU Pokalen's two-legged rounds are a valid geometry: round 2 draws no current-season Superliga club against another, and every completed quarter-final and semi-final is a two-leg tie whose aggregate (the sum of both legs) decides the winner with no away-goals tiebreak; a level aggregate goes to a shoot-out after the second leg. | A |
| C-GEOM-28 | Switzerland's cross-border invariants: FC Vaduz is the only `LIE` club in `SSL`/`SCL`; FC Vaduz never enters the Swiss Cup; the Swiss Cup (`SC`) always holds 64 round-one entrants with 43 `SUI-*` stubs whether Vaduz sits in `SSL` (11 + 10 + 43) or `SCL` (12 + 9 + 43); no `SUI` UEFA place ever selects a `LIE` club and a Vaduz qualifying finish passes that place down the `SSL` order; the `LIE` `UECL Q2MP` slot selects FC Vaduz every season with source `LIECHTENSTEIN CUP WINNER`; FC Vaduz is never recorded as Swiss champion; and no duplicate `LIE` club exists. | A, B, C |
| C-GEOM-29 | Italy is a four-tier cascade. Serie A and Serie B hold 20 clubs each, Serie C holds three groups of 20 (60) and Serie D nine groups of 18 (162, closed floor); Serie A↔Serie B swaps 3↔3, Serie B↔Serie C 4↔4 (three group winners plus the `serie_c_twelve` winner against Serie B 18–20 plus its play-out loser) and Serie C↔Serie D 9↔9 (each Serie D group winner against the three Serie C 20ths plus the six play-out losers); every post-rollover tier keeps 3×20 and 9×18 regional groups, and a save may run any contiguous run. | A, B, C |
| C-GEOM-30 | The SPFL lower play-off (`scottish_lower_playoff`) is the geometry of each cross-tier bracket. Where a tier carries `scottish_lower_playoff`, it declares 10 clubs over 36 matchdays with one automatic promotion and three promotion play-off places; the tier above declares one direct relegation place and one relegation play-off place. The four-club bracket pairs the upper tier's 9th (#1 seed) with the lower tier's 4th (#4) in one two-leg semi-final and the lower tier's 2nd (#2) with its 3rd (#3) in the other, each supported by the lower seed hosting the first leg and the higher seed the second; the two winners meet in a two-leg final with the higher seed hosting the second leg; a level aggregate plays extra time then penalties with no away goals; a lower-tier final win swaps one club each way with the upper tier's 9th and an upper-tier win swaps none; and the bracket is skipped with no swap when either adjacent tier is inactive. | A, B, C |

**Greece (agreed on #1886, proof on the sim issue).** Super League 1 generalizes
`C-GEOM-12`: after matchday 26 the table locks into three disjoint bands of 4,
4 and 6; each band plays only inside itself (6, 6 and 10 extra matchdays); the
middle band starts on regular-season points halved and rounded up; the final
order stays band-locked. Scotland's two halves of six stay the special case the
row above already proves. Super League 2's reserve sides extend `C-GEOM-03`,
`C-GEOM-04` and `C-GEOM-10`: no promotion, a parent-relegation drop that reads
`RELEGATED · SENIOR ENTERED THE TIER`, and a refill from senior Gamma Ethniki
stubs so the league holds 16. The Greek Football Cup's 50-club field is a
`C-GEOM-05` pool, its lower hosting is `C-GEOM-06`, and the rank-12 cup slot is
the `C-GEOM-08` per-association reading. Those rows change when the sim issue
lands the proof.

**Czechia (proved on #1895).** Chance Liga uses the same
per-band reading of `C-GEOM-12`: after matchday 30 the table locks into three
disjoint bands of 6, 4 and 6; the championship and relegation bands each play
five single-round-robin matchdays inside the band (top three host three, bottom
three host two); the middle band plays none; the final order stays band-locked
(1–6 above 7–10 above 11–16). One rewrite covers Greece and Czechia. The two-leg
barrages (Chance Liga 14th against Chance Národní Liga 3rd, and 15th against
2nd) and the Chance Národní Liga reserve sides extend `C-GEOM-03`, `C-GEOM-04`
and `C-GEOM-10`: a B team passes a promotion or barrage place down, a bottom-two
finish or a parent drop reads `RELEGATED` (the parent drop adds
`SENIOR ENTERED THE TIER`), and the division refills to 16. The MOL Cup's
48-club field is a `C-GEOM-05` pool, its lower hosting is `C-GEOM-06`, Czechia
ships no Super Cup, and the rank-9 cup slot is the `C-GEOM-08` per-association
reading. `C-GEOM-12` proves the 6/4/6 one-leg split from `cz1_split_lock`,
`C-GEOM-05` checks the 48-club MOL Cup field, and the barrage and reserve rows
run on the live season settle.

**Austria (agreed on #1897, proof on the sim issue).** The Austrian Bundesliga
uses the same per-band reading of `C-GEOM-12`, and the shared rewrite takes a
**legs-per-pair** value per league: after matchday 22 the table locks into two
disjoint bands of 6 and 6, and each band plays a double round-robin inside
itself (two legs per pair, 10 matchdays, 30 fixtures per band, 60 after the
split), where Czechia's bands play one leg per pair. Every point carries; the
final order stays band-locked (1–6 above 7–12). The Austrian Conference League
play-off extends `C-GEOM-08`: the `playoff` slot is filled from the play-off
winner for the Netherlands **and** Austria, the ÖFB-Cup winner never enters the
play-off, the bye falls to the best Championship Group club from 4th down that
is not the cup winner, the next Championship Group club meets the best
Qualification Group club in a one-leg semi-final hosted by the Qualification
Group club, the bye club hosts the first leg of the two-leg final, and every
cup-winner finish (1st–12th, a 2. Liga club or a stub) hands over a valid
second Conference League place. The four 2. Liga reserve sides (FC Liefering,
Rapid Wien II, Sturm Graz II, Austria Wien II) extend `C-GEOM-03`, `C-GEOM-04`
and `C-GEOM-10`: no promotion, a bottom-three finish or a parent drop reads
`RELEGATED` (the parent drop adds `SENIOR ENTERED THE TIER`), the floor is
closed, and the division refills to 16 from senior Regionalliga stubs. The
ÖFB-Cup's 64-club all-in-round-1 field (reserves left out) is a `C-GEOM-05`
pool, its lower hosting through the semi-finals is `C-GEOM-06`, Austria ships
no Supercup, and the rank-13 cup slot is the `C-GEOM-08` per-association
reading. Those rows change when the sim issue lands the proof.

**Norway (agreed on #1907, proof on the sim issue).** Eliteserien and
OBOS-ligaen are 16-club, 30-matchday leagues with no split, so they do not extend
`C-GEOM-12`. OBOS-ligaen's 3rd–6th single-leg step-ladder and the two-leg final
against Eliteserien's 14th extend `C-GEOM-04` (every branch swaps equal sizes:
the conditional final is 2 up / 2 down or 3 up / 3 down) and `C-GEOM-03` (the
bottom two read `RELEGATED` on a closed floor, because PostNord-ligaen is cup
stubs only). The NM Cupen's 64-club all-in-round-1 field is a `C-GEOM-05` pool,
its lower hosting through the semi-finals is `C-GEOM-06`, Norway ships no Super
Cup, and the rank-11 cup slot is the `C-GEOM-08` per-association reading. The
calendar-year cycle cites `C-ROLL-01`/`C-ROLL-02` for its scoped December
rollover rather than restating them here. Those rows change when the sim issue
lands the proof.

**Sweden (agreed on #2364, proof on the sim issue #2365).** Allsvenskan and
Superettan are 16-club, 30-matchday leagues with no split, so they extend
`C-GEOM-01` (16 and 16) and not `C-GEOM-12`. The direct two-up / two-down swap
and the two-stage `sweden_playoff` extend `C-GEOM-04` (every branch swaps equal
sizes: 2 up / 2 down when Allsvenskan's 14th wins the final, 3 up / 3 down when
the Superettan side wins), and the Superettan bottom two reading `RELEGATED` on
a closed floor extends `C-GEOM-03` (Ettan is cup stubs only). The play-off's own
shape — Superettan 3rd v 4th over two legs with 4th hosting first, its winner v
Allsvenskan 14th over two legs with the Superettan side hosting first, skipped
when Superettan is inactive — takes the next free `C-GEOM` predicate. Svenska
Cupen's 64-club all-in-round-1 field with no Super Cup is a `C-GEOM-05` pool, its
lower hosting through the semi-finals and neutral Strawberry Arena final are
`C-GEOM-06`, and the rank-20 cup slot is the `C-GEOM-08` per-association
reading. The `sweden` calendar-year cycle cites `C-ROLL-01`/`C-ROLL-02` for its
scoped December rollover and `C-UEFA-10` for cross-cycle projection parity
([DR-20261223-03](dr-20261223-03)). Those rows change when the sim issue lands
the proof.

**Turkey (agreed on #1878, proof on the sim issue).** The 1. Lig play-off ladder
is `C-GEOM-13`: a 20-club, 38-matchday league promotes 1st and 2nd automatically
and settles the third promotion between 3rd and the 4th–7th single-leg quarters,
two-leg semi-final and neutral Atatürk final, with the bottom four reading
`RELEGATED` on a closed floor of four and no direct relegation. The equal
three-up, three-down swap with the 18-club Süper Lig extends `C-GEOM-04`. The
Türkiye Kupası's 54-club field (16 lower-tier stubs in round 1, the 20 1. Lig
clubs in round 2, the 18 Süper Lig clubs in round 32) is a `C-GEOM-05` pool,
its lower hosting through the semi-finals is `C-GEOM-06`, and the rank-10 UEL
play-off cup slot is the `C-GEOM-08` per-association reading. The row above is
live; the remaining tiers follow when the sim issue lands the proof.

Brazil and Argentina extend these predicates rather than adding new ones:
`C-GEOM-01` covers 20/20 (`BSA`/`BSB`), 30 in two 15-club zones (`APD`) and 36 in
two 18-club zones (`APN`); `C-GEOM-03` keeps Série B's and Primera Nacional's
bottom `RELEGATED` only; `C-GEOM-04` covers the 4 up / 4 down and 2 up / 2 down
swaps, including Argentina's Annual + Promedio bottom-overlap fallback; `C-GEOM-05`
covers the Copa do Brasil and Copa Argentina pools; `C-GEOM-06` covers the neutral
Copa Argentina rounds. `C-GEOM-02` is generalized from "European entry" to "per
confederation", so a club may hold one UEFA entry and one CONMEBOL entry, never
two of either, with `drop:` the named exception
([DR-20261204-01](dr-20261204-01)).

Colombia, Uruguay, Ecuador and Chile extend the same predicates: `C-GEOM-01`
covers the eight calendar-year tiers, `C-GEOM-04` their direct two-up / two-down
swaps, and `C-GEOM-05` the Copa Colombia, Copa AUF Uruguay, Copa Ecuador and
Copa Chile pools ([DR-20261222-05](dr-20261222-05)).

**South Korea (proved on #2288).** K League 1's Final A / Final B is the
two-bands-of-six reading of `C-GEOM-12` after matchday 33, with goals scored
ranked before goal difference inside each band. `C-GEOM-22` proves the K League
2 single-leg ladder and both two-leg promotion-relegation ties (opened at the K
League 2 club, no away goals, extra time then penalties), and `C-GEOM-23` the
single-round 32-club Korea Cup pool. The calendar-year cycle cites `C-ROLL-01` for
its scoped December rollover ([DR-20261222-08](dr-20261222-08)).

**Custom competitions (proved on #2416).** `C-GEOM-24` proves the pyramid
registry that custom leagues extend: one chain per competition, every link
resolved without a cycle, and one settle path per adjacent pair. `C-GEOM-25`
proves the splits a custom league declares in its rules, and `C-GEOM-26` that
every entrant of a sourced cup is explained by one of its sources. Shipped
splits and cup pools stay on `C-GEOM-12` and `C-GEOM-05`
([DR-20261224-02](dr-20261224-02)).

**Denmark (proved on #2359).** The 3F Superliga and Betinia Liga add the
six-and-six reading of `C-GEOM-12` after matchday 22 (ten extra matchdays, two
meetings per pair, every point carried, 1–6 always above 7–12). `C-GEOM-08`
extends the `playoff` slot to Denmark with the dynamic host/guest pairing, the
7th-won-the-cup shift to 8th, the walkover when all six top clubs are taken and
the UEFA-off / no-slot skips, and `C-GEOM-27` proves the DBU Pokalen round-two
separation and two-legged aggregate rounds ([DR-20261223-01](dr-20261223-01)).

**Scotland (agreed on #2422, proof on the Sim sub-issue #2425).** Scotland's
four-tier chain extends `C-GEOM-01`, `C-GEOM-03`, `C-GEOM-04` and `C-GEOM-05`:
League One (`SL1`) and League Two (`SL2`) hold 10 clubs over 36 matchdays, `SL2`
sits on a closed floor of one, the Championship opens its floor with one direct
drop and one play-off place, and `SCUP` (52) and `SLC` (27) use the 10
Championship, 10 League One and 10 League Two clubs plus 10 tier-5 stubs (round
one), 12 Premiership (round of 32), and 5 real League One + 10 Championship + 7
non-UEFA Premiership (round one) + 5 UEFA Premiership byes (round of 16).
`C-GEOM-30` (the next free number: `C-GEOM-24` is the pyramid-link predicate,
`C-GEOM-28` is claimed by Switzerland #2555 and `C-GEOM-29` belongs to Italy
#2586) proves the `scottish_lower_playoff` four-club cross-tier bracket: upper
9th (#1) v lower 4th (#4) and lower 2nd (#2) v lower 3rd (#3) over two legs with
the lower seed hosting leg one; the two winners meet in a two-leg final with the
higher seed hosting leg two; aggregate, then extra time, then penalties, no away
goals; a lower-tier win swaps one club each way, an upper-tier win swaps none;
skipped with no swap when either adjacent tier is inactive. The registry,
mirror, oracle, fuzz and Alloy proofs mirror this prose in #2425
([DR-20261225-20](dr-20261225-20)).

**Italy (agreed on #2586, proof on the Sim sub-issue #2588).** Italy is a
four-tier cascade. `C-GEOM-29` (parallel to Spain's `C-GEOM-09`; `C-GEOM-28` is
claimed by Switzerland #2555) proves the outer counts: Serie A 20, Serie B 20,
Serie C 3×20 (60) and Serie D 9×18 (162, closed floor), the 3↔3, 4↔4 and 9↔9
swaps (three Serie C group winners plus the `serie_c_twelve` winner against
Serie B 18–20 plus its play-out loser; Serie C's three 20th-placed clubs plus
its six play-out losers against nine Serie D group winners), post-rollover
3×20 and 9×18 regional groups, and any contiguous run of the four tiers.
`C-GEOM-01`, `C-GEOM-03` and `C-GEOM-04` carry the Italian group sizes, the
Serie D closed floor (and Serie C's when `SD` is inactive) and the equal-size
Italian swaps including a U23 replacement promotion. `C-GEOM-05` holds the
Coppa Italia 44-club field: 8 Serie A in the round of 16, 12 Serie A + 16
Serie B in round 1, and 8 preliminary entrants (4 lowest eligible Serie B + 4
non-promoted non-U23 Serie C qualifiers — season one's Catania, Potenza, Ravenna
and Union Brescia), with no Serie C stub, no U23, and the field kept at 44 when
a U23 reaches Serie B or Serie C is inactive. `C-GEOM-10` carries the Serie A
U23 law: never Serie A, never the parent's tier, skipped in the eligible order
when the destination is not strictly below the parent, auto-drop one tier with
`SENIOR ENTERED THE TIER` and a replacement promotion on unavoidable
cohabitation, and an `SD` expulsion activating one seeded reserve stub while
`SD` stays 162. `C-GEOM-11` extends the domestic projection to
`LeagueItalyPyramid`, `serie_c_twelve`, the six Serie C play-outs and the
Coppa Italia qualifier selection. The registry, mirror, oracle, fuzz and Alloy
proofs mirror this prose in #2588 ([DR-20261225-19](dr-20261225-19)).

**Switzerland (agreed on #2556, proof on the Sim sub-issue #2558).**
Switzerland's two-tier pyramid extends `C-GEOM-01` (`SSL` 12, `SCL` 10),
`C-GEOM-03` (`SCL` on a closed floor of one, the Promotion League cup stubs
only), `C-GEOM-04` (direct `SSL` 12th↔`SCL` 1st one each way; the conditional
`swiss_barrage` equal branches of 1 up / 1 down or 2 up / 2 down),
`C-GEOM-05` and `C-GEOM-06` (the 64-club `SC` round-one field — every `SUI`
club in `SSL`/`SCL` plus 43 `SUI-*` stubs, never FC Vaduz — with `lower`
hosting through the semi-finals, a neutral Stadion Wankdorf final and no Super
Cup), and `C-GEOM-08` (rank-17 `SUI` shape: `UCL Q2CH = SSL 1st`,
`UEL Q2 = SC winner`, `UECL Q2MP = next two eligible SSL clubs`, with a `SUI`
pick or cascade fallback never selecting a `LIE` club and Vaduz's finish
passing the place down the `SSL` order, while Liechtenstein's `CUP_ONLY`
`UECL Q2MP` slot selects FC Vaduz every season). `C-GEOM-12` adds the `SSL`
33+5 split under `ssl_split_lock`: after 198 pre-split fixtures the top six
(Championship Group) and bottom six (Relegation Group) lock; 30 post-split
fixtures over five rounds stay inside each band with one meeting per pair;
every point carries in full; the final order is band-locked; the lock clears on
rollover; and an `SSL`-only save skips the Barrage and keeps its 12 clubs.
`C-GEOM-28` proves the Swiss cross-border invariants: one `LIE` club (FC
Vaduz) in `SSL`/`SCL`, never in `SC`, the 64-club `SC` pool in both Vaduz tier
states, no `SUI` place ever selecting a `LIE` club with Vaduz passes down, the
`LIE` `CUP_ONLY` slot always FC Vaduz with source `LIECHTENSTEIN CUP WINNER`,
Vaduz never recorded as Swiss champion, and no duplicate `LIE` club. The
registry, mirror, oracle, fuzz and Alloy proofs mirror this prose in #2558
([DR-20261225-21](dr-20261225-21)).

## The silent drift this domain fixes

Club counts, unique membership and access bands are facts spread across the
pyramid swap, the playoffs, the relegation tie, the European entry list and the
cup pools. A silent extra club, a double European entry or a cup pool that drops
a stub looks exactly like a result. The oracle reads the committed tables after
the settle and the entry regeneration and reports any id the writers break.

Three exceptions are named, not breaches. The **deepest tier** has no tier below
it, so a relegation there changes no membership and only the zone label reads
`RELEGATED` (`C-GEOM-03`). The **European drop-down** lets an eliminated club
keep its original live entry and add a `drop:` row in the competition below, so
only non-drop rows count (`C-GEOM-02`). The Portuguese reserve sent out of the
closed LP2 floor is the third named case: it keeps its club identity, reads
`RELEGATED` with the reason `SENIOR ENTERED THE TIER`, and is replaced from
below so LP2 holds 18 (`C-GEOM-03`, `C-GEOM-10`).

## The defect the cup invariant catches

The pyramid swap rewrites a moved club's `competition_member` and
`club.competition_id`; it does not carry the club's cup or European rows, which
the rollover's entry regeneration and cup pool rebuild repopulate afterwards. So
the cup pool is only consistent at the end of a rollover, which is why the
dispatch point belongs there and lands with the shared hook in #676
(`C-GEOM-05`). The suite proves the committed pools match the designed per-round
counts, that no club enters a cup twice, and that every member is a real club.

## Plant corpus

`data/season_geometry_plants.json` names every known-defect plant once: `name`,
its expected `C-*` id, the `scope`, `sql`, and, for the tier-C plants, an
`alloy.broken` stem under `tools/formal/season_geometry/broken/`. A plant flagged
`miss` is the must-miss control: its SQL touches no checked column, so it must
never report its id. `--plants` fails when a plant id is absent from the
registry, a scope is unknown, a mapped broken variant is missing, a variant has
no plant, or the corpus holds no control.

## Tier C: the Alloy model

`tools/formal/season_geometry/model.als` declares every tier-C ID and checks it
at a finite scope: a `League` with its declared and actual member sets, a `Cup`
with entrants and a club-to-round relation, a `Club` with its league and European
memberships, and a `Link` with its promotes and relegates sets. Each file under
`broken/` removes one fact and must produce a counterexample; the model must also
be satisfiable. It runs on CI tier 2 against a pinned Alloy 6.2.0 jar, never
during gameplay.

## The UEFA access domain (cited, not extended)

Live European places, pots and the league-phase closure are proved in their own
domain, `uefa-access` (`C-UEFA-01`…`C-UEFA-09`), at
[UEFA access constraints](uefa-access-constraints). This page keeps the club,
league and cup membership and cites it: a club still holds one live European
entry (`C-GEOM-02`) whatever the access rebuild writes, and the access domain
cites that fact rather than restating it. The two move together — see
[DR-20261203-09](dr-20261203-09).

## Where the rules live

- The pyramid swap and the tie: [Season](season) and
  [Multi-season](multi-season).
- Who enters Europe and where they drop: [UEFA club competitions](uefa).
- Cup pools and their seeding: [Domestic cups and supercups](domestic-cups).

## For agents

- Registry: `data/season_geometry_constraints.json`; mirror: this page.
- Checker: `python tools/constraints/check.py --domain season_geometry --check
  --print-summary`, `--plants`, `--alloy
  tools/formal/season_geometry/model.als`, `--oracle
  scripts/sim/league/geometry_constraints.gd`.
- Domain id `season-geometry`; family token `GEOM`. Owns the `C-GEOM-*`
  predicates; cites the pyramid, European and cup writers. Cross-domain
  resolution and the settle/rollover dispatch hook land with the ownership map
  in #676.
- Do not carry IDs in `.gd` comments; the comment ban forbids it. The registry is
  the machine view.
