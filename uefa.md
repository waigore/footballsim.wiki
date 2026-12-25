# UEFA club competitions (2026/27)

The three continental competitions run beside the domestic leagues on the same
season clock: the **Champions League** (`UCL`), the **Europa League** (`UEL`) and
the **Conference League** (`UECL`). Each is a full tournament — qualifying with
two paths, a 36-club league phase, and knockouts through to a one-off final — and
each keeps its own table, fixtures and ledger. The screens live in
[UX — Europe](europe); the data model in
[DR-20261128-15](dr-20261128-15).

The domestic pages stay the mechanics source of truth for their own leagues. This
page covers only what is continental.

## The live access list

The entry **shape is rebuilt from live coefficients**, not frozen: how many
places an association gets, in which round, follows its rank in the five-season
association ranking, and an association that climbs inherits the bundle of the
rank it reaches. The game ships **five prior seasons** of association and club
coefficients for every association, so the ranking is legal from season one and
the seeded prior order reproduces the shipped 2026/27 shape exactly.

| What moves | From |
|------------|------|
| Which association gets how many places, in which round | The access-by-rank table, picked by the live ranking |
| Which pot a league-phase club sits in | `max(club five-season total, 0.20 × association five-season total)` |
| Which clubs fill the shipped countries' places | That season's league finishes and cup winners, in the cascade |
| Which clubs fill every other association's places | Authored stub clubs; a gained place pulls the next reserve stub, a lost place releases the lowest-coefficient entrant |

An open save keeps the ledger and binding it was created with, exactly as
`league_rules` works for the domestic leagues.

## Coefficients, lags and honours

The sim implements the exact Annex D formulas; the seed's table is the machine copy.

- **Points.** Qualifying and play-off results earn the **association** 1 win /
  0.5 draw; a shootout counts as a draw. League-phase and knockout results earn
  the club and the association 2 win / 1 draw.
- **Bonuses.** A league-phase finishing bonus per place above 24th (UCL 6.0 base
  to 12.0 for 1st, UEL to 6.0, UECL to 4.0) and knockout progression from the
  round of 16 (+1.5 UCL, +1.0 UEL, +0.5 UECL). The knockout play-off pays match
  points only.
- **Minima.** Reaching the UEL league phase guarantees 3.0 and the UECL league
  phase 2.5 for the club coefficient; a qualifying exit takes a fixed round
  floor. Minima never raise an association's coefficient.
- **Association season coefficient.** The association's club points divided by
  the distinct clubs it entered, truncated to three decimals.
- **Lags.** Season N's results settle at the rollover. They award the EPS and
  title holders for season N+1, and the ranking at the end of N binds the base
  access list for season N+2. Seasons one and two share the shipped 2026/27
  shape; season three is the first moved by results.
- **EPS.** Exactly two places each season, to the two associations with the best
  single-season coefficient of the previous season, each entering its best club
  not already in the league phase. Stub associations are eligible.
- **Title holders.** The UCL and UEL winners enter the UCL league phase. When a
  winner already qualified through its league, its slot is not passed down: the
  access list's vacancy variant rebuilds the champions path so the league phase
  still holds exactly 36. When a winner finished outside its association's
  domestic European places, the association gains an extra place.

## League-phase composition

Each competition's league phase holds exactly 36 clubs, composed as
`1 UCL TH + 1 UEL TH + 2 EPS + rank places + qualifying winners = 36`, and every
qualifying round's field is even so its ties pair cleanly. A short or long field
is a reported defect, never something a slice absorbs.

## Special associations

Liechtenstein enters one club in the UECL second qualifying round main path at
every rank and never takes a league place. That slot is a `CUP_ONLY` place
(`slot_kind = cup`, detail `LIE`): there is no playable Liechtenstein Cup, so
every season it selects FC Vaduz with source `LIECHTENSTEIN CUP WINNER`; it
never uses the carried or stub fallback and never mints a second `LIE` club.
FC Vaduz is a single club record with association `LIE` inside the Swiss
pyramid (`SSL`/`SCL`) and is never eligible for a `SUI` UEFA place or the Swiss
Cup; those cross-border rules are `C-GEOM-28` in
[Season geometry constraints](season-geometry-constraints). Russia has no
entrant and no rank allocation.

## Entrants

Only the eighteen shipped European associations enter real clubs: England, Spain,
Germany, Italy, the Netherlands, France, Portugal, Belgium, Scotland,
Switzerland, Turkey, Greece, Czechia, Austria, Poland, Norway, Denmark and
Sweden. Every other association that appears in the 2026/27
list enters a **stub** — a club record with a name, an association, colours and a
playable rating band, and nothing else. A stub is first class everywhere a player
meets it: it draws, it plays, it can be followed and watched, and it can win a
competition. It is not licensed data, and no page claims otherwise.

The seed fills **237 places**: 81 in the Champions League, 45 in the Europa League
and 111 in the Conference League. Fifty-nine of today's entrants are real clubs —
nine English, eight Spanish, seven German, seven Italian, six Dutch, seven French,
five Portuguese, five Belgian and five Scottish — and the other 178 are stubs.
Greece's five stubs become real Super League 1 clubs, which takes the real count
to 64 and the stubs to 173. Czechia's five stubs become real Chance Liga clubs,
which takes the real count to 69 and the stubs to 168, and retires the last
permanent direct Champions League league-phase stub. Norway's five stubs become
real Eliteserien clubs, which takes the real count to 74 and the stubs to 163.
Turkey's five stubs become real Süper Lig clubs, which takes the real count to
79 and the stubs to 158. Poland's five stubs become real Ekstraklasa clubs,
which takes the real count to 84 and the stubs to 153. Austria's five stubs
(`AUT-LAS1` LASK, `AUT-SG1` Sturm Graz, `AUT-RBS1` Red Bull Salzburg, `AUT-AW1`
Austria Wien, `AUT-RW1` Rapid Wien) become real Austrian Bundesliga clubs,
which takes the real count to 89 and the stubs to 148. Denmark's four stubs
(AGF, Midtjylland, Nordsjælland and Copenhagen) become real 3F Superliga clubs,
which takes the real count to 93 and the stubs to 144. Sweden's four stubs
(Mjällby AIF, Hammarby IF, GAIS and IFK Göteborg) become real Allsvenskan
clubs, which takes the real count to 97 and the stubs to 140. Switzerland's
four `SUI` stubs (Thun, St. Gallen, Lugano and Sion) and Liechtenstein's Vaduz
stub become real seeded clubs (FC Thun, FC St. Gallen 1879, FC Lugano, FC Sion
and FC Vaduz), which takes the real count to 102 and the stubs to 135. Every entrant is a club the
encyclopedia can open: a foreign club the shipped countries never play still has
a name, a country and eleven starters.

**The Netherlands (frozen rank 6)** carries its own six places, and one of them is
a new slot kind. The Eredivisie fills 1–2 into the Champions League league phase,
3rd into UCL third qualifying round, the KNVB Beker winner into the Europa League
league phase, 4th into UEL second qualifying round, and the **European play-off
winner** into the Conference League second qualifying round. No league place
fills that last slot, so the access row names a `playoff` entry. Its cup fallback
is also Dutch, not the generic cursor: a KNVB winner already in the UCL places
hands the UEL place to the **5th**, who leaves the play-off, so the field reads
6–9. The `playoff` slot is **scoped to the Netherlands, Austria and Denmark**: each
reads only its own play-off winner. If another association drops to rank 6
under the live coefficients it fills its Conference League slot from its own
league table (5th), never from a Dutch, Austrian or Danish play-off winner.
Denmark's hook runs at frozen rank 16 and at live ranks 13 and 6, the ranks
whose bundles carry a `playoff` slot. The `playoff` slot, that fallback and the
per-association cup are `C-GEOM-08` in
[Season geometry constraints](season-geometry-constraints).

**France (frozen rank 5)** fills its own seven places from Ligue 1 and the Coupe
de France: 1st–3rd into the Champions League league phase, 4th into UCL third
qualifying round, the Coupe de France winner and 5th into the Europa League
league phase, and 6th into the Conference League play-off round. Its cup slot is
resolved per association — `cup_of(iso, competition)` reads the Coupe de France,
never the FA Cup. Season one replaces the seven historical French UEFA stubs
(Paris Saint-Germain, Lens, Lille, Lyon, Marseille, Rennes, Monaco) with the real
Ligue 1 clubs in those same slots; AS Monaco stays French.

**Portugal (frozen rank 7, #1363)** fills its five places from Liga Portugal 1 and
the Taça de Portugal at season one: 1st–2nd into the Champions League league
phase, the Taça de Portugal winner into the Europa League league phase, 3rd into
UEL second qualifying round and 4th into the Conference League second qualifying
round. Its cup slot reads the Taça de Portugal per association. Season one
replaces the five Portuguese UEFA stubs (Porto, Sporting CP, Torreense, Benfica,
Braga) with the real Liga Portugal 1 clubs. No `playoff` slot: were Portugal to
move to rank 6 under the live coefficients, 5th would fill its Conference League
place from the league table, never a Dutch play-off winner.


**Belgium (frozen rank 8, #1383)** fills its five places from the Belgian Pro
League and the Croky Cup at season one: 1st into the Champions League league
phase, 2nd into UCL third qualifying round (league path), the Croky Cup winner
into the Europa League play-off round, 3rd into UEL second qualifying round and
4th into the Conference League second qualifying round. Its cup slot reads the
Croky Cup per association. Season one replaces the five Belgian UEFA stubs (Club
Brugge, Union Saint-Gilloise, Sint-Truiden, Anderlecht, Gent) with the real Pro
League clubs; the post-cascade prior has Union SG in the UCL Q3 slot and
Sint-Truiden holding the UEL play-off fallback. No `playoff` slot.


**Scotland (frozen rank 14, #1485)** fills its five places from the Scottish
Premiership and the Scottish Cup at season one: 1st into the Champions League
play-off (champions path), 2nd into UCL second qualifying round (league path),
the Scottish Cup winner into the Europa League third qualifying main path, and
3rd–4th into the Conference League second qualifying main path. Its cup slot
reads the Scottish Cup per association. Season one replaces the five Scottish
UEFA stubs (Celtic, Heart of Midlothian, Rangers, Motherwell, Hibernian) with
the real Premiership clubs in those same slots. The Scottish League Cup never
enters Europe. No `playoff` slot; the rank bundles below the frozen eight mark
a UEL cup slot at every rank, so a live move to rank 13 or 15 never drops the
Scottish Cup out of Europe.


**Greece (frozen rank 12, #1886)** fills its five places from Super League 1 and
the Greek Football Cup. Season one keeps the frozen 2026/27 entrants and
replaces the five Greek UEFA stubs (`GRE-AA1` AEK Athens, `GRE-OLY1` Olympiacos,
`GRE-OFI1` OFI, `GRE-PAO1` PAOK, `GRE-PAN1` Panathinaikos) with the real Super
League 1 clubs in those same slots. The shape is: 1st into the Champions League
play-off (champions path), 2nd into the Champions League third qualifying round
(league path), the Greek Football Cup winner into the Europa League play-off,
3rd into the Europa League second qualifying round, and the Conference League
second qualifying main path to **5th** when the cup winner finished 1st–4th, or
to **4th** when the cup winner finished outside the top four (5th–14th). Its cup
slot reads the Greek Football Cup per association. A cup winner from Super
League 2 or below keeps that Europa League place; there is no special case. No
`playoff` slot. Season two refills this same rank-12 shape from the live table
and cup. From season three the shape can move with the live coefficients.


**Czechia (frozen rank 9, #1892)** fills its five places from Chance Liga and
the MOL Cup. Season one keeps the frozen 2026/27 entrants and replaces the five
Czech UEFA stubs (`CZE-SP1` Slavia Prague, `CZE-SP21` Sparta Prague, `CZE-VP1`
Viktoria Plzeň, `CZE-HK1` Hradec Králové, `CZE-JAB1` Jablonec) with the real
Chance Liga clubs in those same slots. That replacement closes the last
permanent direct Champions League league-phase stub. The shape is: 1st into the
Champions League league phase, 2nd into the Champions League third qualifying
round (league path), the MOL Cup winner into the Europa League play-off, 3rd
into the Europa League second qualifying round, and 4th into the Conference
League second qualifying main path. Its cup slot reads the MOL Cup per
association. No `playoff` slot. Season two refills this same rank-9 shape from
the live table and cup. From season three the shape can move with the live
coefficients.


**Austria (frozen rank 13, #1897)** fills its five places from the Austrian
Bundesliga, the ÖFB-Cup and the Austrian Conference League play-off. Season one
keeps the frozen 2026/27 entrants and replaces the five Austrian UEFA stubs
with the real Bundesliga clubs in those same slots: LASK, Sturm Graz, Red Bull
Salzburg, Austria Wien and Rapid Wien. The shape is: 1st into the Champions
League play-off (champions path), 2nd into the Champions League second
qualifying round (league path), the ÖFB-Cup winner into the Europa League third
qualifying main path, 3rd into the Conference League second qualifying main
path (slot 0), and the **play-off winner** into the Conference League second
qualifying main path (slot 1). That last slot is a `playoff` slot, like the
Netherlands', so the rank-13 access row binds the cup slot to the ÖFB-Cup and
the second Conference League slot to the play-off. The play-off field and its
cases are in [Season](season) §Austrian place bands. Its cup slot reads the
ÖFB-Cup per association. Season two refills this same shape from the live
table, cup and play-off. From season three the shape can move with the live
coefficients.


**Norway (frozen rank 11, #1907)** fills its five places from Eliteserien and
the NM Cupen. Season one keeps the frozen 2026/27 entrants and replaces the five
Norwegian UEFA stubs (`NOR-VIK1` Viking, `NOR-BG1` Bodø/Glimt, `NOR-LIL1`
Lillestrøm, `NOR-TRO1` Tromsø, `NOR-BRA1` Brann) with the real Eliteserien clubs
in those same slots. The shape is: 1st into the Champions League play-off round
(champions path), 2nd into the Champions League third qualifying round (league
path), the NM Cupen winner into the Europa League play-off, 3rd into the Europa
League second qualifying round, and 4th into the Conference League second
qualifying main path. Its cup slot reads the NM Cupen per association. Norway is
the first **calendar-year** association: the June rollover reads the most
recently completed Eliteserien archive table together with the NM Cupen winner
crowned the previous May (the November 2026 table and the May 2027 final feed
2027/28), and the Rules & qualification projection performs the same lookup, so
`C-UEFA-10` holds club for club. No `playoff` slot. From season three the shape
can move with the live coefficients.


**Turkey (frozen rank 10, #1878)** fills its five places from the Süper Lig and
the Türkiye Kupası. Season one keeps the frozen 2026/27 entrants and replaces
the five Turkish UEFA stubs with real Süper Lig clubs in those same slots
(Galatasaray, Fenerbahçe, Trabzonspor, Beşiktaş and İstanbul Başakşehir). The
shape is: 1st into the Champions League league phase, 2nd into the Champions
League second qualifying round (league path), the Türkiye Kupası winner into the
Europa League play-off, 3rd into the Europa League second qualifying round, and
4th into the Conference League second qualifying main path. Its cup slot reads
the Türkiye Kupası per association, and a cup winner already in those places
cascades down the Süper Lig table. No `playoff` slot. Season two refills this
same rank-10 shape from the live table and cup. From season three the shape can
move with the live coefficients.


**Poland (frozen rank 15, #1902)** fills its five places from Ekstraklasa and
the Puchar Polski. Season one keeps the frozen 2026/27 entrants and replaces
the five Polish UEFA stubs (`POL-LP1` Lech Poznań, `POL-GZ1` Górnik Zabrze,
`POL-JBY1` Jagiellonia Białystok, `POL-RCS1` Raków Częstochowa, `POL-GK1` GKS
Katowice) with the real Ekstraklasa clubs in those same slots. The shape is:
1st into the Champions League second qualifying round (champions path), 2nd
into the Champions League second qualifying round (league path), the Puchar
Polski winner into the Europa League third qualifying main path, 3rd into the
Conference League second qualifying main path slot 0, and 4th into the
Conference League second qualifying main path slot 1. Its cup slot reads the
Puchar Polski per association. The four `POL-POLR*` stubs stay as Poland's
rank-movement reserve pool (`C-UEFA-08`) and are not replaced by real
lower-tier clubs. No `playoff` slot. Season two refills this same rank-15 shape
from the live table and cup. From season three the shape can move with the live
coefficients.


**Denmark (frozen rank 16, #2356)** fills its four places from the 3F Superliga,
the DBU Pokalen and the Danish European play-off. Season one keeps the frozen
2026/27 entrants and replaces the four Danish UEFA stubs (AGF, Midtjylland,
Nordsjælland and Copenhagen) with the real Superliga clubs in those same slots.
The shape is: 1st into the Champions League second qualifying round (champions
path), the DBU Pokalen winner into the Europa League second qualifying round,
2nd into the Conference League second qualifying main path (slot 0), and the
**play-off winner** into the Conference League second qualifying main path (slot
1). That last slot is a `playoff` slot, so the rank-16 access row binds the cup
slot to the DBU Pokalen and the second Conference League slot to the play-off.
The play-off field and every cup-winner finish are in
[Season](season) §Danish place bands. Its cup slot reads the DBU Pokalen per
association. Season two refills this same shape from the live table, cup and
play-off. From season three the shape can move with the live coefficients. When
Denmark's live `season + 1` access row has no `playoff` slot (for example a move
to rank 15 or 17), or UEFA is off, the play-off records `not played — NO
CONTINENTAL SLOT AT THIS RANK` or `not played — UEFA OFF` and every Conference
League berth fills from the league table.


**Sweden (frozen rank 20, #2364)** fills its four places from Allsvenskan and
Svenska Cupen. Season one keeps the frozen 2026/27 entrants and replaces the
four Swedish UEFA stubs with the real Allsvenskan clubs in those same slots:
Mjällby AIF in the Champions League second qualifying round (champions path),
Hammarby IF in the Europa League second qualifying round (the cup slot), and
GAIS and IFK Göteborg in the Conference League second qualifying main path.
The shape is: 1st into `UCL Q2CH`, the Svenska Cupen winner into `UEL Q2`, and
2nd and 3rd into `UECL Q2MP`; a cup winner already placed passes the place down
the table by the standard cascade ([Season](season) §Swedish place bands). Its
cup slot reads Svenska Cupen per association. No `playoff` slot. Sweden is the
second **calendar-year** association and shares Norway's path: the June
rollover reads the most recently completed Allsvenskan archive table together
with the Svenska Cupen winner crowned the previous May (the November 2026 table
and the May 2027 final feed 2027/28), and the Rules & qualification projection
performs the same lookup, so `C-UEFA-10` holds club for club. If no completed
Allsvenskan season is archived yet, Sweden's places carry over last season's
entrants, labelled `CARRIED OVER`. From season three the shape can move with
the live coefficients ([DR-20261223-03](dr-20261223-03)).


**Switzerland (frozen rank 17, #2555)** fills its four `SUI` places from the
Swiss Super League (`SSL`) and the Swiss Cup (`SC`) at season one: 1st into the
Champions League second qualifying round (champions path), the Swiss Cup winner
into the Europa League second qualifying round, and 2nd–3rd into the Conference
League second qualifying main path. Season one replaces the four `SUI` stubs:
FC Thun (`UCL Q2CH`), FC St. Gallen 1879 (`UEL Q2`, cup holder), FC Lugano and
FC Sion (`UECL Q2MP`), all real seeded clubs. Its cup slot reads the Swiss Cup
per association. No `playoff` slot: a live-rank bundle carrying `playoff` fills
from the eligible `SSL` order (the `playoff` kind stays scoped to `NED`, `AUT`
and `DEN`). **FC Vaduz never occupies a `SUI` place** — every place pick and
cascade fallback skips any club whose association is not `SUI`, and a Vaduz
qualifying finish passes the place down the `SSL` order (named in the table
notice). Vaduz is never Swiss champion: if it finishes 1st, the champion honour
and `UCL Q2CH` slot go to the highest-placed `SUI` club. Liechtenstein's own
`UECL Q2MP` slot still selects FC Vaduz every season. With the Swiss Cup
inactive, the `SUI` `UEL Q2` slot falls back to the next eligible `SSL` `SUI`
club, labelled `CASCADE FALLBACK · SSL <N>TH`, still skipping Vaduz. Season two
keeps the frozen shape, refilling `SUI` places from the completed `SSL` table
and the `SC` winner; from season three the shape moves with the live
coefficients ([DR-20261225-21](dr-20261225-21)).


**Season one** fills the shipped associations' places from the 2025/26 outcomes
in the seed. A cup winner already qualified for a higher competition passes the
place down its league table, and the cascade is named on the entrants reading
rather than hidden. The cups themselves are
[Domestic cups and supercups](domestic-cups).

**Season two and later** rebuilds the shape from the ranking and replaces the
membership at the rollover ([Multi-season](multi-season)):

| Association | Filled from |
|-------------|-------------|
| England, Spain, Germany, Italy, the Netherlands, France, Portugal, Belgium, Scotland, Switzerland, Turkey, Greece, Czechia, Austria, Poland, Norway, Denmark and Sweden | That season's final league places, its cup winners and (for the Netherlands, Austria and Denmark) its play-off winner, in the published cascade |
| Every other association | Its authored stub clubs in the slots its rank grants; a gained place pulls the next reserve stub |
| An association whose league is not active | Last season's entrants, labelled **carried over** |
| A cup that did not run, or a cup winner already in Europe | The next league place, with the fallback named (the Netherlands names the 5th) |
| An association granted an EPS | Its best club not already in the league phase, labelled **EPS** |
| A title holder | A UCL league-phase place, labelled **UCL / UEL TITLE HOLDER** |

- League places are spent in order across the three competitions: England's five
  Champions League places are its top five, its Europa League cup slot is the FA
  Cup winner, and its Conference League slot is the League Cup winner.
- **A calendar-year association reads its most recently completed season.**
  Norway's June rollover takes the latest completed Eliteserien archive table
  and the NM Cupen winner crowned the previous May, and Sweden's the latest
  completed Allsvenskan table and the May Svenska Cupen winner, so a league that
  finished the previous November still fills the coming season's places.
- **A club is entered once.** The place it takes is consumed, so a cup winner who
  finished in a higher competition's places passes the cup place down.
- **Title holders enter the league phase.** The previous Champions League and
  Europa League winners take a UCL league-phase place; a winner already in its
  league's places rebuilds the champions path rather than passing a place down,
  and one outside domestic Europe adds an association place.
- The entrants reading names every club with its place: `EPS`,
  `UCL TITLE HOLDER`, `UEL TITLE HOLDER`, `LEAGUE PLACE`, `CUP WINNER`,
  `CASCADE FALLBACK`, `CARRIED OVER`, `STUB SLOT`, newest round first. A
  title-holder vacancy that rebuilds the champions path is captioned once at the
  top of the list.

## The path

Each competition runs its own qualifying, and a club that loses its tie **drops**
into the competition below rather than going out. A club holds at most one
**live** entry — a non-`drop:` membership — so a club that drops in keeps its
original entry and adds a `drop:` row below; that invariant is `C-GEOM-02` in
[Season geometry constraints](season-geometry-constraints). The three tables
below are the 2026/27 seed shape. Association numbers are the entrant order over
the 54 participating associations: Russia is excluded, so its gap is closed.

### Champions League

| Round | Enters here | Arrives from | Leaves to |
|-------|-------------|--------------|-----------|
| First qualifying round | 28 champions, associations 24–25, 28–42 and 44–54 | — | 12 losers → UECL Q2 champions path, 2 → UECL Q3 champions path |
| Second qualifying round (champions path) | 10 champions, associations 15–22 and 26–27 | 14 Q1 winners | 12 losers → UEL Q3 champions path |
| Second qualifying round (league path) | 4 league places, associations 10 and 13–15 | — | 2 losers → UEL Q3 main path |
| Third qualifying round (champions path) | — | 12 Q2 champions-path winners | 6 losers → UEL play-off round |
| Third qualifying round (league path) | 6 league places, associations 5–6, 8–9 and 11–12 | 2 Q2 league-path winners | 4 losers → UEL league phase |
| Play-off round (champions path) | 4 champions, associations 11–14 | 6 Q3 champions-path winners | 5 losers → UEL league phase |
| Play-off round (league path) | — | 4 Q3 league-path winners | 2 losers → UEL league phase |
| League phase | 29 direct places (league places labelled for the title holders and European Performance Spots) | 5 champions-path and 2 league-path play-off winners | 25th–36th out |

A qualifying tie is two legs, the better-ranked club hosting the second, with
extra time and then penalties when the aggregate is level.

### Europa League

| Round | Enters here | Arrives from | Leaves to |
|-------|-------------|--------------|-----------|
| First qualifying round | 12 cup winners, associations 21–32 | — | 6 losers → UECL Q2 main path |
| Second qualifying round | 5 cup winners, associations 16–20; 7 league places, associations 6–12 | 6 Q1 winners | 9 losers → UECL Q3 main path |
| Third qualifying round (champions path) | — | 12 UCL Q2 champions-path losers | 6 losers → UECL play-off round (champions path) |
| Third qualifying round (main path) | 3 cup winners, associations 13–15 | 9 Q2 winners; 2 UCL Q2 league-path losers | 7 losers → UECL play-off round (main path) |
| Play-off round | 5 cup winners, associations 8–12 | 13 Q3 winners; 6 UCL Q3 champions-path losers | 12 losers → UECL league phase |
| League phase | 13 direct places by place and cup | 12 play-off winners; 4 UCL Q3 league-path losers; 5 UCL champions-path play-off losers; 2 UCL league-path play-off losers | 25th–36th out |

### Conference League

| Round | Enters here | Arrives from | Leaves to |
|-------|-------------|--------------|-----------|
| First qualifying round | 52 league places: one each, associations 29–32; two each, associations 33–42 and 50–54; three each, associations 44–49 | — | 26 losers out |
| Second qualifying round (champions path) | — | 12 UCL Q1 losers | 6 winners → Q3 champions path; 6 losers out |
| Second qualifying round (main path) | 54 clubs: the rank-6 play-off winner; one league place each, associations 7–12 and 29–42; two each, associations 13–28; Liechtenstein's cup winner, association 43 | 26 Q1 winners; 6 UEL Q1 losers | 43 losers out |
| Third qualifying round (champions path) | — | 6 Q2 champions-path winners; 2 UCL Q1 losers | 4 winners → play-off champions path; 4 losers out |
| Third qualifying round (main path) | — | 43 Q2 main-path winners; 9 UEL Q2 losers | 26 winners → play-off main path; 26 losers out |
| Play-off round (champions path) | — | 4 Q3 champions-path winners; 6 UEL Q3 champions-path losers | 5 winners → league phase; 5 losers out |
| Play-off round (main path) | The rank-1 cup winner and four league places, associations 2–5 | 26 Q3 main-path winners; 7 UEL Q3 main-path losers | 19 winners → league phase; 19 losers out |
| League phase | — | 12 UEL play-off losers; 5 champions-path and 19 main-path play-off winners | 25th–36th out |

The Conference League is the floor: nothing drops out of it into another
competition, and a club that loses there is out of Europe.

## League phase

| Competition | Clubs | Matches each | Home | Away |
|-------------|------:|-------------:|-----:|-----:|
| Champions League | 36 | 8 | 4 | 4 |
| Europa League | 36 | 8 | 4 | 4 |
| Conference League | 36 | 6 | 3 | 3 |

Each club is seeded into one of four **pots** of nine by its live seeding value,
`max(club five-season total, 0.20 × association five-season total)`. A club plays
two opponents from each pot — one at home, one away — and never meets a club from
its own association. The Conference League plays three pots' worth of pairs and
leaves one pot unpaired, so its six games are spread across the same four pots as
evenly as six allows.

The value is **measured, not stored**: the draw ranks the field by the seeding
value, tie-break latest season then prior season then club name, and the UCL
title holder is pot-one seed one. A club whose own total is lifted by the
association floor reads both numbers on its page rather than a blended figure.

| Place after the league phase | What happens |
|------------------------------|--------------|
| 1st–8th | Straight to the round of 16, seeded |
| 9th–16th | Knockout play-off, **seeded** — hosts the second leg |
| 17th–24th | Knockout play-off, unseeded |
| 25th–36th | Out of the competition |

The table ranks by the full Article 18 chain: points, goal difference, goals for,
away goals for, wins, away wins, opponents' points, opponents' goal difference,
opponents' goals for, disciplinary points, club coefficient, then club name. The
table caption names the chain, and an expanded row shows the club coefficient
when the sort reaches it.

## Knockouts

| Round | Clubs | Legs |
|-------|------:|------|
| Knockout play-off | 16 (9th–24th) | 2 |
| Round of 16 | 16 (1st–8th + 8 play-off winners) | 2 |
| Quarter-final | 8 | 2 |
| Semi-final | 4 | 2 |
| Final | 2 | 1 |

The higher seed hosts the second leg of every two-legged round and is the nominal
home side of the final. A level aggregate goes to extra time — half an hour at a
third of the fixture's own expected goals — and then to the same shootout the
domestic play-offs and the Relegation use. A one-off final level after ninety
plays extra time and penalties from the same seed.

A European tie is **not** written to the domestic calendar. It is drawn from the
save's seed with the season's own Poisson model, so a save settles its brackets
the same way every time it is reopened.

A watched European tie follows the same law as a watched cup tie
([DR-20261130-02](dr-20261130-02)): the round's own rule decides extra time then
kicks, a first leg plays neither, a straight-to-kicks round takes kicks at 90,
and the engine owns the recorded score, extra-time goals, shootout score and
winner. The auto path still settles from the seed, and both paths share one
shootout law.

## Draws

Every draw is **deterministic from the save's season seed**: the same save at the
same season always draws the same fixtures, and reopening a save never reshuffles
a competition.

| Draw | Constraint |
|------|-----------|
| Qualifying and play-off rounds | Seeded against unseeded, split by live club coefficient; the higher-coefficient club hosts the second leg; no same-association pairing |
| League phase | Pots honoured, two opponents per pot, one home and one away, no same-association pairing |
| Knockout play-off | 9th–16th seeded against 17th–24th, no same-association pairing |
| Round of 16 onward | Seeded bracket — the higher seed hosts the second leg, no same-association pairing before the quarter-final |

Each draw also produces its **ceremony**: the pot a club is drawn from, the order
it is revealed and the pairs it creates. The ceremony is presentation only — the
league phase's fixtures exist as soon as the draw is settled, which is why a
skipped ceremony still leaves the same competition.

## Calendar

UEFA nights sit on the shared clock beside the domestic leagues.

| Window | Date |
|--------|------|
| Qualifying | July–August |
| League phase | September–January, one matchday grid from the league-phase anchor |
| Knockout play-off | February |
| Round of 16 | March |
| Quarter-final, semi-final | April |
| Final | Late May / early June |

Each round's rule date is canonical: a tie is dated on its round's own date. The
round dates fall on the traditional UEFA nights, but the date, not a weekday
rule, is what the save uses. The league phase places each of its matchdays on
one date from the anchor rather than spreading a matchday across Tuesday,
Wednesday and Thursday.

A UEFA date is fixed. When a tie shares a date with a league fixture, the
**league** fixture yields and is postponed to the next free midweek in its own
league's window; the UEFA tie stays on its round date, so the bracket and
draw keep reading that date. See [DR-20261203-03](dr-20261203-03) and
[Fixtures constraints](Fixtures-constraints).

`Continue` settles every UEFA fixture due on the day being advanced, in
competition order, in chunks — a midweek round is settled the same way a domestic
matchday is, so a full UEFA night does not freeze the screen. The calendar page
filters `ALL` / `UCL` / `UEL` / `UECL` and captions a European day `UEFA NIGHT`.

## Prize money

Europe is where the money is. Three payments, all one `prize` ledger line each:

| Payment | Line tag | When |
|---------|----------|------|
| League-phase place | `UCL:place:7` | the phase completes, on the same place curve the leagues use |
| Win bonus | `UCL:win:<fixture>` | the day a league-phase win is recorded; a draw pays nothing |
| Knockout round | `UCL:R16` | the day the round settles, the round's pot split between the clubs that played it |

The place pool, the win bonus and each round's pot live in
`data/market_rules.json` §`prize` under `uefa` ([Finances](finances),
[DR-20261129-08](dr-20261129-08)). A win cannot pay twice, so replaying a
fixture or reopening a save leaves the ledger alone.

## Cards and availability

A watched European tie settles its cards on its own tournament. A straight red or
a second yellow bans one match **of that competition only** — a Champions League
red costs the next Champions League fixture, not the next league game — and
European yellows are recorded per competition without a threshold, so the
league's 5 / 10 / 15 table never sees them. An injury is body-wide, keeps the
player out of every competition, and a ban still unserved when the tournament
ends for the club carries into next season ([Suspensions](suspensions),
[Injuries](injuries), [DR-20261128-34](dr-20261128-34)). The Champions, Europa
and Conference Leagues are one pool for a carried ban: if the club drops from one
to another, the ban follows; if it fails to qualify at all, the ban lapses at the
boundary ([DR-20261130-05](dr-20261130-05)).

## Interest and Watch

Interest is one shortlist for every competition, so a followed club's UEFA night
defaults to **Watch** exactly as its league game does, unless the player chose
Auto for that tie or for the whole club. Every UEFA install — a play-off or
knockout draw, or the league phase's own fixture write — re-syncs interest in
that same step, so a followed club's new tie takes the club default before
Continue can auto-sim it. The Europe hub, the qualifying columns and the bracket
mark a followed tie `FOLLOWED` as the league hub marks the club in gold
([Season §Teams of Interest](season), [Interest constraints](interest-constraints),
[DR-20261130-01](dr-20261130-01)).

## What Europe does not do

- **No Super Cup, no mid-season shape rewrite, no live UEFA.com feed.** The
  access list rolls only at the rollover ([Multi-season](multi-season)).
- **No separate UEFA financial rule set, no home-grown chores and no career
  inbox.** Squad registration itself is real and lives in
  [Registration and associations](registration): the Champions League, Europa
  League and Conference League each carry a 25-slot list with four
  association-trained places and no non-EU cap, frozen at window close, and the
  god **force** cannot skip a list or a permit. Association-trained means the
  player's association matches the club's, read from the one nationality table
  ([Registration and associations](registration)): a home-nation player counts as
  association-trained at a club in the English association. A stub entrant has no
  squad to register, so its playable eleven is registered automatically. A UEFA
  list over its ceiling has its own `UNLIST`/`RELEASE` door on the club and player
  pages, acts on that list alone, and sheds and relists at each submission exactly
  as the domestic list does ([DR-20261130-04](dr-20261130-04)). After a club's
  last league-phase fixture the same list reopens for a subsequent registration
  until 4 February, taking up to three new names and still at the 25 ceiling
  ([DR-20261130-07](dr-20261130-07)).
- **No dropped club returning to its domestic league mid-season.** A European
  fixture is separate from the domestic one; a club plays both.
- **No Super Cup.** The two winners are named on their own podiums and no fixture
  is created between them.

## Constraints

European entry geometry is [Season geometry constraints](season-geometry-constraints);
fixture date integrity is [Fixtures constraints](fixtures-constraints).


## Qualification projection

The league table colours a place; the **Rules & qualification** screen answers what that
place actually earns. It is a read-only reading of the same rollover the season will run:
the season + 1 access binding (or, when the binding has no rows yet, the bundle the live
coefficient rank would write), the cup cascade in pick order, the Eredivisie play-off
berth, and the entry round every slot lands in. It never bootstraps the binding, never
writes a row, and fills unresolvable places with `CARRIED OVER` or `STUB SLOT` exactly as
the rollover does.

Live EPS leaders, the title holders and any provisional season + 2 change are shown as
**information**, not as switches: they are decisions the rollover has not taken. A
what-if keeps only what the rollover recomputes — a club's finish, a cup winner's state
and the Dutch ECL play-off winner — and says so when a points gap sits behind a place.
`C-UEFA-10` (the projection matches the rollover club for club) and `C-UEFA-11` (it writes
nothing) are checked in CI.
