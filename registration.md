# Registration and associations

A transfer is not complete until the player can be **picked**. Registration is
the eligibility layer, separate from the contract and the deal: per competition,
with squad slots, homegrown and association-trained quotas, and a labour-permit
layer that can leave a signed player ineligible. The screens live in
[UX — Transfer hub](transfer-hub); the three records are
[DR-20261128-23](dr-20261128-23), and the free-agent exception is
[DR-20261128-27](dr-20261128-27).

## Associations

Twenty-seven associations ship with a playable league: England (FA), Spain (RFEF),
Germany (DFB), Italy (FIGC), the Netherlands (KNVB), France (FFF), Portugal (FPF),
Belgium (RBFA), Scotland (SFA), Turkey (TFF), Greece (EPO), Czechia (FAČR),
Austria (ÖFB), Poland (PZPN), Norway (NFF), Brazil (CBF), Argentina (AFA),
Colombia (FCF), Uruguay (AUF), Ecuador (FEF), Chile (FFCh), Australia (FA),
Japan (JFA), South Korea (KFA), Denmark (DBU), Sweden (SvFF) and Switzerland
(SFV). Switzerland joins with [DR-20261225-21](dr-20261225-21). Sweden joins
with [DR-20261223-03](dr-20261223-03). Denmark joins with
[DR-20261223-01](dr-20261223-01). Japan joins with
[DR-20261222-07](dr-20261222-07) and South Korea with
[DR-20261222-08](dr-20261222-08). Colombia, Uruguay, Ecuador and Chile join with
[DR-20261222-05](dr-20261222-05). Australia is the eighteenth licensed nation
([DR-20261222-03](dr-20261222-03)). Norway is the seventeenth licensed nation and Poland the sixteenth. Austria is
the fifteenth ([DR-20261221-02](dr-20261221-02)). Czechia is the fourteenth.
Greece is the thirteenth. Turkey is
the twelfth ([DR-20261220-02](dr-20261220-02)). An
association owns its windows, its non-EU cap and its list parameters.
Welsh clubs (Swansea, Cardiff, Wrexham, Newport County) and the two Irish
counties play in the English pyramid and belong to the **English** association
([DR-20261204-01](dr-20261204-01)).

**Italy (FIGC) now covers a four-tier pyramid.** Serie C (`SC3`, 3×20) and
Serie D (`SD`, 9×18) use the same Italian association as Serie A and Serie B:
Italian transfer windows, the FIGC list limits (4 club-trained, 8
association-trained, 2 non-EU), and the Italian `JobMint`/`YouthIntake` country
maps. The four Serie A U23 sides in Serie C are registered as Italian clubs
through `club.reserve_of` and are excluded from the Coppa Italia
([DR-20261225-19](dr-20261225-19)).

**Switzerland (SFV) covers a two-tier pyramid.** The Swiss Super League (`SSL`)
and Swiss Challenge League (`SCL`) use the Swiss association: Swiss transfer
windows, the standard EU/EEA 25-man A-list with 8 homegrown and 4 UEFA
association-trained players, and **no non-EU cap and no labour-permit floor**
(the same as Austria, Denmark and Sweden). `data/nationalities.json` sets
`exempt["SUI"] = ["SUI", "eu_eea"]`, so EU/EEA players at Swiss clubs are not
counted as non-EU. `JobMint` and `YouthIntake` carry the Swiss country map.
FC Vaduz is a Liechtenstein (`LIE`) club inside the Swiss pyramid and uses
Switzerland's windows while there ([DR-20261225-21](dr-20261225-21)).

## Nationality

One published table (`data/nationalities.json`) holds every nationality the seed
uses: its full name and its three-letter code are the same fact (`Netherlands`
and `NED` resolve alike), with the association it belongs to and whether it is
EU/EEA. A blank nationality is cleaned to **Stateless** at data generation, never
guessed at runtime. The permit and the association-trained count both read this
one table.

- **Who is non-EU.** A player is non-EU for a club when his association is not
  the club's and he is **not exempt under that association's treaty set**. The
  table carries five treaty groups — `eu_eea` (the EU plus Norway, Iceland and
  Liechtenstein), `swiss` (Switzerland), `cta` (the UK and Republic of Ireland,
  the Common Travel Area), `samoa` (the Samoa / ACP states) and `eu_assoc` (the
  EU-Association / Malaja states: the Maghreb, Türkiye, Ukraine and the Balkans).
  Each association declares which groups it exempts: France exempts its own, the
  EU/EEA, Switzerland, Samoa/ACP and the EU-Association; England is true
  post-Brexit and exempts only its own and the Common Travel Area, so an EU/EEA
  player now faces the 72-rating permit; Spain adds Samoa and Switzerland; the
  Netherlands, Italy and Germany exempt the EU/EEA plus Switzerland; Switzerland
  exempts its own and the EU/EEA (`exempt["SUI"] = ["SUI", "eu_eea"]`).
- Non-EU classification is a **European-association** rule: a Brazilian or
  Argentine club runs no non-EU cap and no labour permit, so a Brazilian at a
  Brazilian club is never counted against a cap that does not exist there.
- **Residency passports** ([DR-20261223-04](dr-20261223-04)). On the 1st of
  each month every player's days in a residency country are counted from club
  history, loans and his current contract; overlapping spells count once.
  Spain grants its passport after 2 years to Ibero-American nationals;
  Portugal, Belgium, the Netherlands, Italy and France after 5 years. A
  granted passport is used for every non-EU check from then on, so a
  Brazilian with a Portuguese passport frees a non-EU slot. The player page
  contract block shows each clock as an EU RESIDENCY row ("0.7 / 2.0 YRS ·
  ESP") with a progress bar and the expected month ("NEXT MILESTONE:
  EU-EXEMPT (~2027-07)"), then "EU-EXEMPT · *NATIONALITY* PASSPORT SINCE
  *date*". Thresholds are in `data/market_rules.json` §`pipeline.residency`.

## Windows

The 2026/27 dates are real, per association; a later season's dates are
generated from the defaults and labelled `generated`.

| Association | Summer 2026/27 | Winter 2026/27 |
|-------------|----------------|----------------|
| England (FA) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Spain (RFEF) | 1 July – 1 September 2026 | 2 January – 2 February 2027 |
| Germany (DFB) | 1 July – 1 September 2026 | 1 January – 2 February 2027 |
| Italy (FIGC) | 1 July – 1 September 2026 | 2 January – 2 February 2027 |
| Netherlands (KNVB) | 1 July – 1 September 2026 | 1 January – 2 February 2027 |
| France (FFF) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Portugal (FPF) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Belgium (RBFA) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Scotland (SFA) | 10 June – 1 September 2026 | 1 January – 2 February 2027 |
| Switzerland (SFV) | 1 July – 8 September 2026 | 15 January – 15 February 2027 |
| Turkey (TFF) | 30 June – 12 September 2026 | 2 January – 6 February 2027 |
| Greece (EPO) | 1 July – 11 September 2026 | 2 January – 5 February 2027 |
| Czechia (FAČR) | 21 June – 8 September 2026 | 15 January – 15 February 2027 |
| Austria (ÖFB) | 23 June – 3 September 2026 | 3 January – 8 February 2027 |
| Denmark (DBU) | 15 June – 2 September 2026 | 2 January – 2 February 2027 |
| Poland (PZPN) | 1 July – 9 September 2026 | 18 January – 27 February 2027 |
| Norway (NFF) | 30 January – 31 March 2026 | 24 July – 31 August 2026 |
| Sweden (SvFF) | 29 January – 25 March 2026 | 7 July – 31 August 2026 |
| Brazil (CBF) | 1 July – 1 September 2026 | 1 January – 2 February 2027 |
| Argentina (AFA) | 1 July – 1 September 2026 | 1 January – 2 February 2027 |
| Australia (FA) | 24 June – 15 September 2026 | 12 January – 8 February 2027 |
| Japan (JFA) | 29 June – 16 September 2026 | 1 February – 3 March 2027 |
| South Korea (KFA) | 1 January – 26 March 2026 | 20 June – 20 July 2026 |
| Generated season | 10 June – 1 September | 1 January – 2 February |

Brazil's and Argentina's windows are **calendar-year aware**: their leagues run
January/February–December, so a calendar-year window may open and close inside one
year rather than straddling the June boundary the split-year associations use. The
window engine reads the association's rule (`BRA`, `ARG`) rather than assuming
July–May ([DR-20261204-01](dr-20261204-01)). Norway, Sweden and South Korea are calendar-year aligned too:
each has two windows inside the same year — Norway's pre-season 30 January–31
March and mid-season 24 July–31 August, Sweden's 29 January–25 March and
7 July–31 August, South Korea's 1 January–26 March and
20 June–20 July — so their cells read the first and second window of the year
rather than a summer/winter split.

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
| U21 exemption | a player under 21 consumes no slot, counted at each submission and frozen until the next |
| Non-EU cap | La Liga 3, Serie A 2, Bundesliga 0; France 4 in Ligue 1 and 2 in Ligue 2; England none (a permit runs instead); Greece 8 in Super League 1 (at most 5 of them senior) and 5 in Super League 2; Czechia none on the list (at most 5 non-EU on the pitch in Chance Liga, Chance Národní Liga and the MOL Cup); Poland none on the list or on the pitch; Austria none (the standard EU/EEA 25-man list, no non-EU cap and no labour-permit floor); Denmark none (the standard EU/EEA 25-man list, no foreign or non-EU cap and no labour-permit floor); Switzerland none (the standard EU/EEA 25-man list, no non-EU cap and no labour-permit floor); Turkey caps every non-Turkish player as foreign: Super Lig 14 (at most 10 senior) with at least 14 Turkish, 1. Lig 8 (at most 6 senior) with at least 18 Turkish, and a 1. Lig limit of 6 foreigners on the pitch at once |
| Non-locally-trained cap | Norway at most 9 non-locally-trained players on a 25-man A-list |
| Homegrown matchday rule | Sweden: at least half the matchday squad homegrown (a strict majority when odd) and at most 9 non-homegrown named; the list itself is uncapped |
| Italy homegrown | 4 club-trained plus 4 association-trained (tunable; applies to `SA`, `SB`, `SC3` and `SD`) |

**Greece (EPO).** EU and EEA players are exempt. Greece is already on the EU
nationality list, and there is no labour-permit floor. Super League 1's list
holds at most 25 seniors (under-21 EU and Greek players do not take a senior
slot), at most 8 non-EU players, and at most 5 of those non-EU players may be
senior. A non-EU player is senior when he was born before 1 January of the
season's start year minus 23 (before 1 January 2003 in 2026/27). That leaves
three under-23 non-EU places inside the eight. Super League 2 holds at most 5
non-EU players, with no separate senior split. A matchday sheet in Super League
1, Super League 2, the Greek Football Cup or the Greek Super Cup — the starting
eleven plus the bench — holds at most 5 non-EU players. If enforcing that would
leave a side below seven fit players, the sheet limit gives way first. An
over-cap signing is not refused: the player lands unregistered with `non_eu_cap`
or `senior_non_eu_cap`. At window close the club sheds excess non-EU players and
keeps two goalkeepers and the domestic floors. Later seasons use the same
month-days and are labelled `generated`.

**Czechia (FAČR).** EU and EEA players are exempt. Czechia is already on the EU
nationality list, and there is no labour-permit floor. The domestic A-list is
the standard 25, with no extra non-EU cap on the list. A matchday in Chance
Liga, Chance Národní Liga or the MOL Cup may have at most 5 non-EU players on
the pitch at once. The limit is checked on the starting eleven and at every
live substitution (`C-LINEUP-13`); the named bench is not capped, and a non-EU
substitute may come on only when the on-pitch count stays within five. It gives
way only when enforcing it would leave fewer than seven selectable players, so
the seven-player floor never fires because of the cap. An injury-forced
replacement still obeys the cap: the club plays short
rather than fielding a sixth non-EU player, and the lineup cue names the reason.
Windows run 21 June–8 September and 15 January–15 February. Later seasons use
the same month-days and are labelled `generated`.

**Austria (ÖFB).** EU and EEA players are exempt. Austria is already on the EU
nationality list, and there is no labour-permit floor. The domestic A-list is
the standard 25, with no non-EU cap on the squad list or on the pitch. The
voluntary *Österreichertopf* — a TV-money bonus for clubs that field enough
Austrian-eligible players — is left out of v1. Windows run 23 June–3 September
and 3 January–8 February; later seasons use the same month-days (06-23 to 09-03
and 01-03 to 02-08) and are labelled `generated`.

**Denmark (DBU).** EU and EEA players are exempt. Denmark is already on the EU
nationality list, and there is no labour-permit floor. The domestic A-list is
the standard 25, with no foreign or non-EU cap on the squad list or on the
pitch. Windows run 15 June–2 September and 2 January–2 February; later seasons
use the same month-days (06-15 to 09-02 and 01-02 to 02-02) and are labelled
`generated`.

**Poland (PZPN).** EU and EEA players are exempt. Poland is already on the EU
nationality list, and there is no labour-permit floor. The domestic A-list is
the standard 25, with no hard foreign or non-EU cap on the squad list or on the
pitch. The *Młodzieżowiec* under-22 Polish-minutes scheme is left out of v1.
Windows run 1 July–9 September and 18 January–27 February; later seasons use
the same month-days and are labelled `generated`.

**Norway (NFF).** There is no non-EU cap and no labour-permit floor. The
domestic A-list is the standard 25 with **at most 9 non-locally-trained
players**, so at least 16 places are Norwegian or association-trained (or
Norwegian club-trained). Any player trained abroad counts toward the 9,
including EU and EEA nationals. Under-21 Norwegian-trained players stay
slot-exempt above 25. An over-cap signing is not refused: the player lands
unregistered with `non_local_cap`. At window close the club sheds excess
non-locally-trained players while keeping two goalkeepers and the local floors.
Windows run 30 January–31 March and 24 July–31 August; later seasons use the
same month-days and are labelled `generated`. PostNord-ligaen is cup stubs only,
so a bottom-two finish reads `RELEGATED` with nowhere to go.

**Sweden (SvFF).** EU and EEA players are exempt. Sweden is already on the EU
nationality list, and there is no labour-permit floor. The domestic A-list is
the standard 25, with no foreign or non-EU cap on the list. The SvFF
*hemmafostrade* rule applies to the matchday squad instead (§Swedish homegrown
matchday rule). Windows run 29 January–25 March and 7 July–31 August, both
inside one calendar year; later years use the same month-days (01-29 to 03-25
and 07-07 to 08-31) and are labelled `generated`. Ettan is cup stubs only, so a
Superettan bottom-two finish reads `RELEGATED` with nowhere to go
([DR-20261223-03](dr-20261223-03)).

**Turkey (TFF).** Any non-Turkish nationality is foreign — EU and EEA players
are not exempt — and there is no labour-permit floor. The domestic A-list holds
at most 28 slot-counted players. The Super Lig list holds at most 14 foreigners,
at most 10 senior foreigners and at least 14 Turkish players; the 1. Lig list
holds at most 8 foreigners, at most 6 senior foreigners and at least 18 Turkish
players. Under-21 players take no slot of any nationality (the 28 ceiling counts
players 21+), while under-21 foreigners stay in the 14 / 8 foreign totals. A
foreign player is senior when born before 1 January of the season's start year
minus 23 (before 1 January 2003 in 2026/27), leaving four younger foreign places
in the Super Lig and two in 1. Lig. An over-cap signing is not refused: the
player lands unregistered with `foreign_cap` or `senior_foreign_cap`. At window
close the club sheds excess foreigners under both the total and senior foreign
caps while keeping two goalkeepers and the Turkish floors. 1. Lig league play
enforces at most 6 foreigners on the pitch at once, checked on the starting
eleven and at every live substitution; the Super Lig has no on-pitch cap. The
cap relaxes only when enforcing it would leave fewer than seven selectable
players, and only by the smallest amount needed. In Season 1
(`season_index == 0`) the Türkiye Kupası applies the six-foreigner cap to 1. Lig
clubs only and lets contracted seniors who are domestic-unlisted or over the
foreign or senior-foreign cap play while pending and other ineligible rows, and
cup-tied players, stay barred. From
Season 2 each club reads its own tier's A-list in the cup and the cap does not
apply. Windows run 30 June–12 September and 2 January–6 February; later seasons
use the same month-days and are labelled `generated`.

- **Academy players sit outside every list.** A `roster = 'academy'` youth holds
  no `player_registration` row, so he is never in the 25, the U21 count or a
  UEFA list until promoted; promotion writes a domestic (and UEFA) registration
  and registers him as U21-exempt when under 21
  ([Player development](player-development), [DR-20261208-07](dr-20261208-07)).
- **Homegrown:** a seeded player counts as club-trained at his seed club; no
  career history is invented to manufacture a quota.
- **The exemption freezes at submission.** The under-21 slot count is read when
  a list is submitted — at season boot, at each rollover, and whenever a club
  submits in a window — and frozen until the next submission. A player who turns
  21 mid-season keeps his free slot until the window closes; at that submission
  he takes a slot. Re-counting on a birthday would strip a free slot mid-season,
  which is why the count is frozen instead
  ([DR-20261129-02](dr-20261129-02)).
- **The ceiling limits registration, not signings.** A full list never refuses
  a transfer or a loan-in. A club may hold more contracted seniors than its
  ceiling; the new man is written unregistered with the blocking reason until a
  slot frees, and only the real acquisition rules — the non-EU cap and arrears —
  still refuse a deal ([DR-20261130-04](dr-20261130-04)).
- **`provisional` is the over-quota list state, and it has one meaning.** A list
  is `provisional` when its frozen slot count is over the ceiling. A list inside
  the ceiling that breaks a floor reads `SHORT` with the quota named — the real
  game's shorter list. Neither blocks play; both block a new registration with the
  blocking code.
- **Every club repairs itself at each submission, with three tools.** In order of
  preference: leave the player off the list (free and reversible), sell him (a
  shed-eligible player is marked available and any acceptable bid is taken), or
  release him (last resort — the club pays off the rest of his contract, he
  becomes a free agent, and the wage and slot go at once). Release needs the
  payoff to fit the club's cash and headroom, keeps a playable squad and the
  keeper floor, and its wage saving must beat the payoff.
- **The shed order never makes a list worse.** Lowest overall first, then oldest,
  then highest wage, among players whose removal does not break a quota the club
  meets and never below two listed keepers. A club that cannot shed legally stays
  `provisional`, names the blocking quota on its page, and still plays.
- **`unlisted` lasts one submission, not a career.** At each submission a player
  left off is listed again when the list has room and the floors still hold,
  highest overall first. He stays employed, under contract and in the squad, is
  unselectable for that competition alone, and still plays any other he is
  registered for.
- **The player's door follows the same rules.** `UNLIST` and `RELEASE` sit on
  every provisional or short list block — the domestic one and each UEFA one —
  and act on that list only; an illegal unlist is refused and names a safe
  alternative.
- **Season one is provisional.** Every contracted player is auto-registered, and
  a club whose squad breaches a quota reads `SHORT`. Neither state blocks play —
  the alternative was a save where most clubs were illegal on day one.
- **Lists freeze at window close.** A registration outside a window is refused.
- **A UEFA list is this list.** The Champions League, Europa League and
  Conference League carry the same 25 slots under their own `competition_id`,
  with four association-trained places and **no non-EU cap** — the cap is an
  association rule and stays on the domestic list. Association-trained means the
  player's association matches the club's; no career history is invented to
  manufacture the quota. A stub entrant has no squad to publish, so its playable
  eleven is registered automatically, and **force never skips a list or a
  permit** ([UEFA club competitions](uefa)).

- **A UEFA List A reopens after the league phase.** Once a club's last
  league-phase fixture in that competition has settled, its List A takes a
  **subsequent** registration until 23:59 on **4 February** of the season year
  (4 February 2027 in season one; the same calendar day in each generated
  season). It admits up to **three new names per competition**, still at the 25
  ceiling, still with the four association-trained places; adding past 25 needs
  the ordinary unlist repair. The door is a **list act, not a transfer window**
  — a fee move still needs an open buying-association window, but once the man is
  signed the subsequent door can put him on List A even after that window has
  shut. **Force never skips** the three-name cap or the 25 ceiling: an over-cap
  or over-ceiling signing still signs and reads `ineligible`. A club page shows
  `SUBSEQUENT · OPENS 4/FEB · 0 / 3 USED` while the door is open and
  `LIST FROZEN · CLOSED 4/FEB/2027` after it shuts
  ([DR-20261130-07](dr-20261130-07)).

- **A CONMEBOL list is the same list, in its own pool.** The Copa Libertadores and
  Copa Sudamericana carry the same **25 slots** under their own `competition_id`,
  with **no association-trained floor and no non-EU cap**, and a **subsequent
  registration of up to three names before the Round of 16** — the Libertadores
  List A rule, mirroring UEFA ([CONMEBOL club competitions](conmebol)). A stub
  entrant's playable eleven is registered automatically, and force never skips a
  list.

### Australian squad list, visa and salary-cap rules (`ALM`)

A-League Men clubs run a distinct registration regime with no European homegrown
floor, no labour permit floor, and no U21 overflow above 23 (academy players
stay outside `player_registration`) ([DR-20261222-03](dr-20261222-03)):

| Rule | Limit |
|------|-------|
| Senior roster | **18–23** registered players (`list_full` >23; `SHORT` with `roster_min` <18) |
| Goalkeepers | **≥2** registered goalkeepers (`keeper_min`) |
| Foreign ("visa") players | **≤5** registered foreign players (`visa_cap`), of whom **≤2** under age 20 at submission (`visa_u20_cap`, frozen at submission) |
| Salary cap | **A$3.0m (`£1,500,000`)** hard cap + **1 marquee player** outside the cap (no other concessions) |

- **Per-club-country foreign definition:**
  - **Australian clubs:** foreign = nationality association ≠ `AUS` (**New Zealanders count as foreign**).
  - **New Zealand clubs (Wellington Phoenix, Auckland FC):** foreign = nationality association ∉ `{AUS, NZL}` (both Australians and New Zealanders are local).
- **Registration-layer cap & marquee:** The A$3.0m hard cap is enforced at the
  registration layer rather than refusing a transfer deal: an over-cap signing
  signs under contract and lands **unregistered** (`ineligible`, reason
  `salary_cap`). The **highest-paid registered player** (tie: highest OVR,
  lowest `player_id`) is automatically designated as the 1 marquee outside the
  cap; god may override via a confirm-once `SET MARQUEE` door on any registered
  player (reverts to auto if that player leaves or is unlisted).
- **Auto-repair priority at window close / submission:**
  1. Cure `visa_u20_cap` (shed U20 foreign: lowest OVR → oldest → highest wage)
  2. Cure `visa_cap` (shed foreign: lowest OVR → oldest → highest wage)
  3. Cure `salary_cap` (shed non-marquee registered players: **highest annual wage first, then lowest OVR**)
  4. Cure `list_full` (>23: lowest OVR → oldest → highest wage)
  Never sheds below ≥2 GK or ≥11 playable; avoids shedding below 18 unless
  required by a hard visa/salary cap. Unlisted players relist highest OVR first
  at the next submission when caps admit them.
- **Persistent breach sanction:** Any club still `provisional` over `salary_cap`
  at season settle books a **−6 pt** next-season points penalty (reusing the FFP
  penalty flow and `CLEAR PENDING` god door).

### Japanese foreign-player rules (`J1L`, `J2L`)

Japan caps foreign players **on the matchday squad, not on the list**
([DR-20261222-07](dr-20261222-07)):

| Rule | Limit |
|------|-------|
| Foreign players on the list | **unlimited** (no non-EU cap, no labour-permit floor) |
| Foreign players in a J1 League matchday squad | **at most 5** |
| Foreign players in a J2 League matchday squad | **at most 4** |
| J.League Partner Nations | Thailand (`THA`), Vietnam (`VIE`), Myanmar (`MYA`), Cambodia (`CAM`), Singapore (`SIN`), Indonesia (`IDN`), Malaysia (`MAS`) and Qatar (`QAT`) — **not counted as foreign** |

- **Who is foreign.** A player is foreign at a Japanese club when his
  nationality is not Japanese and not one of the eight Partner Nations.
- **The matchday squad** is the starting eleven plus the named bench. The cap
  is checked when the squad is picked, so a substitute is already inside it.
  If keeping the cap would leave a club with fewer than seven fit players, the
  cap gives way by the smallest amount needed.
- **Cups.** The Emperor's Cup and the Levain Cup are **uncapped**: the matchday
  foreign cap applies to J1 League and J2 League matches only. Stubs field a
  synthesised eleven and have no cap.
- **No list repair for foreigners.** Because the list is not capped, a foreign
  signing is never left unregistered for being foreign; the domestic list is
  otherwise the standard 25 with the under-21 exemption, and there is no
  homegrown floor in v1.
- **Windows** run 29 June – 16 September and 1 February – 3 March; later
  seasons use the same month-days and are labelled `generated`. Free agents may
  join at any time.

### Swedish homegrown matchday rule (`ASV`, `SUP`, `SVC`)

Sweden caps **non-homegrown players on the matchday squad, not on the list**
([DR-20261223-03](dr-20261223-03)):

| Rule | Limit |
|------|-------|
| Foreign or non-EU players on the list | **unlimited** (standard EU/EEA 25, no labour-permit floor) |
| Homegrown share of the matchday squad | **at least half**; a **strict majority** when the squad is odd |
| Non-homegrown players named on the matchday squad | **at most 9** (11 starters + up to 9 substitutes = 20) |

- **Who is homegrown (*hemmafostrad*).** A player who is association-trained
  for Sweden or club-trained at his Swedish club, read the same way the other
  quotas read them; no career history is invented to manufacture the count.
- **The matchday squad** is the starting eleven plus the named bench (9 in
  `ASV` and `SUP`). Both limits are checked when the squad is picked, so a
  substitute is already inside them, and the AI picks a compliant squad. With a
  full 20, the 9-player cap binds first; with a short squad the half rule can
  bind first (18 named → at most 9 non-homegrown, 17 → at most 8).
- **Gives way last.** If keeping the rule would leave a club with fewer than
  seven fit players, it gives way by the smallest amount needed, and the lineup
  cue names the reason.
- **Where it applies.** Allsvenskan and Superettan matches, and Svenska Cupen
  matches for Swedish league clubs. Stubs field a synthesised eleven with no
  rule. UEFA matches use the UEFA list rules.
- **No list repair.** Because the list is not capped by this rule, a signing is
  never left unregistered for being non-homegrown.

### South Korean foreign-player rules (`KL1`, `KL2`)

South Korea follows the 2026 K League rules: foreign players are capped **on
the matchday squad, not on the list**, and goalkeepers may be foreign
([DR-20261222-08](dr-20261222-08)):

| Rule | Limit |
|------|-------|
| Foreign players on the list | **unlimited** (no non-EU cap, no labour-permit floor, no Asian or ASEAN slot) |
| Foreign goalkeepers | **allowed**, like any other position |
| Foreign players in a K League 1 matchday squad | **at most 5** |
| Foreign players in a K League 2 matchday squad | **at most 4** |
| Cross-tier play-offs (K League 1 v K League 2) | **at most 4 for both clubs** (K League 2 rules apply) |

- **Who is foreign.** A player is foreign at a Korean club when his nationality
  is not Korean. There are no partner-nation exemptions.
- **The matchday squad** is the starting eleven plus the named bench. The cap
  is checked when the squad is picked, so a substitute is already inside it.
  If keeping the cap would leave a club with fewer than seven fit players, the
  cap gives way by the smallest amount needed.
- **The Korea Cup.** Each club keeps its own league's cap (5 for a K League 1
  club, 4 for a K League 2 club). Stubs field a synthesised eleven and have no
  cap.
- **No list repair for foreigners.** Because the list is not capped, a foreign
  signing is never left unregistered for being foreign; the domestic list is
  otherwise the standard 25 with the under-21 exemption, and there is no
  homegrown floor in v1.
- **Windows** run 1 January – 26 March and 20 June – 20 July, both inside the
  same calendar year; later years use the same month-days and are labelled
  `generated`. Free agents may join at any time.

### South American foreign-player rules (`CPA`, `CPB`, `URU1`, `URU2`, `ECU1`, `ECU2`, `CHI1`, `CHI2`)

Colombia, Uruguay, Ecuador and Chile cap foreign players **on the matchday
squad, not on the list** ([DR-20261222-05](dr-20261222-05)):

| Rule | Limit |
|------|-------|
| Foreign players on the list | **unlimited** (no non-EU cap) |
| Foreign players in a Colombia matchday squad | **at most 4** (`CPA`, `CPB`, `CCO`) |
| Foreign players in a Uruguay, Ecuador or Chile matchday squad | **at most 6** (`URU1`, `URU2`, `CAU`, `ECU1`, `ECU2`, `CEC`, `CHI1`, `CHI2`, `CCH`) |
| Uruguay Mercosur exemption | Argentina, Brazil, Paraguay and Bolivia are **not counted as foreign** at Uruguayan clubs |

- **Who is foreign.** A player is foreign at a Colombian, Uruguayan, Ecuadorian
  or Chilean club when his nationality is not that club's association. Uruguay
  adds one exemption: the Mercosur group (`ARG`, `BRA`, `PAR`, `URU`, `BOL`)
  does not count as foreign, so a Colombian at a Uruguayan club is foreign while
  an Argentine is not. The other three associations have no treaty exemption.
- **The matchday squad** is the starting eleven plus the named bench. The cap
  is checked when the squad is picked, so a substitute is already inside it.
  If keeping the cap would leave a club with fewer than seven fit players, the
  cap gives way by the smallest amount needed.
- **Cups.** A Colombian club keeps the 4-player cap in the Copa Colombia; a
  Uruguayan, Ecuadorian or Chilean club keeps the 6-player cap in its domestic
  cup (Copa AUF Uruguay, Copa Ecuador or Copa Chile).
- **No list repair for foreigners.** Because the list is not capped, a foreign
  signing is never left unregistered for being foreign.

## Two layers: the list and the permit

| Layer | What it checks | On failure |
|-------|----------------|------------|
| Labour (permit) | a non-EU player's overall rating against his association's floor | the player signs and reads `PERMIT · 68 / 72`; the deal is not voided |
| List (slot) | slots, homegrown, association-trained, non-EU cap, keeper floor | the signing stands; the player is written unregistered with `list_full`, `homegrown_min` or its siblings, until a slot frees |

- **The permit is the association's floor.** The permit is the association's
  published overall-rating floor from the same table — England 72 and the
  Netherlands 68 — and an association with no floor (Spain, Germany, Italy,
  France, Greece, Czechia, Austria, Denmark, Sweden, Switzerland, Poland, Turkey, Norway) runs no permit test. The bar
  is an **overall rating**, not a points check: a non-EU player at England whose
  rating is under 72 signs `ineligible`, one at or over it is registered. A
  matching association never fails.
- **The Dutch floor is a simplification.** The game enforces a **68 overall
  rating** floor for non-exempt players. The real KNVB uses a **minimum salary
  floor** (150% of the Eredivisie average wage for players aged 21+, 75% for
  18–20), not a rating bar; the game reads the rating because the seed carries
  no salary history.
- A **permit failure never voids a deal.** It signs the player and leaves him
  unselectable, which is the honest reading: he is employed and cannot play.
- **An ineligible signing keeps its place.** An `ineligible` registration keeps
  its row, its wage and one of the 25 places, and still counts toward homegrown,
  association-trained and non-EU tallies. The slot is not freed until season-end
  release.
- **A zero cap is a named bar.** A German club with no non-EU place refuses with
  `NO NON-EU PLACE` rather than the generic list refusal, and the page states in
  words what a cap of zero means.
- Selection filters on registration state. The strongest XI and the match engine
  ignore `pending`, `ineligible` and `unlisted` players.
- Registration rows are written by the deal engine with `kind` (permanent or
  loan) and no caps, so loans, clauses and later levels extend the row without
  rewriting the engine.

## Cup-tied

Cup-tied is live. It is a **selection filter**, not a registration state: the
rows stay as the deal engine writes them, and the strongest XI and the match
engine skip a barred player the way they skip `ineligible` and `unlisted`.

- **What counts.** Pitch entry in a played cup or UEFA fixture — starter or used
  substitute, AUTO or WATCH. An unused substitute and a friendly never count.
  League fixtures never cup-tie, and one domestic cup never bars another; a
  single-match supercup never cup-ties.
- **Domestic cups.** Up to two clubs in the same competition in a season; a third
  club is barred. Only one club may appear in any given round, so a former club's
  same-round appearance bars the new club in that round.
- **EFL Cup.** The two-club cap and one further bar: a player who appeared for a
  different club in the **semi-final stage** cannot appear for the new club in a
  remaining semi-final leg. He may still play the final while inside the cap.
- **UEFA.** Champions League, Europa League and Conference League share **one**
  pool. A player fielded for one club is barred from another in that pool, unless
  he was fielded only in qualifying or play-offs — then he is free from the
  league phase — or he is on that competition's List A after a **subsequent**
  registration; a mere signing after the league phase is not enough. He stays
  barred from any remaining league-phase fixture. An unused UEFA substitute does
  not count.
- **CONMEBOL.** The Copa Libertadores and Copa Sudamericana share **one** pool,
  separate from the UEFA pool: a player fielded for one club is barred from
  another in that pool for the season, unless he was fielded only in the
  Libertadores qualifying rounds — then he is free from the group stage — or he is
  on that competition's list after a subsequent registration. A player fielded in
  a CONMEBOL fixture is not barred from a UEFA one, and the reverse. A
  Libertadores-to-Sudamericana drop does not clear the tie, because the two sit in
  the same pool ([CONMEBOL club competitions](conmebol)).
- **Loans.** Appearances follow the club he played for. A loan that uses his first
  domestic-cup club leaves one domestic-cup club free; the UEFA pool rules apply
  on loan and on return.
- **Season.** The current season of that competition (or the UEFA or CONMEBOL
  pool) only. A new season clears the tie; it does not carry like a ban.
- **Where the player reads it.** Pre-match `OUT` names him
  `CUP-TIED · <competition>` (or `CUP-TIED · UEFA`); the deal inspector carries
  the informational reason `cup_tied` when a move would leave him unselectable
  and never refuses the deal. God force never clears the tie.

[DR-20261129-09](dr-20261129-09).

## What the player reads

A club's **SQUAD LIST** block shows the list state (`REGISTERED` or
`PROVISIONAL`), slots used out of 25, the homegrown count, each player's
registration state, and any permit flag. A player who signed under the bar reads
`PERMIT · 68 / 72` on that block and on his own page, never a bare `INELIGIBLE`.
The deal inspector warns **before** the deal with `SIGNS UNREGISTERED · PERMIT 68
/ 72`, so the cost of a bad signing is named up front. When the next submission
would take the list over the ceiling the block adds a projection line, for example
`NEXT LIST 1/9/2026 · 26 / 25 · 2 EXEMPT TURN 21`. A player left off the list
reads `UNLISTED` on that block and on his own page. A player on a provisional
club's page offers the `UNLIST` repair door. The deal inspector's validation
checklist names the list reason a move was refused; a permit is never a refusal.
A German club's registration block prints `NO NON-EU PLACE · A CAP OF ZERO`.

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
list states are `registered`, `provisional` (the squad breaks the slot cap, and
still plays), `ineligible` (a signing the list refused) and `unlisted` (a player
left off the list to repair the quota). A signing past a full list is refused
with `list_full`; a god **force** signs him anyway and leaves him `ineligible`,
so the deal completes but the eleven cannot pick him. Under-21 players take no
slot until the submission after their 21st birthday. A refused domestic
registration also refuses the club's UEFA rows, so the two lists cannot disagree
about the same signing.

## For agents

- Code: registration rows in the save, the list and permit validators in
  `scripts/sim/market/`, `StrongestXI` and the match-engine filter.
- UEFA list (part of L9): `SquadList` (`scripts/sim/market/squad_list.gd`) reads
  its parameters from `data/market_rules.json` §`list.uefa`, bootstraps the rows
  in `LeagueSeasonBoot`, is consulted by `MarketDealRules.list_check` and writes
  through `MarketDeals._write_registration`. The club page block is
  `WikiTeam.uefa_lists`.
- Quotas (#539): `MarketLists` (`scripts/sim/market/market_lists.gd`) owns
  `submit`/`submit_all` (the freeze), `repair` (the unlist shed) and
  `projection`; `MarketRegistration` owns the `unlisted` state, the provisional
  `state_of` and the selection filter. `SeasonRollover` and `LeagueSeasonBoot`
  run `submit_all`; `YouthIntake` signs past the ceiling. The club block is
  `WikiTeam.squad_list_block`; the repair door is `WikiPlayer.repair_block` and
  `WikiScreenInput._unlist`. Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- register --competition PL --inject list_full`
  ([DR-20261129-02](dr-20261129-02)).
- Windows (L4): `MarketWindows` (`scripts/data/market_windows.gd`) reads
  `data/market_windows.json`; `MarketTick.walk` ticks every calendar date.
  Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- windows --date 2026-09-02`.
- Domestic lists and permits (rest of L9): `MarketEligibility` owns the counts,
  `MarketRegistration` owns the rows, the season-one bootstrap and the window
  freeze; `MarketDealRules.list_check` asks it after the UEFA lists; a permit
  failure writes `ineligible`; `StrongestXI` drops him. The XI never fields an
  ineligible player with no exception ([Lineup constraints](lineup-constraints),
  `C-LINEUP-01`). The club page block is
  `WikiRegistration`/`WikiTeam`. Isolated run:
  `godot --headless --path . --script res://tools/market_sim.gd -- register --competition PL --inject homegrown_min`
  ([DR-20261128-42](dr-20261128-42)).
- The labour permit (#713): `MarketNationalities` (`scripts/data/market_nationalities.gd`)
  reads `data/nationalities.json` (the one table, name and code to one row, the
  `permit_min_ovr` floor, the Stateless row); `MarketEligibility.is_non_eu` and
  `is_association_trained` read it; `MarketRegistrationGate.permit` carries the
  bar (`ovr`, `floor`); `MarketDealCopy.permit`/`permit_preview` print it. Data
  generation cleans blanks via `python tools/pl_snapshot.py clean` then `build`;
  `verify` fails on a blank or unmapped nationality. Predicates `C-PERMIT-01`…`04`
  and the `permit` oracle scope ([Market constraints](Market-constraints),
  [DR-20261130-03](dr-20261130-03)).
- Rules landed by #439; code by #443 (L4), #447 (L8), #448 (L9), #454 (L17) and
  #539 (quotas).
