# Domestic cups and supercups

The domestic cups run **beside the leagues on the same season clock**: England's
FA Cup, Carabao Cup and Community Shield; Spain's Copa del Rey and Supercopa;
Germany's DFB-Pokal and DFL-Supercup; Italy's Coppa Italia and Supercoppa
Italiana; the Netherlands' KNVB Beker and Johan Cruijff Schaal; France's Coupe de
France and Trophée des Champions; Portugal's Taça de Portugal, Taça da Liga and
Supertaça Cândido de Oliveira; Belgium's Croky Cup and Belgian Super Cup; Scotland's Scottish Cup and
Scottish League Cup (no Super Cup); Switzerland's Swiss Cup (no Super Cup); Greece's Greek Football Cup and Greek Super
Cup; Turkey's Türkiye Kupası and Süper Kupa; Czechia's MOL Cup (no Super Cup); Austria's ÖFB-Cup (no Supercup); Norway's NM Cupen (no Super Cup);
Denmark's DBU Pokalen (no Danish Super Cup); Sweden's Svenska Cupen (no Swedish Super Cup); Poland's Puchar Polski and Superpuchar Polski;
Brazil's Copa do Brasil and Supercopa Rei;
Argentina's Copa Argentina and Supercopa Argentina; and the Copa Colombia,
Copa AUF Uruguay, Copa Ecuador and Copa Chile (no super cups).
Each is a competition in the save, with its own entrants, rounds, draws, fixtures
and winner. The screens live in [UX — Cups](ux/cups) and the data model in
[DR-20261128-17](dr-20261128-17); the South American pair add
[DR-20261204-01](dr-20261204-01), Colombia, Uruguay, Ecuador and Chile
[DR-20261222-05](dr-20261222-05), Denmark the DBU Pokalen
[DR-20261223-01](dr-20261223-01), Sweden Svenska Cupen
[DR-20261223-03](dr-20261223-03), and Switzerland the Swiss Cup
[DR-20261225-21](dr-20261225-21).

The domestic league pages stay the mechanics source of truth for their own
leagues. This page covers only the cups, and its tie rules are the ones the
league play-offs already use — extra time and penalties, no away goals.

**Friendly cups are not domestic cups.** The pre-season exhibition cups (Audi
Cup, classic Emirates Cup, International Champions Cup and each nation's hosted
cup) run on the calendar before matchweek one, carry no prize money or podium
honours, and never touch the table, cup-tied records, season stats or cards; see
[Friendlies (pre-season)](friendlies). Supercups remain competitive and keep
their reserved dates ahead of friendly minting.

## What a save runs

| Country | Cup (`id`) | Clubs | Shape | Winner enters |
|---------|-----------|------:|-------|---------------|
| England | FA Cup (`FAC`) | 124 | 8 single-leg rounds | UEL league phase |
| England | Carabao Cup (`EFLC`) | 92 | 7 rounds, two-leg semi-finals | UECL play-off round |
| England | Community Shield (`CS`) | 2 | one match | no place |
| Spain | Copa del Rey (`CDR`) | 126 | preliminary (two legs), 6 single-leg rounds, two-leg semis | UEL league phase |
| Spain | Supercopa de España (`SCE`) | 4 | semi-finals and final | no place |
| Germany | DFB-Pokal (`DFBP`) | 64 | 6 single-leg rounds | UEL league phase |
| Germany | DFL-Supercup (`DFLS`) | 2 | one match | no place |
| Italy | Coppa Italia (`CI`) | 44 | 7 rounds, two-leg semi-finals | UEL league phase |
| Italy | Supercoppa Italiana (`SCI`) | 2 | one match | no place |
| Netherlands | KNVB Beker (`KNVB`) | 64 | 6 single-leg rounds | UEL league phase |
| Netherlands | Johan Cruijff Schaal (`JCS`) | 2 | one match | no place |
| France | Coupe de France (`CDF`) | 110 | Round 8 (46 ties) then Round of 64 → final, single-leg | UEL league phase |
| France | Trophée des Champions (`TDC`) | 2 | one match, neutral venue | no place |
| Portugal | Taça de Portugal (`TDP`) | 58 | R1–QF single leg, two-leg semis, neutral final | UEL league phase |
| Portugal | Taça da Liga (`TDL`) | 8 | seeded single-leg QF, Final Four at Braga | no place |
| Portugal | Supertaça (`SCO`) | 2 | one match, neutral venue | no place |
| Belgium | Croky Cup (`CC`) | 48 | early round 32, round of 32 16, two-leg semis, neutral final | UEL play-off round |
| Belgium | Belgian Super Cup (`BSC`) | 2 | one match at the champion's ground | no place |
| Scotland | Scottish Cup (`SCUP`) | 52 | R1–QF single leg, neutral Hampden Park semis and final | UEL Q3 main path |
| Scotland | Scottish League Cup (`SLC`) | 27 | UEFA-bye knockout, R1 22 + five R16 byes, neutral Hampden Park semis and final | no place |
| Switzerland | Swiss Cup (`SC`) | 64 | 6 single-leg rounds, neutral Stadion Wankdorf final | UEL second qualifying round |
| Turkey | Türkiye Kupası (`TK`) | 54 | R1–SF single leg, neutral final | UEL play-off round |
| Turkey | Süper Kupa (`TSK`) | 4 | January semi-finals and final, neutral venues | no place |
| Greece | Greek Football Cup (`GFC`) | 50 | R1–QF single leg, two-leg semis, neutral final | UEL play-off round |
| Greece | Greek Super Cup (`GSC`) | 2 | one August match, neutral venue | no place |
| Czechia | MOL Cup (`CZC`) | 48 | R1–SF single leg, neutral final | UEL play-off round |
| Austria | ÖFB-Cup (`OFC`) | 64 | R1–SF single leg, neutral final | UEL Q3 main path |
| Norway | NM Cupen (`NMC`) | 64 | R1–SF single leg, neutral final | UEL play-off round |
| Poland | Puchar Polski (`PP`) | 64 | R1–SF single leg, neutral final | UEL Q3 main path |
| Poland | Superpuchar Polski (`SPP`) | 2 | one August match at the champion's ground, straight to penalties | no place |
| Brazil | Copa do Brasil (`CDB`) | 92 | R1–R2 single-leg, R3–final two legs | LIB group stage |
| Brazil | Supercopa Rei (`SCB`) | 2 | one match, neutral venue | no place |
| Argentina | Copa Argentina (`CAR`) | 64 | 6 single-leg neutral-venue rounds | LIB group stage |
| Argentina | Supercopa Argentina (`SCA`) | 2 | one match, neutral venue | no place |
| Colombia | Copa Colombia (`CCO`) | 36 | R1 single leg, R32–SF two legs, single-leg final | LIB group stage |
| Uruguay | Copa AUF Uruguay (`CAU`) | 32 | single-leg rounds, lower-tier hosts; SF and final at the Estadio Centenario | LIB group stage |
| Ecuador | Copa Ecuador (`CEC`) | 32 | single-leg rounds, lower-tier hosts, neutral final | LIB group stage |
| Chile | Copa Chile (`CCH`) | 32 | single-leg rounds, lower-tier hosts, neutral final | LIB group stage |
| Australia | Australia Cup (`AUC`) | 32 | 5 single-leg rounds (R32–SF lower-tier hosts, neutral AAMI Park final) | ACL Two group stage ([AFC](afc)) |
| Japan | Emperor's Cup (`EMPC`) | 64 | 6 single-leg rounds (all enter round 1), lower-tier hosts, early-December final at MUFG Stadium | ACL Two group stage ([AFC](afc)) |
| Japan | Levain Cup (`LEVC`) | 60 | three-round 1st Round (four byes), single-leg QF and SF, single-match final at MUFG Stadium | no place |
| South Korea | Korea Cup (`KORC`) | 32 | 5 single-leg rounds, lower-tier hosts, November final at Seoul World Cup Stadium | ACL Two group stage ([AFC](afc)) |
| Denmark | DBU Pokalen (`DBP`) | 58 | staggered R1 (52) → R2 (32) → R16 (16) single leg, two-legged QF and SF, neutral Parken final | UEL Q2 |
| Sweden | Svenska Cupen (`SVC`) | 64 | R1–SF single leg (all enter round 1), lower-tier hosts, neutral Strawberry Arena final | UEL Q2 |

A country's cups are active when its **cups tick** is on in New League — the
`CUPS` box beside that nation's floor select, default on — and its nation's
floor is not `NOT IN THIS SAVE`. A nation that is off keeps its cups row in
place, disabled with `CUPS NEED A LEAGUE`, and remembers the choice, so
re-picking a floor does not silently turn cups back on
([DR-20261203-10](dr-20261203-10)). A cup needs its country's own active league,
so a save without `SA` cannot run the Coppa Italia and a save without `ER`
cannot run the KNVB Beker. The Italian cups need the Italian pyramid (Serie A is
the minimum active league; Serie C feeds the live preliminary pool and Serie D
extends the chain) ([#420](https://github.com/waigore/footballsim/issues/420),
[DR-20261225-19](dr-20261225-19)) and the Dutch pair
the Dutch pyramid ([#1010](https://github.com/waigore/footballsim/issues/1010)).

Cups are **not** in the league cascade. A player may run the Premier League with
or without the FA Cup, and turning a cup off never changes which leagues are
active. When a cup is off, nothing about it is written to the save.

## Entrants

The entry pools below are the real 2026/27 ones, cut to the clubs the seed
carries; season one plays them as frozen priors and every later season refills
them (§Season two and later).

| Cup | Entry pool |
|-----|------------|
| FA Cup | Round 1: 24 League One + 24 League Two + 32 non-league qualifiers (the 24 National League clubs, plus 8 tier-6 stubs) |
| Carabao Cup | Preliminary: the four lowest League Two clubs; round 1: the remaining 88 EFL clubs; round 2: 11 Premier League clubs not in Europe; round 3: 9 Premier League clubs in Europe |
| Copa del Rey | Preliminary: real Segunda Federación and Primera Federación clubs first, then fifth-tier stubs, to 20; round 1: 16 La Liga clubs (all except the Supercopa four) + the real La Liga 2, Primera Federación and Segunda Federación clubs, stubs only for any slot left; round 32: the four Supercopa clubs |
| DFB-Pokal | Round 1: 18 Bundesliga + 18 2. Bundesliga + 4 3. Liga stubs + 24 regional stubs |
| Coppa Italia | Preliminary (4 ties, 8 clubs): the 4 lowest Serie B clubs + 4 live Serie C qualifiers from `SC3` (season one: Catania, Potenza, Ravenna and Union Brescia); round 1: 12 Serie A + 16 Serie B; round 16: the eight highest-placed Serie A clubs. 44 clubs, no stub |
| KNVB Beker | Round 1: 18 Eredivisie + 20 Eerste Divisie + 26 amateur stubs (the real 64-club field, cut to the seed) |
| Coupe de France | Round 8: 18 Ligue 2 + 74 lower-tier `CDF-*` stubs (the real 92-club field, 46 ties); round of 64: the 18 Ligue 1 clubs join the 46 Round 8 winners |
| Taça de Portugal | Round 1: 24 lower-tier `POR-*` stubs (12 ties); round 2: 12 winners + 16 Liga Portugal 2 non-reserve clubs (14 ties); round 3: 14 winners + 18 Liga Portugal 1 clubs (32 clubs, 16 ties) |
| Taça da Liga | Eight clubs from the prior season: Liga Portugal 1 1st–6th + Liga Portugal 2 1st–2nd (a reserve place passes down the eligible LP2 order; an LP2-off save reads LP1 7th–8th) |
| Croky Cup | Early professional round: 18 lower-tier `BEL-*` stubs + the 12 non-U23 Challenger Pro League clubs + the two Pro League clubs the prior sends early (season one: Kortrijk and Lommel); round of 32: the other 16 Pro League clubs join the 16 winners |
| Scottish Cup | Round 1: 10 Championship + 10 League One + 10 League Two + 10 Highland/Lowland `SCO-*` stubs (40 clubs, 20 ties); round of 32: the 12 Premiership clubs join the 20 winners. A save whose lower tiers are inactive still draws the seeded lower-tier clubs |
| Scottish League Cup | Round 1: five real League One clubs (the finished table's top five, else the first five by name) + the 10 Championship clubs + the seven non-UEFA Premiership clubs (22 clubs, 11 ties); round of 16: the five UEFA-qualified Premiership clubs join the 11 winners |
| Swiss Cup | All 64 clubs enter round 1 (32 ties): every `SUI` club holding `SSL`/`SCL` membership (12 `SSL` + 9 `SCL` when FC Vaduz sits in `SCL`; 11 `SSL` + 10 `SCL` when Vaduz sits in `SSL`) + 43 lower-tier `SUI-*` stubs. FC Vaduz (`LIE`) is never an entrant; the field is always 64. The final is one neutral match at Stadion Wankdorf, Bern. Extra time, then penalties. Switzerland ships no Super Cup, and a save that runs `SSL` only still draws the seeded `SCL` clubs ([DR-20261225-21](dr-20261225-21)) |
| Türkiye Kupası | Round 1: 16 lower-tier `TUR-*` stubs (8 ties); round 2: those 8 winners + the 20 1. Lig clubs (28 clubs, 14 ties); round of 32: those 14 winners + the 18 Süper Lig clubs (32 clubs, 16 ties). Then the round of 16, quarter-finals and semi-finals, all single leg. The lower-tier club hosts through the semi-finals (same division → the first club drawn). The final is one neutral match at the Atatürk Olympic Stadium. Extra time, then penalties. The field stays 54. A save that runs Süper Lig only still draws the seeded 1. Lig clubs |
| Greek Football Cup | Round 1: 23 lower-tier `GRE-*` stubs + 13 eligible Super League 2 clubs (36 clubs, 18 ties; the three B teams are left out); round of 32: those 18 winners + the 14 Super League 1 clubs (32 clubs, 16 ties). The field is always 50. Later seasons keep 18 first-round ties; the stub / Super League 2 mix can move. A save that runs Super League 1 only still draws the seeded Super League 2 clubs |
| MOL Cup | Round 1: 18 lower-tier `CZE-*` stubs + 14 eligible Chance Národní Liga clubs (32 clubs, 16 ties; Slavia Prague B and Baník Ostrava B are left out; the lower tier hosts). Round of 32: those 16 winners + the 16 Chance Liga clubs. Then the round of 16, quarter-finals and semi-finals, all single leg. The final is one neutral match at Fortuna Arena (Eden), Prague. Czechia ships no Super Cup (discontinued in 2015). A save that runs Chance Liga only still draws the seeded Chance Národní Liga clubs |
| ÖFB-Cup | All 64 clubs enter round 1 (32 ties): the 12 Austrian Bundesliga clubs + the 12 eligible 2. Liga clubs + 40 Regionalliga `AUT-*` stubs (FC Liefering, Rapid Wien II, Sturm Graz II and Austria Wien II are left out). Then the round of 32, round of 16, quarter-finals and semi-finals, all single leg. The lower-tier club hosts through the semi-finals (same division → the first club drawn). The final is one neutral match at Wörthersee Stadion, Klagenfurt. Extra time, then penalties. Austria ships no Supercup (discontinued in 2004). A save that runs the Austrian Bundesliga only still draws the seeded 2. Liga clubs |
| NM Cupen | All 64 clubs enter round 1 (32 ties): the 16 Eliteserien clubs + the 16 OBOS-ligaen clubs + 32 PostNord-ligaen `NOR-*` stubs. Then the round of 32, round of 16, quarter-finals and semi-finals, all single leg. The lower-tier club hosts through the semi-finals (same division → the first club drawn). The final is one neutral match at Ullevaal Stadion, Oslo. Extra time, then penalties. Norway ships no Super Cup (*Mesterfinalen* inactive since 2018). A save that runs Eliteserien only still draws the seeded OBOS-ligaen clubs |
| Svenska Cupen | All 64 clubs enter round 1 (32 ties): the 16 Allsvenskan clubs + the 16 Superettan clubs + 32 Ettan `SWE-*` stubs. Then the round of 32, round of 16, quarter-finals and semi-finals, all single leg. The lower-tier club hosts through the semi-finals (same division → the first club drawn); a club's tier is its league membership on the day of the draw, so a club promoted in the December rollover hosts as an Allsvenskan club from then on. The final is one neutral match at Strawberry Arena, Solna, in May. Extra time, then penalties. The real February–March 8×4 group stage is deferred, and Sweden ships no Super Cup (*Svenska Supercupen* discontinued after 2015). A save that runs Allsvenskan only still draws the seeded Superettan clubs ([DR-20261223-03](dr-20261223-03)) |
| Puchar Polski | All 64 clubs enter round 1 (32 ties): the 18 Ekstraklasa clubs + the 18 I liga clubs + 28 II/III liga `POL-*` stubs. Then the round of 32, round of 16, quarter-finals and semi-finals, all single leg. The lower-tier club hosts through the semi-finals (same division → the first club drawn). The final is one neutral match at PGE Narodowy, Warsaw. Extra time, then penalties. A save that runs Ekstraklasa only still draws the seeded I liga clubs |
| Copa do Brasil | Round 1: 20 Série A + 20 Série B + 52 lower-tier `BRA-*` stubs (the real 92-club field); the 12 top/Libertadores clubs enter at round 3 |
| Copa Argentina | Round 1: 30 Primera División + 15 Primera Nacional + 19 lower-tier `ARG-*` stubs (the real 64-club field) |
| Copa Colombia | Round 1: the bottom 8 Primera B clubs (4 ties); round of 32: the 4 winners + 20 Primera A + the other 8 Primera B clubs |
| Copa AUF Uruguay | Round 1 (all 32): 16 Primera + 14 Segunda + 2 interior `URU-*` stubs |
| Copa Ecuador | Round 1 (all 32): 16 Serie A + 10 Serie B + 6 Segunda Categoría `ECU-*` stubs |
| Copa Chile | Round 1 (all 32): 16 Primera División + 16 Primera B |
| Australia Cup | Round of 32 (all 32 clubs enter): the 10 Australian A-League Men clubs + 1 Australian Championship winner slot stub + 21 state-federation `AUS-*` stubs. **New Zealand clubs (Wellington Phoenix, Auckland FC) are excluded.** Open single-pot draw each round; lower-league club hosts an A-League Men club through the semi-finals (same tier → first drawn); extra time then penalties; neutral Final at **AAMI Park, Melbourne** (10 Oct). Dates (2026/27): R32 22 Jul, R16 11 Aug, QF 20 Aug, SF 15 Sep, Final 10 Oct (+1 year per season). No Australian Super Cup. Season 2+ retains the same 10 + 22 pool ([DR-20261222-03](dr-20261222-03)) |
| Emperor's Cup | Round 1: all 64 clubs enter — 20 J1 + 20 J2 + 20 J3 `JPN-*` stubs + 4 prefectural `JPN-*` stubs (32 ties). Then round 2 (32 clubs, 16 ties), the round of 16 (16 clubs, 8 ties), quarter-finals (8 clubs, 4 ties) and semi-finals (4 clubs, 2 ties), all single matches. The lower-tier club hosts through the semi-finals (same division → the first club drawn). Extra time, then penalties. The final is one neutral match at MUFG Stadium (Japan National Stadium), Tokyo, in early December before the winter break. Season one dates: R1 19 Aug, R2 26 Aug, R16 7 Oct, QF 21 Oct, SF 18 Nov and Final 9 Dec 2026 (later seasons keep the same month-days). A save that runs J1 only still draws the seeded J2 clubs ([DR-20261222-07](dr-20261222-07)) |
| Levain Cup | All 20 J1 + 20 J2 clubs + 20 J3 `JPN-*` stubs (60 clubs). **1st Round**, three single-match rounds: round 1 has 56 clubs (28 ties) while four clubs get a bye; round 2 adds the four bye clubs to the 28 winners (32 clubs, 16 ties); round 3 has 16 clubs (8 ties). The lower-division club hosts; same division → the club that finished lower last season hosts. A level 1st Round match plays extra time, then penalties. **Byes:** while the game has no Asian club competitions, the four byes go to the previous season's J1 1st–4th (season one: Kashima Antlers, Vissel Kobe, FC Machida Zelvia and Kashiwa Reysol, the four highest-ranked real 2026/27 Asian entrants). Now that Asian competitions are live ([DR-20261223-02](dr-20261223-02)), the byes go to the Japanese clubs entered at the 1 August AFC draw (ACL Elite or ACL Two), best previous J1 finish first, topped up from the previous J1 table; there are always exactly four. **Prime Round:** the 8 survivors play single-leg quarter-finals and semi-finals (extra time, then penalties in each round) and a single-match final at MUFG Stadium, Tokyo (extra time, then penalties). Season one dates: R1 2 Sep, R2 29 Sep, R3 28 Oct, QF 11 Nov 2026, SF 24 Mar 2027, Final 8 May 2027. A J1-only save still draws the seeded J2 clubs ([DR-20261222-07](dr-20261222-07)) |
| Korea Cup | Round of 32: all 32 clubs enter together — 6 K3/K4 `KOR-*` stubs (Gimhae FC 2008, Yongin FC and Paju Frontier are among them), the 14 K League 2 clubs and the 12 K League 1 clubs (16 ties). Then the round of 16 (8 ties), quarter-finals (4 ties) and semi-finals (2 ties). Every round is a single match; the lower-tier club hosts through the semi-finals (same division → the first club drawn). Extra time, then penalties. The final is one neutral match at Seoul World Cup Stadium. Each club keeps its own league's foreign limit. Dates, inside one calendar year: R32 7 Mar, R16 13 May, QF 1 Jul, SF 19 Aug, Final 21 Nov (same month-days each year). No Korean Super Cup. A save that runs K League 1 only still draws the seeded K League 2 clubs ([DR-20261222-08](dr-20261222-08)) |
| DBU Pokalen | Round 1 (26 single-leg ties, 52 clubs): prior-season `DSL` 7th–12th (6) + all 12 `DSL2` clubs + 34 lower-league `DEN-*` stubs. Round 2 (16 single-leg ties, 32 clubs): those 26 winners + prior-season `DSL` 1st–6th (6; promoted clubs are ranked 11th–12th so they enter Round 1). **Cup-holder swap:** if last season's `DBP` winner is in the 58-club pool and did not finish in prior-season `DSL` 1st–6th (whether `DSL` 7th–12th, relegated to `DSL2`, promoted to `DSL`, staying in `DSL2`, or a `DEN-*` stub), the holder enters Round 2 and prior-season `DSL` 6th moves down to Round 1; the field stays exactly `52 + 6 = 58` in every case, and no swap occurs if `DBP` was off or had no recorded winner last season. Then the round of 16 (8 single-leg ties), two-legged quarter-finals (4 ties) and two-legged semi-finals (2 ties), and a single-leg final. **Round 2 separation:** no two current-season `DSL` clubs may draw each other in Round 2; the deterministic draw partitions the 32 clubs into current `DSL` clubs and non-`DSL` clubs, shuffles each list with the round seed, pairs `dsl[i]` with `other[i]`, then pairs remaining `other` clubs consecutively. R1, R2 and R16 are `lower` hosting (same division → the first club drawn) with extra time then penalties; QF and SF are `draw` hosting (first club drawn hosts leg 1, second club hosts leg 2) on aggregate with no away goals, then extra time and penalties after leg 2; the final is neutral at **Parken, Copenhagen** on Ascension Day (6 May 2027 in season one). No Danish Super Cup. A save that runs `DSL` only still draws prior-season `DSL` 7th–12th + 12 seeded `DSL2` clubs + 34 `DEN-*` stubs in Round 1 and prior-season `DSL` 1st–6th in Round 2, with the same holder swap ([DR-20261223-01](dr-20261223-01)) |

A **stub** is a club record with a name, an association, colours and a playable
rating band, and no licensed squad: the engine synthesises its eleven from that
band with the save's seed. A stub draws, plays, can be followed and watched, and
can win a cup. It is not licensed data, and no page claims otherwise. The same
policy as the continental stubs in [UEFA club competitions](uefa) §Entrants.
The per-round pool counts and their no-double-entry rule are `C-GEOM-05` in
[Season geometry constraints](season-geometry-constraints).

Every cup tie is played by the seeded clubs' real squads where the seed carries
them, and by a synthesised stub eleven where it does not.

### Season one's priors

Season one's slots that need last season's results are **frozen priors** in the
seed, not a roll-forward:

| Slot | 2025/26 reading |
|------|-----------------|
| Community Shield | Premier League champion **Arsenal** v FA Cup winner **Manchester City** |
| DFL-Supercup | Bundesliga champion **Bayern Munich** v the runners-up **Borussia Dortmund** (Bayern won the double) |
| Supercopa de España | La Liga champion **Barcelona**, runners-up **Real Madrid**, Copa del Rey winner **Real Sociedad**, runners-up **Atlético Madrid** |
| Supercoppa Italiana | Serie A champion **Internazionale** v the runners-up **Napoli** (Inter won the double) |
| Johan Cruijff Schaal | Eredivisie champion **PSV Eindhoven** v KNVB Beker winner **Go Ahead Eagles**, at the champion's ground |
| Belgian Super Cup | Pro League champion **Club Brugge** v Croky Cup winner **Union Saint-Gilloise**, at the Jan Breydelstadion |
| Greek Super Cup | Super League 1 champion **AEK Athens** v Greek Football Cup winner **OFI Crete**, at the Olympic Stadium (OAKA), Athens |
| Süper Kupa | Süper Lig 1st **Galatasaray**, 2nd **Fenerbahçe**, Türkiye Kupası winner **Trabzonspor** and runner-up **Beşiktaş**; semi-finals Galatasaray v Beşiktaş and Trabzonspor v Fenerbahçe |
| Superpuchar Polski | Ekstraklasa champion **Lech Poznań** v Puchar Polski winner **Jagiellonia Białystok**, at the champion's ground |
| UEFA cup slots | FA Cup and Carabao winners **Manchester City**, Copa winner **Real Sociedad**, DFB-Pokal winner **Bayern Munich**, Coppa Italia winner **Inter**, KNVB Beker winner **Go Ahead Eagles**, NM Cupen winner **Lillestrøm**, Puchar Polski winner **Jagiellonia Białystok**, ÖFB-Cup slot **Red Bull Salzburg**, Svenska Cupen slot **Hammarby IF** |

A cup winner already qualified for a higher European competition passes its
place down the league table — the same cascade the published 2026/27 access list
names (Bayern's DFB-Pokal place went to sixth, the Bundesliga's Conference League
place to seventh). The cascade is data, not a recomputation: the save reads the
frozen list.

Season two and later keep the cup pools and the European entry pools moving: the
rollover refills every pool from the finished season and re-pairs each supercup
(§Season two and later below), and regenerates the UEFA places
([Multi-season](multi-season), [UEFA club competitions](uefa)). Only season one
reads the frozen priors above.

## The draw

Every round is **drawn when the previous one settles**, from the season seed, and
the draw is settled before its ceremony opens — a reload can never show a
half-run draw, and `SKIP` cannot change the outcome.

| Cup | Draw rules |
|-----|-----------|
| FA Cup | Open draw, no seeding; the club drawn first hosts rounds 1–5 and the quarter-final (semi-finals and final are neutral) |
| Carabao Cup | Rounds 1–2 split into north and south sections; the lower-division club hosts |
| Copa del Rey | Early rounds pair the lowest tier with La Liga clubs by region; the lower-division club hosts; Supercopa clubs are a separate pot in the round of 32 and round of 16 |
| DFB-Pokal | Open draw; an amateur club hosts a professional one where the draw can pair them |
| Coppa Italia | Seeded Serie A clubs enter the round of 16; the lower-division club hosts; the preliminary round pairs the 4 lowest Serie B clubs against the 4 Serie C qualifiers |
| KNVB Beker | Open single-leg knockout; the lower-division club hosts every round; the final is neutral |
| Copa do Brasil | Open draw; the higher-division club hosts R1–R2 (single leg), two legs from R3; the final is neutral |
| Copa Argentina | Six single-leg rounds, every round at a **neutral venue**; open draw |
| Copa Colombia | Open draw; one-leg round 1, two legs from the round of 32 to the semi-finals, one-match final |
| Copa AUF Uruguay · Copa Ecuador · Copa Chile | Open draw; `lower` hosting (same division → the first club drawn) until the neutral final (Uruguay: semi-finals too) |
| Coupe de France | Open draw; the first club drawn hosts unless the second is **two divisions lower** (`lower_two`), then the lower club hosts; the final is neutral |
| Taça de Portugal | `lower` hosting: the lower-division club hosts a single leg (same division → the first club drawn); the semi-final puts leg one at the lower club; the final is neutral at the Estádio Nacional |
| Taça da Liga | Quarter-finals are single legs seeded by prior-season place (1 v 8, 2 v 7, 3 v 6, 4 v 5), hosted by the higher place; semi-finals and final are at the Estádio Municipal de Braga |
| Croky Cup | `lower` hosting through the semi-finals; an open draw; the final is neutral at the Koning Boudewijnstadion |
| Scottish Cup | Open draw through the quarter-finals; the first club drawn hosts; neutral Hampden Park semi-finals and final; extra time then penalties |
| Scottish League Cup | Open draw through the quarter-finals; neutral Hampden Park semi-finals and final; extra time then penalties; no UEFA slot |
| Swiss Cup | `lower` hosting through the semi-finals (same division → the first club drawn, tier read on the draw day); open draw; neutral final at Stadion Wankdorf, Bern; extra time then penalties; no Super Cup |
| Türkiye Kupası | `lower` hosting through the semi-finals (same division → the first club drawn). The final is neutral at the Atatürk Olympic Stadium. Extra time, then penalties |
| Süper Kupa | Pinned four-team draw: Slot 1 v Slot 4 and Slot 3 v Slot 2; semi-finals and final at named neutral venues |
| Greek Football Cup | `lower` hosting: the lower-tier club hosts (same division → the first club drawn). Seed is tier, then the finished table. The semi-final puts leg one at the lower seed and leg two at the higher seed. The final is neutral at the Olympic Stadium (OAKA), Athens |
| MOL Cup | `lower` hosting through the semi-finals (same division → the first club drawn). The final is neutral at Fortuna Arena (Eden), Prague. Extra time, then penalties. No Super Cup |
| ÖFB-Cup | `lower` hosting through the semi-finals (same division → the first club drawn). The final is neutral at Wörthersee Stadion, Klagenfurt. Extra time, then penalties. No Supercup |
| NM Cupen | `lower` hosting through the semi-finals (same division → the first club drawn). The final is neutral at Ullevaal Stadion, Oslo. Extra time, then penalties. No Super Cup |
| Puchar Polski | `lower` hosting through the semi-finals (same division → the first club drawn). The final is neutral at PGE Narodowy, Warsaw. Extra time, then penalties. No reserve sides |
| Svenska Cupen | `lower` hosting through the semi-finals (same division → the first club drawn, tier read on the draw day). The final is neutral at Strawberry Arena, Solna. Extra time, then penalties. No Swedish Super Cup |
| DBU Pokalen | `lower` hosting through the round of 16 (same division → the first club drawn). The two-legged quarter-finals and semi-finals put leg one at the first club drawn (`draw`). The final is neutral at Parken, Copenhagen. Extra time, then penalties. No Danish Super Cup |

"Region" is the club's own north/south band from the seed. Proximity is
approximated by that band, not by geography: the game does not store coordinates.
The approximation is named on the draw reading rather than hidden.

Two-leg ties put the first leg at the club drawn first (Carabao semi-finals) or
at the lower-ranked club (Copa semi-finals).

A tie's host is the round's own rule, not the clubs' tiers: a round marked
`draw` gives the first club drawn the home end, and a round marked `lower`
hands the tie to the lower-division club. The FA Cup runs `draw` from round 1
to the quarter-final, so a giant-killing lower-tier side still travels to the
higher-tier club when the ball sends it there; the Carabao, Copa, DFB-Pokal and
Coppa rounds that are `lower` keep that law. A round marked `lower_two` (the Coupe de France) keeps the first club drawn at
home unless the second club drawn is **at least two divisions lower**, in which
case the lower club hosts — the giant-killing rule, so a Ligue 2 or lower side
is not dragged to a Ligue 1 ground. The rule is `C-GEOM-06` in
[Season geometry constraints](season-geometry-constraints).

A round marked `neutral` is played at a **named venue** with **no home
advantage**: the FA Cup semi-finals and final and the Carabao final at Wembley
Stadium; the Community Shield at Wembley Stadium; the Copa del Rey final at the
Estadio de La Cartuja; the Supercopa de España at the King Abdullah Sports City;
the DFB-Pokal final at the Olympiastadion Berlin; the DFL-Supercup at the Signal
Iduna Park; the Coppa Italia final at the Stadio Olimpico; the Supercoppa
Italiana at the Stadio Diego Armando Maradona; the KNVB Beker final at De Kuip;
the Copa do Brasil final at the Maracanã; the Copa Argentina rounds at the
matches' named neutral grounds; the Supercopa Rei at the Estádio Nacional de
Brasília; the Supercopa Argentina at the Estadio Malvinas Argentinas; the Copa AUF Uruguay
semi-finals and final at the Estadio Centenario; the Copa Ecuador final at the
Estadio Olímpico Atahualpa; the Copa Chile final at the Estadio Nacional; the Coupe de
France final and the Trophée des Champions at the Stade de France; the Croky Cup
final at the Koning Boudewijnstadion; the Greek Football Cup final and the
Greek Super Cup at the Olympic Stadium (OAKA), Athens; the Türkiye Kupası final
and the Süper Kupa final at the Atatürk Olympic Stadium (the Süper Kupa
semi-finals at Konya Büyükşehir Stadium and Gaziantep Stadium); the MOL Cup final at
Fortuna Arena (Eden), Prague. Czechia has no Super Cup. The ÖFB-Cup final is
at Wörthersee Stadion, Klagenfurt; Austria has no Supercup. The NM Cupen final
is at Ullevaal Stadion, Oslo. The Puchar Polski final is at PGE Narodowy,
Warsaw. The DBU Pokalen final is at Parken, Copenhagen; Denmark has no Super
Cup. The Svenska Cupen final is at Strawberry Arena, Solna; Sweden has no Super
Cup. The Swiss Cup final is at Stadion Wankdorf, Bern; Switzerland has no Super
Cup.
The Johan Cruijff Schaal, the Belgian Super Cup and the Polish Superpuchar
Polski are **not** neutral: they are played at the champion's ground, so the
rollover writes the venue from the host club rather than freezing one. A neutral tie's venue is stored on
the tie and its fixtures, the Poisson draw and the watched engine both drop the
home edge (`C-KO-07`), and the pre-match, bracket and match chrome show both
clubs as neutral sides at that ground rather than the home club's stadium. The
venue-presence and no-edge rules are `C-KO-06` and `C-KO-07` in
[Knockout constraints](knockout-constraints).

## Settling a tie

| Round type | Level after 90 | Level after two legs |
|------------|----------------|----------------------|
| FA Cup R1–final | extra time, then penalties | — |
| Carabao R1–QF | penalties, no extra time | — |
| Carabao semi-final | — | extra time, then penalties |
| Carabao final | extra time, then penalties | — |
| Copa single leg | extra time, then penalties | — |
| Copa preliminary and semi-finals | — | extra time, then penalties |
| DFB-Pokal every round | extra time, then penalties | — |
| Coppa Italia preliminary | extra time, then penalties | — |
| Coppa Italia R1–QF | extra time, then penalties | — |
| Coppa Italia semi-finals | — | extra time, then penalties |
| Coppa Italia final | extra time, then penalties | — |
| Community Shield | penalties, no extra time | — |
| DFL-Supercup | penalties, no extra time | — |
| Supercopa de España | extra time, then penalties | — |
| Supercoppa Italiana | extra time, then penalties | — |
| KNVB Beker every round | extra time, then penalties | — |
| Johan Cruijff Schaal | penalties, no extra time | — |
| Copa do Brasil R1–R2 | penalties, no extra time | — |
| Copa do Brasil R3–final | — | penalties, no extra time |
| Supercopa Rei | penalties, no extra time | — |
| Copa Argentina every round | penalties, no extra time | — |
| Supercopa Argentina | penalties, no extra time | — |
| Copa Colombia R1, final | penalties, no extra time | — |
| Copa Colombia R32–SF | — | penalties, no extra time |
| Copa AUF Uruguay · Copa Ecuador · Copa Chile | penalties, no extra time | — |
| Coupe de France R8–SF | penalties, no extra time | — |
| Coupe de France final | extra time, then penalties | — |
| Trophée des Champions | penalties, no extra time | — |
| Taça de Portugal R1–SF | extra time, then penalties | — |
| Taça de Portugal final | extra time, then penalties | — |
| Taça da Liga every round | penalties, no extra time | — |
| Supertaça | penalties, no extra time | — |
| Croky Cup every seeded round | extra time, then penalties | — |
| Croky Cup semi-finals | — | extra time, then penalties |
| Belgian Super Cup | penalties, no extra time | — |
| Greek Football Cup R1–QF | extra time, then penalties | — |
| Greek Football Cup semi-finals | — | extra time, then penalties |
| Greek Football Cup final | extra time, then penalties | — |
| Greek Super Cup | extra time, then penalties | — |
| Türkiye Kupası every round | extra time, then penalties | — |
| Süper Kupa every round | extra time, then penalties | — |
| MOL Cup every round | extra time, then penalties | — |
| ÖFB-Cup every round | extra time, then penalties | — |
| NM Cupen every round | extra time, then penalties | — |
| Puchar Polski every round | extra time, then penalties | — |
| Superpuchar Polski | penalties, no extra time | — |
| Svenska Cupen every round | extra time, then penalties | — |
| Swiss Cup every round | extra time, then penalties | — |
| DBU Pokalen R1–R16 and final | extra time, then penalties | — |
| DBU Pokalen QF and SF | — | extra time, then penalties |

There are **no replays** and **no away goals**. A two-leg tie is level only when
the aggregate is level; extra time is played in the second leg, and the shootout
follows it. The methods match the league play-offs ([Season](season) §Play-offs)
and reuse `LeagueShootout`.

## The calendar

Each round's rule date is canonical: a tie is dated on its round's own date, not
on a weekday rule. The shipped dates fall on cup nights — Tuesday and Wednesday,
with the final in its own weekend slot — but the date, not the weekday, is what
the save uses. The supercups open their season — the Community Shield and
DFL-Supercup in August, the Supercopa and Supercoppa in January, the Johan
Cruijff Schaal in early August at the champion's ground, the Polish Superpuchar
Polski in August at the champion's ground, and the Greek Super Cup
in August at the Olympic Stadium, clear of the pre-season friendlies; Turkey's
Süper Kupa is a four-team January tournament, with its semi-finals on 13 January
and its final on 17 January.

Norway splits its calendar: Eliteserien and OBOS-ligaen play March–November,
while the NM Cupen keeps the standard August–May autumn–spring cycle. Its
round dates therefore cross the league's season boundary, and the June
European rollover pairs the cup winner with the most recently completed
Eliteserien table ([Season §Calendar-year leagues (Norway)](season),
[DR-20261219-01](dr-20261219-01)).

Japan's cups run on the August–May cycle with its league. The Emperor's Cup
plays its round of 16 and quarter-finals in October, its semi-finals on
18 November and its final in early December, before J1's winter break; the
Levain Cup plays its quarter-finals on 11 November, a week apart from the
Emperor's Cup semi-finals, then pauses until its March semi-finals and holds
its final on 8 May
([Season §Japan on the August–May cycle](season),
[DR-20261222-07](dr-20261222-07)).

South Korea's Korea Cup stays inside its league's calendar year: it starts
in early March and ends with a November final, before the December play-offs
and rollover ([Season §Korean calendar-year cycle (South Korea)](season),
[DR-20261222-08](dr-20261222-08)).

Denmark's DBU Pokalen runs inside the 3F Superliga season (24 July – 30 May).
It opens in summer and runs through Rounds 1, 2 and the round of 16, the
two-legged quarter-finals and semi-finals, and ends with the neutral final at
Parken, Copenhagen, on Ascension Day (6 May 2027 in season one)
([Season §Danish place bands](season), [DR-20261223-01](dr-20261223-01)).

Sweden splits its calendar like Norway: Allsvenskan and Superettan play
April–November on the `sweden` cycle, while Svenska Cupen keeps the August–May
cycle, opening with round 1 in August and ending with the May final at
Strawberry Arena. Its rounds cross the leagues' December rollover, and the June
European rollover pairs the cup winner with the most recently completed
Allsvenskan table ([Season §Swedish calendar-year cycle (Sweden)](season),
[DR-20261223-03](dr-20261223-03)).

A cup date is fixed. When a cup tie shares a date with a league fixture, the
**league** fixture yields: it is postponed to the next free midweek in its
league's window, and the cup tie stays on its round date. The bracket and draw
read the round date, so they stay correct without a per-tie rewrite. A one-off
date such as a supercup is reserved from the season start, and the
participants' league games on it yield. See [DR-20261203-03](dr-20261203-03) and
[Fixtures constraints](Fixtures-constraints).

`Continue` settles a cup night in the same chunk a league matchday uses, so a
124-club round cannot freeze the screen. A cup tie is auto-simmed by default: it
settles on its date with the season's Poisson model, and its report opens from the
hub and the bracket. A cup fixture marked **Watch** holds the clock exactly as a
league fixture does. The round's own rule decides the decider on the pitch: a
watched deciding leg plays extra time only when that round allows it for that
leg, then takes kicks if still level, while a round that goes straight to
penalties takes them at full time with no extra period; a first leg never plays
either. The engine owns the result — the recorded score, extra-time goals,
shootout score and winner are the ones the player watched, and the season draws
no decider again for that leg. The next round draws as it would after an auto tie
([DR-20261128-22](dr-20261128-22), [DR-20261130-02](dr-20261130-02)).

Interest is one shortlist for every competition: a followed club's cup tie
defaults to **Watch** exactly as its league game does, unless the player chose
Auto for that tie or for the whole club. When a new round draws the ties install
and interest re-syncs in that same step, so the new cup night takes the club
default before Continue can auto-sim it. The cup hub, the bracket and Today's
Fixtures mark a followed tie `FOLLOWED` as the league hub marks the club in gold
([Season §Teams of Interest](season), [DR-20261130-01](dr-20261130-01)).

Cup fixtures never enter a league table. A cup competition has no table: its
standing is its bracket.

## Cup winners and Europe

The domestic cups fill the cup slots of the frozen 2026/27 UEFA access list
([UEFA club competitions](uefa) §Entrants):

- FA Cup winner → Europa League league phase
- Carabao Cup winner → Conference League play-off round
- Copa del Rey winner → Europa League league phase
- DFB-Pokal winner → Europa League league phase
- Coppa Italia winner → Europa League league phase
- KNVB Beker winner → Europa League league phase
- Croky Cup winner → Europa League play-off round
- Türkiye Kupası winner → Europa League play-off round
- Greek Football Cup winner → Europa League play-off round
- NM Cupen winner → Europa League play-off round
- Svenska Cupen winner → Europa League second qualifying round
- Puchar Polski winner → Europa League third qualifying main path
- ÖFB-Cup winner → Europa League third qualifying main path
- Copa do Brasil winner → Libertadores group stage
- Copa Argentina winner → Libertadores group stage
- Copa Colombia, Copa AUF Uruguay, Copa Ecuador and Copa Chile winners → Libertadores group stage

Japan's Emperor's Cup winner takes Japan's **ACL Two group-stage** place in the
next AFC field; a winner already holding one of Japan's five Elite places passes it to
the next J1 club not already placed (J1 6th, then 7th…), and the Levain Cup carries no
Asian place ([Season](season) §Japanese place bands). South Korea's Korea Cup winner
and the Australia Cup winner take their association's ACL Two place the same way
(passing to K League 1 5th, or to the 3rd eligible Australian club). These are live
places filled at the 1 August AFC draw ([AFC Continental Competitions](afc),
[DR-20261223-02](dr-20261223-02)).

The South American cups fill CONMEBOL's group-stage slots the same way
([CONMEBOL club competitions](conmebol)); a South American cup
winner already placed in the Libertadores passes the place down its domestic
table.

A winner already placed in the Champions League or Europa League through its
league passes the place down that league's table, exactly as the access list's
own notes do. The cascade is shown on the entrants reading, naming the club that
took the place and why. **The Netherlands, Austria and Denmark are the three
named exceptions**, each with a domestic play-off that fills a Conference League
`playoff` slot. In the Netherlands, when the KNVB winner is already in the UCL
places (1–4), the Europa League league-phase slot goes to the **5th**, who
leaves the European play-off, and the field becomes 6–9 rather than 6–8 plus a
ninth. In Austria the ÖFB-Cup winner never plays in the Conference League
play-off, and the play-off field moves with the cup winner's finish
([Season](season) §Austrian place bands). In Denmark the DBU Pokalen winner
never plays in the Conference League play-off: the host is the highest
Championship-round club not already in Europe, the guest is 7th normally or 8th
when 7th won the cup, and when all six Championship-round clubs are already in
Europe the Qualification-round club takes the berth by walkover
([Season](season) §Danish place bands). The slot and those fallbacks are
`C-GEOM-08` in
[Season geometry constraints](season-geometry-constraints). When the UEFA feature
is off, the cup winner is still crowned and still appears on the podium; it
simply earns nothing continental, and the European play-off band still paints
with a named reason.

## Save, load and the second season

Cup state is written as it happens, like every other result: the round, the
ties, the legs and the winner live in the save and are read back, never
recomputed. A save written before this feature opens with no cups and stays
valid. A save rolls on: the rollover rebuilds every entry pool from the season
that just finished ([DR-20261128-36](dr-20261128-36)).

### Season two and later

| Cup | Entry pool after a rollover |
|-----|-----------------------------|
| FA Cup | Round 3: that season's Premier League and Championship; round 1: League One, League Two, the National League and the eight tier-6 stubs |
| Carabao Cup | Preliminary: the four lowest League Two clubs of the finished table; round 1: the Championship, League One and the rest of League Two; round 2: the Premier League clubs not in Europe; round 3: the Premier League clubs in that season's UEFA pools, the next league places filling a short list |
| Copa del Rey | Round 1: La Liga minus the Supercopa four, beside the real La Liga 2, Primera Federación and Segunda Federación clubs and any stubs that fill the rest; round 32: that season's Supercopa four |
| DFB-Pokal | Round 1: both Bundesligas beside the 28 stubs |
| Coppa Italia | Preliminary (4 ties): the 4 lowest eligible Serie B clubs beside the 4 eligible Serie C qualifiers — from each `SC3` group A–C the highest-placed club that was not promoted and is not a U23 side (3), then the best-ranked remaining non-promoted non-U23 `SC3` club across the groups by group position, points, goal difference, goals scored, group letter, club id (1); round 1: the other 12 Serie A and 16 Serie B clubs; round 16: the eight highest-placed Serie A clubs. U23 sides are never eligible: if a U23 reaches Serie B it is excluded from the pool and the next eligible non-promoted `SC3` club enters round 1, keeping the field at 44. When `SC3` is inactive or has no finished season, the four seeded Serie C preliminary clubs (Catania, Potenza, Ravenna, Union Brescia) stay, filling short from the first non-U23 `SC3` clubs by name; an `SA`/`SB`-only save still runs a 44-club Coppa Italia. No `CI` stub remains; `ITALIAN_STUBS` is retired ([DR-20261225-19](dr-20261225-19)) |
| Croky Cup | Early round: the 18 lower-tier `BEL-*` stubs + the 12 non-U23 Challenger Pro League clubs + the two clubs promoted from the Challenger the previous season; round of 32: the other 16 Pro League clubs |
| Scottish Cup | Round 1: 10 Championship + 10 League One + 10 League Two clubs cut from the finished tables + 10 Highland/Lowland stubs; round of 32: the 12 Premiership clubs |
| Scottish League Cup | Round 1: 5 League One clubs cut from the finished table + 10 Championship + 7 non-UEFA Premiership clubs; round of 16: the 5 UEFA-qualified Premiership clubs |
| Swiss Cup | All 64 in round 1 (32 ties): every `SUI` club in `SSL`/`SCL` as they stand after the rollover + the 43 `SUI-*` stubs. FC Vaduz (`LIE`) is never an entrant; the field stays 64 whether Vaduz sits in `SSL` or `SCL` ([DR-20261225-21](dr-20261225-21)) |
| Türkiye Kupası | Round 1: the 16 lower-tier `TUR-*` stubs; round 2: those 8 winners + the 20 1. Lig clubs; round of 32: those 14 winners + the 18 Süper Lig clubs. The field stays 54 |
| Greek Football Cup | 14 Super League 1 clubs plus 36 clubs from below Super League 1, cut from the finished Super League 2 table and the Gamma Ethniki stub pool. B teams are always left out. Round 1 stays 18 ties. The season-one mix (23 stubs + 13 eligible Super League 2 clubs) can move |
| NM Cupen | All 64 in round 1 (32 ties): the 16 Eliteserien clubs + the 16 OBOS-ligaen clubs cut from the finished table + 32 PostNord-ligaen stubs. No reserve sides. The field stays 64 |
| Puchar Polski | All 64 in round 1 (32 ties): the 18 Ekstraklasa clubs + the 18 I liga clubs cut from the finished table + 28 II/III liga stubs. No reserve sides. The field stays 64 |
| Svenska Cupen | All 64 in round 1 (32 ties): the 16 Allsvenskan and 16 Superettan clubs as they stand at the June rollover (after the December swap and play-off) + 32 Ettan stubs. No reserve sides. The field stays 64 |
| ÖFB-Cup | All 64 in round 1 (32 ties): the 12 Austrian Bundesliga clubs + the 12 eligible 2. Liga clubs cut from the finished table + 40 Regionalliga stubs. The four reserve sides are always left out. The field stays 64 |
| Copa do Brasil | Round 1: 20 Série B plus the 52 lower-tier stubs, cut from the finished table order; round 3: the 20 Série A clubs |
| Copa Argentina | Round 1: both Argentine leagues beside the 19 lower-tier stubs, cut from the finished table order |
| Copa Colombia · Copa AUF Uruguay · Copa Ecuador · Copa Chile | Seeded pools kept: a direct swap only moves clubs between the two tiers, so the field's clubs stay the same (Copa Colombia keeps its seeded round-one / round-of-32 split) |
| DBU Pokalen | Round 1 (26 single-leg ties): prior-season `DSL` 7th–12th + the 12 `DSL2` clubs cut from the finished table + 34 `DEN-*` stubs; round 2 (16 single-leg ties): those 26 winners + prior-season `DSL` 1st–6th. The cup-holder swap keeps last season's winner in round 2 when it did not finish in prior-season `DSL` 1st–6th, moving 6th to round 1; the field stays `52 + 6 = 58`. Round 2 keeps no two current-season `DSL` clubs together. A `DSL`-only save still draws the seeded `DSL2` clubs |

Every stub keeps its cup and its slot, so a followed underdog is the same club
in every season. Within a tier the finished table decides the order; a country
whose league did not run keeps its seeded pools.

The supercups open with last season's results:

| Supercup | Who plays |
|----------|-----------|
| Community Shield | previous Premier League champion v previous FA Cup winner |
| DFL-Supercup | previous Bundesliga champion v previous DFB-Pokal winner |
| Supercoppa Italiana | previous Serie A champion v previous Coppa Italia winner |
| Supercopa de España | previous La Liga 1st and 2nd, previous Copa winner and runner-up; an overlap is filled by the next La Liga place |
| Belgian Super Cup | previous Pro League champion v previous Croky Cup winner, at the champion's ground; on a **double** the opponent is the **Croky Cup runner-up** (the named Belgian exception to the league-runner-up law) |
| Greek Super Cup | previous Super League 1 champion v previous Greek Football Cup winner, at the Olympic Stadium (OAKA), Athens; on a **double** the opponent is the **Greek Football Cup runner-up** (the same exception as Belgium, not the league runner-up) |
| Süper Kupa | previous Süper Lig 1st and 2nd, previous Türkiye Kupası winner and runner-up; slots fill in order 1→4, pairing Slot 1 v Slot 4 and Slot 3 v Slot 2; a duplicate or empty slot cascades to the next unused Süper Lig club (one not already in another slot); semi-finals and final at neutral venues |
| Superpuchar Polski | previous Ekstraklasa champion v previous Puchar Polski winner, at the champion's ground, straight to penalties after 90 minutes; on a **double** the opponent is the **Ekstraklasa runner-up** |
| Supercopa Rei | previous Série A champion v previous Copa do Brasil winner |
| Supercopa Argentina | previous Primera División champion v previous Copa Argentina winner |

A club that won both its league and its cup sends the league runner-up, and a
cup that did not run or left no winner sends the next league place. The supercup
page names each club's source in a `FIELD` line (`PL 1ST`, `FAC WINNER`, and the
double or missing-cup fallbacks), so the opening fixture reads as earned rather
than inferred.

## Cards and availability

Every cup tie — watched or auto-simmed — settles cards, injuries and appearances
through the same path as a league game ([DR-20261129-10](dr-20261129-10)). A
straight red or a second yellow bans one match **of that cup only**, and is
served by the club's next fixture in the same competition; ordinary cup yellows
are recorded per competition for the encyclopedia and never count towards the
league's 5 / 10 / 15 table. An injury is body-wide and keeps the player out of
every competition, and a ban still unserved when the cup runs out of fixtures
carries into next season ([Suspensions](suspensions), [Injuries](injuries),
[DR-20261128-34](dr-20261128-34)). When the club leaves the cup — relegated out
of its entry pool, or the player sold to a club in another association — a cup
ban re-scopes to that country's domestic cups, or lapses at the boundary if the
club plays none ([DR-20261130-05](dr-20261130-05)). Each side's eleven is recorded in
`league_player_stat` under the cup's own id, so a cup appearance and a cup goal
read on the player's season line and the club's scorer list, while the league's
leaders stay the league's own.

## Prize money

Every round that settles pays: the round's pot is split between the clubs that
played it, paid the day the round completes, and the winner takes the champion
share on top when the final settles. Each payment is one `prize` ledger line
tagged `FAC:R4` or `FAC:champion`. Supercups pay from their own smaller pool.
Amounts are balance knobs in `data/market_rules.json` §`prize`;
[Finances](finances) holds the shape table and
[DR-20261129-08](dr-20261129-08) the reasoning.

## Out of scope

- Qualifying rounds below the first round proper: the seed's 32 FA Cup qualifiers
  are the National League clubs plus eight tier-6 stubs, and the Copa's
  preliminary round is ten stub ties.
- Replays, away goals, and a second leg in a round the real competition plays
  over one.
- Geography beyond the seed's north/south band.
- The real Greek Cup's 20-club league phase. v1 is the 50-club knockout.

## For agents

- Code: `scripts/data/` cup catalog and entrant seed; `scripts/sim/league_cup_*.gd`;
  `LeaguePrizeSettle.cup_round` pays each round as it settles;
  `LeagueCupPools` for the entry pool a rollover rebuilds; `LeagueSeasonBoot` and
  `LeagueSeason` for the shared clock; the season hub and bracket UI in
  `scripts/ui/`.
- Data: `tools/pl_snapshot.py` adds the cup competitions, stub clubs and priors;
  `competition_member` marks the entry pools.
- Tests: `tests/` cup format, draw determinism, tie settlement, calendar chunking,
  save/load and Europe cascade.

## Constraints

Cup draw integrity — unique keys and no club on two dates — is
[Fixtures constraints](fixtures-constraints); the cup pools the rollover
rebuilds are [Season geometry constraints](season-geometry-constraints).
