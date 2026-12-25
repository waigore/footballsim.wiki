# Season (god-mode league)

The whole-league game mode: a named save runs one season day by day, over one
competition or a whole linked pyramid on one shared calendar — and rolls on to
the next. The player is god-like — no club to manage. The market has its own
domains: [Transfers](transfers), [Finances](finances), [Multi-season](multi-season)
and [Registration and associations](registration). This page is the
mechanics source of truth; the screens live in
[UX — League season](ux/league-season) and the data model in
[DR-20261124-01](dr-20261124-01) and [DR-20261126-10](dr-20261126-10).

## Save vs game data

| Owner | Holds |
|-------|-------|
| Shipped game | `data/pl_seed.sqlite` — sixty-two leagues across twenty-seven nations (1,354 league clubs) in the seed (the English, Spanish, German, Italian, Dutch, French, Portuguese, Belgian, Scottish, Turkish, Greek, Czech, Austrian, Norwegian, Danish, Swedish and Swiss pyramids, the Brazilian, Argentine, Colombian, Uruguayan, Ecuadorian and Chilean pairs, Australia's A-League Men, Japan's J1 and J2 Leagues, and South Korea's K League 1 and 2), their cups and supercups with cup-pool stubs, the 2026-27 snapshot calendars and the 2026 South American ones. Turkey is the twelfth nation: Süper Lig, 1. Lig, the Türkiye Kupası and the January Süper Kupa ([DR-20261220-02](dr-20261220-02)). Greece is the thirteenth nation: Super League 1, Super League 2, the Greek Football Cup and the Greek Super Cup ([DR-20261217-03](dr-20261217-03)). Czechia is the fourteenth nation: Chance Liga, Chance Národní Liga and the MOL Cup, and no Super Cup ([DR-20261217-04](dr-20261217-04)). Austria is the fifteenth nation: the Austrian Bundesliga, 2. Liga and the ÖFB-Cup, with a full-points 6/6 split, a Conference League play-off and no Supercup ([DR-20261221-02](dr-20261221-02)). Poland is the sixteenth nation: Ekstraklasa, I liga, the Puchar Polski and the Superpuchar Polski ([DR-20261221-01](dr-20261221-01)). Norway is the seventeenth nation: Eliteserien, OBOS-ligaen and the NM Cupen, with the leagues on a calendar-year cycle ([DR-20261219-01](dr-20261219-01)). Colombia, Uruguay, Ecuador and Chile each add a calendar-year pair and a domestic cup, bringing playable South America to six nations ([DR-20261222-05](dr-20261222-05)). Denmark joins with the 3F Superliga, Betinia Liga and DBU Pokalen, with a full-points 6/6 split in both leagues, a dynamic European play-off and no Super Cup ([DR-20261223-01](dr-20261223-01)). Sweden joins with Allsvenskan and Superettan on an April–November calendar year, a two-stage play-off and the August–May Svenska Cupen, with no Super Cup ([DR-20261223-03](dr-20261223-03)). Italy runs a four-tier pyramid: Serie A, Serie B (20 each), Serie C (3×20, 38 matchdays) and Serie D (9×18, 34 matchdays, closed floor), with 262 Italian clubs, four Serie A U23 sides in Serie C and a live Coppa Italia preliminary pool ([DR-20261225-19](dr-20261225-19)). Scotland runs a four-tier pyramid: Scottish Premiership (12), Championship, League One and League Two (10 each), with the Championship floor open to League One and a four-club SPFL lower play-off ([DR-20261225-20](dr-20261225-20)). Switzerland joins with the 12-club Swiss Super League (`SSL`, 33+5 full-points split), the 10-club Swiss Challenge League (`SCL`, closed floor) and the 64-club Swiss Cup (`SC`), with a two-leg Barrage and FC Vaduz's cross-border rules ([DR-20261225-21](dr-20261225-21)) |
| Each named save (`user://saves/<slug>.sqlite`) | the seed's identity and rules only — `competition`, `club`, `competition_member`, `player`, non-snapshot `metadata` keys — plus the classified starting-prior tables (`club_zone`, `uefa_access_rank`, `conmebol_club_ranking`, `afc_club_order`, `uefa_club_prior`, `uefa_association_prior`, `uefa_rank_prior`, `promedio_prior`), `save_meta`, `save_competition`, `league_rules` (one row per active competition), and every simulated season table: `league_fixture`, `match_event`, `league_table`, `league_player_stat`, `league_absence`, `league_discipline`, `goal_highlight`, `league_interest`, `player_interest`, `player_interest_update`, `player_form` and the archive, contract, market, finance, job and development tables. Never `table_row`, `fixture`, `season_stat`, `career_stat`, `sim_player_stat`, `sim_club_stat`, nor `metadata` keys `snapshot_date`, `source`, `ratings_source` |

The shipped snapshot is a **reading**, not a finished season: its table is the
standings at its snapshot date (25 Nov 2026: eleven games in for the Premier
League, twelve or thirteen for La Liga) and its fixtures
carry the results already played. Season 1 `REAL FIXTURES` imports the pairings
and dates from the seed before the save is written and clears those results, so
a new save still starts at gameweek one; Season 2+ rollovers generate fresh
schedules from each division's live clubs. The club set follows the real league
— see [DR-20261124-05](dr-20261124-05).

`LeagueSaveIsolation` strips the six snapshot and unbound-sandbox tables and the
three provenance metadata keys on create and on the v26 → v27 migration, then
`VACUUM`s the file; v26 saves migrate on open, and older saves keep the
new-save message. A save is created from the seed's identity and rules only and
never reads the seed again after creation. Regulations are copied into the save
at creation, so a later seed refresh or rule change cannot rewrite a season in
progress. Single-match mode and the unbound encyclopedia keep using the cached
seed ([DR-20261224-04](dr-20261224-04)).

## Competitions

A save runs **one or more active competitions**. New League picks them per nation
by its **floor**: the lowest league simulated, which includes every league above
it. Picking `CHAMPIONSHIP · 2 LEAGUES` for England runs the Championship and the
Premier League; `NOT IN THIS SAVE` leaves the nation out. A player names no
competition directly — the floor's close-up is the set
([DR-20261203-10](dr-20261203-10)). The choice is stored in `save_competition`,
and every season table carries `competition_id`. Saved custom competitions join
the same choice: attached custom leagues extend their country's floor list,
replacement leagues tick onto their target tier, and standalone leagues, cups
and supercups sit in the wizard's `CUSTOM COMPETITIONS` section
([Custom competitions](Custom-Competitions#choosing-in-new-league)). A save may
also run its countries' domestic cups and supercups: they share the clock, the
fixture table and the ledger, and keep their own round and tie state
([Domestic cups and supercups](domestic-cups)). Every new and rolled season also opens with a save-wide [pre-season friendlies](friendlies) window before matchweek one.

| Rule | Behaviour |
|------|-----------|
| Shared clock | One `current_date` for the whole save; Continue settles every active league's fixtures due on it |
| Own calendar | Each competition keeps its own matchdays, dates and gameweek number from its own `league_rules` row |
| Own rules | Points, European places, relegation and season window are per competition; the English and Spanish leagues ship the 3/1 points and 4 / 1 / 1 Europe cut, with La Liga moving four rounds midweek rather than five. The German pair plays 34 matchdays over 18 clubs: the Bundesliga ships 4 / 1 / 1 with two direct relegation places, the 2. Bundesliga ships no European bands. The Italian pyramid plays 38 matchdays over 20 clubs at Serie A and Serie B, 38 matchdays over three 20-club Serie C groups, and 34 matchdays over nine 18-club Serie D groups: Serie A ships 4 / 1 / 1 with three direct relegation places, Serie B ships no European bands, three direct drops and a 16th–17th play-out, Serie C promotes each group winner plus a 12-club `serie_c_twelve` winner and sends nine down through three 20th-placed clubs and six play-outs, and Serie D promotes nine group winners with a closed floor ([DR-20261225-19](dr-20261225-19)). The Spanish pair plays 38 and 42 matchdays over 20 and 22 clubs: La Liga ships 4 / 1 / 1 and three direct drops, La Liga 2 ships no European bands, two automatic promotions, a four-club bracket and four direct drops. The Spanish pyramid adds Primera Federación (2×20, 38 matchdays) and Segunda Federación (5×18, 34 matchdays): no European bands, group-first standings, a cross-group promotion ladder and the RFEF floor |
| Own table and ledger | Standings, results, scorers and player lines are read per competition; nothing sums across leagues |
| Load | A save written before this feature opens as Premier League–active, its columns backfilled to `PL` |
| No silent default | A form with every nation off dims `CREATE SEASON` and says `Pick at least one nation to include.`; no save is created with a league the player did not choose |
| Second season | A save rolls on: the podium's **NEW SEASON** runs one ordered rollover ([Multi-season](multi-season)) |

Club ids are country-stable (`ENG-MUN1`, `WAL-CAR1`, `ITA-INT1`) and player ids are
UUIDs, both minted once and kept, so promotion and relegation never rewrite an
identity ([DR-20261128-16](dr-20261128-16)); fixture ids carry their competition
(`ll-espn-…`, `sb-espn-…`), so a refresh can never collide one across leagues. A cross-league
friendly in single-match mode has no league table; its sides keep their own
competition names in the caption and HUD.

Play writes every result to the open save as it happens, so the file *is* the
state: there is no pending buffer to lose. **Quick Save** stamps the save and
confirms the file is writable; **Save As** writes a copy under another name and
leaves play on the season's own file; **Load** closes the open save (returning the
connection to the cached seed) and every reading held in memory is cleared before
the chosen save is bound. See [DR-20261124-07](dr-20261124-07).

## Pre-season friendlies

Every league-season save opens with a **pre-season window** on the shared
calendar before the first competitive matchweek; the full rules live in
[Friendlies (pre-season)](friendlies).

- **Clock opens on the first friendly date.** New and rolled seasons start on the
  earliest friendly fixture. If an existing cup tie falls earlier than the
  default two-week block, the window reaches back to include it.
- **One save-wide window.** Every active league shares the same window. Domestic
  supercups install first and keep their reserved dates; friendly mint yields to
  supercup dates and matchweek one.
- **3–5 ties per active-floor club, targeting 4.** Friendly cup games count
  toward the band; one-off friendlies fill the rest at neutral venues, preferring
  cross-nation opponents, then cross-league same nation, then same league.
- **Cups.** At least one hosted cup per active top-flight nation (host stadium,
  champion or number-one seed, hosted style fixed per nation per seed) plus
  exactly three tour cups: Audi Cup knockout, classic Emirates Cup mini-table,
  and International Champions Cup tour table.
- **Non-effects.** No league points, cup-tied appearances, season stats ledger
  rows, cards or suspensions; a red card is wiped and suspensions are not served.
  Injuries stay body-scoped and may carry; stamina drains as in any match; soft
  form is none for v1. No podium honours, prizes, arrange/cancel verbs or amateur
  warm-ups.
- **View and Watch only.** Calendar marks friendlies `FRIENDLY` / cup names and
  carries a `FRIENDLY` filter chip; billing names the friendly or cup round,
  never a league matchday; Watch and Teams of Interest follow the same rules as
  other ties.
- **Advance to date.** It may not skip the pre-season window when a Teams of
  Interest club is involved in a friendly: the run stops on that friendly date.
  Otherwise skipping the window is allowed.

The named invariants are [Friendlies constraints](Friendlies-constraints)
(`C-FRIEND-01..08`), and the accepted record is
[DR-20261215-07](dr-20261215-07).

## Season clock

- The clock opens on the first [pre-season friendly](friendlies) date for a new
  or rolled season; existing saves already past matchweek one keep an empty
  pre-season.
- A Continue plays the fixtures due on the current date in **every active
  competition**. If that date still holds a **Watch**, Continue then hands the
  viewer the next one; once no watch is left the clock moves on.
- Leaving a season Watch briefing with `SKIP` or `BACK` always lands on
  **Today's Fixtures** for the current date whichever league sheet opened the
  briefing: `SKIP` settles only that fixture through AUTO and clears the pending
  watch, while `BACK` keeps its `WATCH`. The landing clears stale report/roundup
  state, report filters and league page history so `BACK` is disabled at the hub
  root, and keeps same-day Today's Fixtures filters (resetting them to `ALL` with
  `FOLLOWED` off when the clock date moves) ([DR-20261225-16](dr-20261225-16)).
- No club plays two fixtures on one date. A cup, UEFA or one-off fixture keeps
  its fixed date; a league fixture on that date is **postponed** to the first
  free midweek in its own league's window, then to any free date. It moves
  forward only, never past the league's final matchday, and keeps its matchday
  label ([DR-20261203-03](dr-20261203-03)).
- **Day by day, always.** Each Continue moves the clock exactly one calendar
  day; matches are played as their date arrives, and a day with no fixtures is
  still a day the player continues past.
- **Advance to date.** On the calendar, selecting a day strictly after the
  current one shows `ADVANCE TO DATE` in the header. It settles and ticks every
  day before that date, lands the clock on it and leaves that day's fixtures
  unplayed — the target is exclusive. Watched and followed-club games on the way
  are force-Auto and the run raises no roundup. The Watch promises below are
  excepted for this run only.
- **Live progress.** While the run works the header primary reads `STOP · <N>`,
  where `<N>` is the days still to the target, and the calendar line reads
  `<CURRENT_DATE> · <N> LEFT` (for example `12/MAY/2026 · 95 LEFT`). Both count
  down as the clock moves, refreshing at most every 250 ms. The top-left `BACK`
  door stays dimmed and locked ([DR-20261206-01](dr-20261206-01)).
- **Stopping.** Desktop clicks `STOP · <N>` or presses `Esc` (`Backspace` does
  not stop); touch taps the door, and the phone's Back key/swipe stays quiet, so
  an accidental swipe cannot abort a long jump. On press the door flips to
  dimmed `… STOPPING` and the line reads `STOPPING AFTER <CURRENT_DATE>`. Every
  other door, key and scroll stays locked.
- **Clean day boundaries.** A stop before a day begins lands on the current clock
  date with no extra fixture played; a stop while a day's fixtures are settling
  finishes that day (its fixtures, deferred clashes and clock move) and lands on
  the next date, leaving that day's fixtures untouched — no day is ever half
  played. Stopping lands on the Calendar at the settled date with rebuilt grid
  counts, that day selected and unplayed, and the line `STOPPED AT <date>`. An
  uncancelled run keeps `ADVANCED TO <target>`, and a day that drains the season
  still opens the podium. `CREATE SEASON`, `CONTINUE` and `BACK` stay
  non-cancellable.
- A fixture marked **Watch** holds the clock on its date until the match engine
  returns a result; it cannot be skipped or double-counted.
- That result lands with the clock still on its own date: the broadcast keeps its
  FULL TIME card until the player taps it away, then the hub lists the whole day,
  played rows reading `FT` and the score. The next Continue moves the clock on
  (see [DR-20261125-03](dr-20261125-03)).
- Leaving a watched match before full time does not cancel it: the engine plays
  the rest out at its fastest and the result is saved as if full time had been
  reached. Until it lands, the hub says it is finishing the match.
- A season ends when no competition in its **cycle** has a fixture pending: the
  clock stops on that cycle's podium, which reads one section per league.

### Season Start and the shared clock

Europe and South America begin in different months — Europe in July/August,
South America in January — so a save chooses where its clock **starts**. This is
one setting, `season_start_epoch` on the save, with two values:

| Start | First season opens |
|-------|--------------------|
| `EUROPE · JUL 2026` | each European league's first full season in July/August 2026 |
| `SOUTH AMERICA · JAN 2026` | the South American leagues' 2026 season in January 2026 |

- **The clock only moves forward.** Whatever the start, no competition is ever
  rewound to a date behind the chosen epoch. A South American league under a
  European start simply opens its next full season at or after July 2026 — its
  2027 season, if its 2026 season would have begun before the epoch.
- **The default is the continent with more leagues.** Count the active **domestic
  league tiers** per continent. Strictly more South American tiers → the South
  American start; strictly more European tiers, **or a tie** → the European start.
  A single-continent save therefore defaults to its own continent.
- **The player may always override.** The Season Start is a wizard control, live
  even in a single-continent save; choosing the other continent's start shows a
  one-line kickoff note naming the season that continent will actually open
  (`SOUTH AMERICA KICKS OFF JAN 2027`). The choice is persisted with the save.
- **The default is proved.** `C-SETUP-04` in
  [League setup constraints](League-setup-constraints): the default equals
  `south_america` **iff** active South American tiers strictly outnumber active
  European tiers, and an explicit override is always honoured.

### Calendar-year leagues (Norway)

Eliteserien and OBOS-ligaen play a **March–November calendar year** and roll
over in **December**. The NM Cupen keeps the standard August–May European
calendar, and so do the other European leagues. One monotonic clock therefore
carries two cycles, and each cycle settles and rolls only its own competitions
and clubs: the December rollover never touches an August–May season in
progress. A league-only Norway save runs one cycle; a Norway save that includes
the NM Cupen runs two, because the cup stays on the August–May cycle
([Multi-season](multi-season), [DR-20261219-01](dr-20261219-01),
[DR-20261204-01](dr-20261204-01)).

- **The season label is the year.** The calendar-year pair reads `2026`, then
  `2027`; its archive rows carry the year, so a later lookup cannot confuse a
  November table with an August–May one.
- **The clock only moves forward.** The same Season Start rule applies: a
  calendar-year league opens its next full calendar year at or after the
  chosen epoch rather than being rewound behind it.
- **The June European handoff is cross-cycle.** When the European cycle rolls
  in June, Norway's five places read the most recently completed Eliteserien
  archive table and the NM Cupen winner crowned the previous May. The
  projection on the Rules & qualification screen performs the same lookup, so
  `C-UEFA-10` holds club for club.
- **A cup tie is fixed.** The NM Cupen runs on its own August–May dates; a
  league fixture due on a cup date is the one postponed, exactly as any other
  cup night.
- **A finishing cycle is its own end of season.** The clock does not wait for
  the August–May competitions: when the calendar-year pair has no fixture
  pending, that cycle presents its own podium and its NEW SEASON door rolls only
  Eliteserien and OBOS-ligaen ([Multi-season](multi-season)).

### Swedish calendar-year cycle (Sweden)

Allsvenskan (`ASV`) and Superettan (`SUP`) play an **April–November calendar
year** on their own cycle (`sweden`, labelled `2026` → `2027`), while Svenska
Cupen (`SVC`) keeps the August–May European calendar
([DR-20261223-03](dr-20261223-03)). Sweden and Norway share **one
calendar-year path**: the cycle key and the season label are looked up per
nation, not from Norway-only constants, so a later calendar-year nation adds a
row rather than a special case. Each nation still keeps its own cycle and its
own December rollover.

- **Same rules as Norway.** The season label is the year, the clock only moves
  forward, a cup tie keeps its date and the league fixture yields, and a
  finishing cycle presents its own podium (§Calendar-year leagues (Norway)).
- **December rollover.** Once matchday 30 and the November play-off settle, the
  cycle presents `SWEDEN SEASON COMPLETE`, and its NEW SEASON door rolls only
  `ASV`, `SUP` and their 32 clubs. It never touches an August–May season in
  progress (Svenska Cupen included), Norway's cycle, or the South American and
  Asian cycles, and none of those rollovers touches Sweden (`C-ROLL-01`,
  `C-ROLL-02`).
- **June European handoff.** When the August–May cycle rolls in June, Sweden's
  four places read the most recently completed `ASV` archive table and the
  Svenska Cupen winner crowned the previous May; the Rules & qualification
  projection performs the same lookup, so `C-UEFA-10` holds club for club. With
  no completed `ASV` season archived yet, Sweden's places carry over last
  season's entrants ([UEFA club competitions](uefa)).

### Australian cycle (Australia)

A-League Men (`ALM`) and the Australia Cup (`AUC`) run on their own independent
**July–June** split-year cycle (`AUSTRALIA`, labelled `2026/27` → `2027/28`),
separate from both Europe and South America ([DR-20261222-03](dr-20261222-03)):

- **Calendar:** Australia Cup opens in mid-July (R32 22 July) and finishes on
  10 October; A-League Men regular season runs 16 October to late April; the
  live top-six Finals Series runs across May to the Grand Final on 5–6 June.
- **Season Start:** Australia groups with the `JUL 2026` epoch so Season 1 opens
  immediately before the Australia Cup R32 (22 July 2026) and A-League Men
  (16 October 2026). Under a `JAN 2026` start, Australia kicks off forward in
  July 2026 (or October 2026 if cups are off) with a one-line kickoff note
  (`AUSTRALIA KICKS OFF JUL 2026`).
- **Mid-June rollover:** Rollover fires right after the early-June Grand Final
  settles (before the 24 June transfer window), presenting `AUSTRALIA SEASON
  COMPLETE` and rolling strictly `ALM`, `AUC` and the 12 `ALM` clubs without
  mutating European or South American competitions.

### Japan on the August–May cycle

J1 League (`J1L`), J2 League (`J2L`), the Emperor's Cup (`EMPC`) and the Levain
Cup (`LEVC`) do not get a cycle of their own: they run on the same
**August–May** cycle as Europe and roll over with it in June
([DR-20261222-07](dr-20261222-07)).

- **Season Start:** Japan groups with the `JUL 2026` epoch and counts with the
  European tiers for the default start. Under a `JAN 2026` start Japan kicks
  off forward in August 2026.
- **Winter break:** no J1 or J2 matchday and no Emperor's Cup or Levain Cup
  tie falls inside the break. Season one: J1 plays until 19 December 2026 and
  restarts on 13 February 2027; J2 plays until 13 December 2026 and restarts on
  20 February 2027. The Emperor's Cup final is in early December, before the
  break. Later seasons keep the same month-days.
- **Late finish:** J1's last matchday is 6 June 2027 and the J2 play-off final
  is 5 June 2027, so Japan's season ends with the June rollover, not before it.

### Korean calendar-year cycle (South Korea)

K League 1 (`KL1`), K League 2 (`KL2`) and the Korea Cup (`KORC`) run on their
own **calendar-year** cycle (`KOREA`, labelled `2026` → `2027`), separate from
the August–May, Australian and Norwegian cycles
([DR-20261222-08](dr-20261222-08)).

- **Calendar:** league matchdays run from late February or early March to late
  November (season one: 28 February to 22 November 2026). The K League 1
  split comes after matchday 33 in October. The Korea Cup runs March to
  November inside the same year. The K League 2 play-off ladder is played on
  25 and 28 November and the two cross-tier play-offs on 2 and 5 December.
  Later seasons keep the same month-days.
- **Season Start:** South Korea groups with the `JAN 2026` epoch and counts
  with the calendar-year (South American) side for the default start, so a
  Korea-only save opens the 2026 season. Under a `JUL 2026` start Korea kicks
  off forward with a one-line note (`SOUTH KOREA KICKS OFF MAR 2027`).
- **December rollover:** once the last cross-tier play-off settles, the cycle
  presents `SOUTH KOREA SEASON COMPLETE` and its NEW SEASON door rolls only
  `KL1`, `KL2`, `KORC` and their 26 clubs. It never touches an August–May,
  Australian or Norwegian season in progress, and none of those rollovers
  touches it.

### AFC competitions across the Asia-Oceania cycles

ACL Elite (`ACLE`) and ACL Two (`ACL2`) run August to May on the August–May
cycle and roll over with it in June; on a save with no other August–May
competition they form that cycle alone
([AFC Continental Competitions](afc), [DR-20261223-02](dr-20261223-02)).

- **The AFC draw (1 August)** builds the new field from each association's most
  recently archived season: Japan (rolled in June) and Australia (rolled on
  15 June) feed the **upcoming** autumn; South Korea (rolled the previous
  December) feeds the **following** autumn relative to its own season.
- Season one plays the frozen real 2026/27 field from 11 August 2026 under
  either Season Start epoch.
- A Korean, Japanese or Australian rollover in the middle of an AFC campaign
  never removes a club's AFC entry; it plays on until its AFC season ends.

## Teams of Interest

A save keeps a **shortlist of followed clubs** (`league_interest`, a set of club
ids; a save written before the feature opens with an empty one). Interest is one
list for the whole save: it spans every active league, every domestic cup and
supercup, and every UEFA club competition, with one set of rules:

| Case | Behaviour |
|------|-----------|
| Mark a club | Every unplayed fixture involving it defaults to **Watch** — league, cup, supercup, friendly or UEFA — and its preference row starts on Watch |
| Unmark a club | Its unplayed fixtures go back to **Auto** and its preference row is removed, unless the other side is still followed |
| Either side followed | The fixture is **Watch** if either side prefers Watch; Auto only when both prefer Auto |
| Player chooses Auto on one fixture | The tie keeps an explicit `auto` marker and stays Auto through every re-sync, whatever the club preference |
| Player chooses Watch on one fixture | The tie keeps an explicit `watch` marker and stays Watch; the club preference does not change |
| Watch all for a club | The club preference returns to Watch and every one of its unplayed ties is re-armed on Watch, with the per-fixture markers cleared |
| Auto for a club | The club preference becomes Auto and its unplayed ties are released, with the per-fixture markers cleared |
| Any sync (mark, unmark, load, new season) | A re-sync writes the followed default only to ties with no explicit choice; explicit Watch and Auto both survive |
| A new cup or UEFA draw | The round's ties install and interest re-syncs in that same step, so a followed club's new tie takes its default before Continue can auto-sim it |
| Played fixture | Untouched: a result in the ledger is never re-flagged, whichever side of the toggle it settled on |

- Interest never changes the outcome model, the RNG or the match engine; it only
  decides which fixtures the clock holds for the viewer. A followed fixture the
  clock reaches is handed to the [match engine](match) exactly as a watched one;
  an opted-out followed tie is auto-simmed exactly as any other Auto tie.
- The preference lives in `league_watch_pref` beside the shortlist; the
  per-fixture marker lives on `league_fixture` as `watch_choice`
  (`unset`, `watch` or `auto`). A missing preference row means Watch, which is
  how existing saves migrate.
- On the hub the chip reads `WATCH` or `AUTO` and is always the switch; the
  followed club's name stays **gold** where the season lists clubs — the hub's
  fixture rows and both table readings, whichever league they belong to. Turning
  Watch off on a followed tie raises the `STOP WATCHING?` confirm
  ([DR-20261224-05](dr-20261224-05)) with `THIS MATCH ONLY` (ticked by default)
  and `ALL FOR <ABBR>` for each followed side (home then away), plus `CONFIRM`
  and `CANCEL`. When both sides are followed and only one side is ticked, the
  body warns `<HOME_ABBR> v <AWAY_ABBR> — <OTHER_ABBR> still prefers Watch, so
  this match stays Watch.` because the watch-wins rule above keeps the fixture on
  Watch until the other side also prefers Auto. Turning Watch on for one fixture
  leaves the club preference as it was.
- The Teams of Interest sheet carries a per-club `WATCH ALL` control beside
  `ALERTS` and `REMOVE`; it restores the club preference to Watch and re-arms
  every unplayed tie.
- The cup hubs, the cup bracket, the Europe hub, the Europe bracket and Today's
  Fixtures mark a followed tie with the gold name and `FOLLOWED` plate; the
  league hub's chip is the only watch switch.
- A club is marked on its team page — the header carries `FOLLOW` while a season
  is open, `FOLLOWING` once the club is on the shortlist — or from any club name
  the season prints: holding the name raises the same door
  ([DR-20261125-12](dr-20261125-12)). The door is absent with no save loaded,
  because the shortlist belongs to a save.
- Unmarking is the release: the club's unplayed ties go back to Auto and its
  preference row goes. A later manual `WATCH` is an ordinary fixture choice and
  stays until the player changes it.
- `ADVANCE TO DATE` force-Autos every game on the way, held ones included, and
  leaves each unplayed fixture's Watch flag, choice marker, preference and the
  shortlist unchanged; the played tie is then outside the default rule.

See [DR-20261125-09](dr-20261125-09),
[DR-20261130-01](dr-20261130-01) and [DR-20261215-03](dr-20261215-03).

## Auto advance and the ToI News inbox

Auto advance is a per-save preference in `save_meta.auto_advance` (`on`/`off`).
A new save starts `on`; an existing save without the key defaults `on` when its
shortlist is non-empty and `off` when it is empty. The value persists behind the
scenes even while the toggle is hidden at zero followed clubs, and it survives
season rollover with the shortlist and per-club alert settings.

| Case | Behaviour |
|------|-----------|
| Effective Auto advance | `auto_advance == "on"` **and** the shortlist is non-empty. Otherwise Continue is the single-day walk it always was |
| Entry seek | With Auto advance active, starting a season from Teams of Interest setup, the podium's NEW SEASON rollover, and leaving Player Brief for the hub seek the next ToI stop when the landing day has no followed fixture or unviewed ToI News. A followed fixture day stays put |
| Continue with Auto advance | Skips non-interest days in a chunked job until a stop: complete season (Podium), unviewed ToI News, an unplayed Watch fixture, or the player's `STOP`. An opted-out followed tie is auto-simmed and does not stop the run |
| Resume on Continue | Every player Continue is a resume on the sheets that carry the door — league hub, ToI News, report roundup, cups hub, cup hub, cup bracket, Europe hub, CONMEBOL hub and AFC hub (stage, draw and stats sheets carry no Continue door). Same-day Watch fixtures open a watch; opted-out followed ties are settled by the loop. Internal auto steps still stop and wait on watched fixtures ([DR-20261215-03](dr-20261215-03)) |
| `STOP` | Cooperative: the current day settles cleanly, the clock lands on the next day and preserves every Watch flag, choice marker, the shortlist and the preferences |
| Landing | A `fixtures` pause that opens no briefing, and a cooperative `STOP`, always land on **Today's Fixtures** for the landed date, whichever resume sheet started Continue (including the AFC hub). The landing clears stale report/roundup state, report filters and page history (so `BACK` is disabled at the hub root) and keeps same-day Today's Fixtures filters, resetting them when the clock date moved; `STOP` keeps `STOPPED AT <date>` and the reason band matches the landed date ([DR-20261225-16](dr-20261225-16)) |
| Stop reason | Every stop screen carries the right-aligned "You are seeing this" band, grouped by club with flag + Team Wiki links, plus truthful post-`STOP` and manual-visit fallbacks |
| ToI News | A durable `interest_event` inbox captures followed-club injuries, suspensions, transfer workings and manager/job news. Unviewed events stop Auto advance; leaving the dashboard marks them viewed, so Continue never loops while history stays browsable |
| Per-club alerts | `league_interest_alerts` stores one transfer-dealings mask per followed club. Defaults: every category on except Rumours |
| Sibling tables | `league_watch_pref`, `league_interest_alerts` and `interest_event` sit beside `league_interest`; the shortlist itself stays the single `club_id` column |

The constraints are C-INT-04..11 in
[Interest constraints](interest-constraints): the stored value and alert rows,
no skipped Watch fixture or unviewed event, a valid viewed mark, a clean stopped
day, a complete season with nothing left unplayed, the explicit choice marker,
watch-wins, and the player bulk reset.

## Players of Interest

Beside the club shortlist a save keeps one **uncapped player shortlist**
(`player_interest`). It is not split by competition; any player currently in
`player` may be starred, including a free agent or a player in an inactive
league. An unknown or retired id is refused.

| Case | Behaviour |
|------|-----------|
| Star / unstar | Writes `player_interest` only. It never changes `league_fixture.watched` and never resyncs club Watch |
| Transfer, loan, recall, option conversion, contract expiry | Star survives |
| Promotion or relegation | Star survives |
| Retirement | `SeasonAgeing.release()` deletes the player row and the star in the same step, and writes one `player_interest_update` row (name, age, last club, date) |
| Season rollover | A starred retirement keeps its update for the season brief; a rollover with no starred retirement writes none |

`player_form` stores each player's last **five competitive appearances**: a
rating in `[4.0, 10.0]` plus the goals, assists, cards and result. It is written
strictly when a competitive fixture settles — watched (`PLSimStats.rating`) and
auto (deterministic formula on the same scale), synthetic play-off/relegation
ties, and `ADVANCE TO DATE` force-Auto. It is never written for an unused bench
player, a forfeit/void fixture or a single-match friendly, survives a
mid-season transfer, deletes on retirement, and clears on rollover (per
hemisphere on a two-continent save). It is shown on the **Player Wiki** only;
list rows stay concise.

A player is starred from the `PLAYERS OF INTEREST` sheet (search a player, or
star one from a list row) or from the Player Wiki header. Holding a player name
raises the same star card as holding a club name
([Holding a club or player name](ux#holding-a-club-or-player-name)). The
[transfer hub](transfer-hub) pins starred rows above all others.

The named invariants are [C-PINT-01..07](player-interest-constraints), proved in
CI.

## Fixtures

| Mode | Build |
|------|-------|
| Real | At Season 1 creation, each active competition reads its shipped snapshot pairings and dates from the seed (before the save file is written) and installs them as unplayed `league_fixture` rows; the `fixture` table is never kept in the save. A gameweek is the weekend it was played on: dates are walked oldest first, a whole date joins one round, and the round closes when it holds ten games or a club would play twice ([DR-20261126-03](dr-20261126-03)). From Season 2, a real-mode save generates fresh schedules (`generated`) from each division's live club list. |
| Generated | A double round robin per competition (each club home and away against every other in its own league) over the saved window, mostly Saturdays from mid-August to late May, with `midweek_matchdays` rounds moved to a Wednesday. A calendar-year competition (Norway's pair) spreads the same double round-robin from March to November. The Championship, League One and League Two play a quadruple round robin (36 matchdays), and the Premiership plays its 33 pre-split rounds here; the five post-split rounds are generated from the locked MD 33 table (§Scottish place bands). The Swiss Super League plays its 33 pre-split rounds here; the five post-split rounds are generated from the locked MD 33 table (§Swiss place bands). |

Kick-off times are 12:30, 15:00 and 17:30, assigned in order within a date.
They are presentation only: a kick-off time never decides a collision, and a
real import may leave one blank.

A collision is decided by date alone, and the league game is the one that
gives way. Real mode still imports the snapshot dates as its starting calendar,
but a league fixture may be postponed during the season exactly as it is in the
real season. An existing save repairs any unplayed collision when it loads;
played results are left alone. A fixed-vs-fixed collision is a calendar
authoring error — the save surfaces it and never moves a fixed tie
([Fixtures constraints](Fixtures-constraints)).

## Promotion and the Relegation

Each competition's `league_rules` row carries its own size (`clubs`), its
European places, its direct drop and the places that meet in a
**Relegation**. The German pair is the shipped case: the Bundesliga's 16th
plays the 2. Bundesliga's 3rd over two legs, the first at the top-flight club's
ground, **no away goals**, and a level aggregate is settled on penalties from
the season's seed. Both legs come from the same Poisson model and seed as an
auto-simmed fixture, so the same save settles the same tie. Like a play-off, a
Relegation leg writes a full synthetic match report once the tie is settled —
not a score only.

Once both German calendars finish, the save applies the movers once — 17th and
18th down, 1st and 2nd up, plus whoever wins the tie — by rewriting the clubs'
`competition_member` and `club.competition_id`. The played ledger is untouched:
a fixture, table row or player line still belongs to the competition it was
played in, which is why a finished table keeps reading as that season. Applying
the swap again is a no-op. The season is complete; the podium's NEW SEASON door
is what starts the next one ([Multi-season](multi-season)).

Table bands follow the same rules rows: `ucl` / `uel` / `uecl` for Europe,
`promotion` for a promoting place, `playoff` for the Relegation place and
`relegation` for a direct drop. The podium paints one block per active league —
the top tier's European places, the second tier's promotion block with its
play-off places marked — and one `RELEGATION` line under both with the aggregate
and any shootout.

## Standings

| Rule | Value (each competition's own `league_rules` row) |
|------|---------------------------------------------------|
| Points | win 3, draw 1 |
| Tiebreakers | points, then goal difference, then goals scored, then club name |
| Europe | UCL places 1–4, UEL 5th, UECL 6th |
| Relegation | 18th–20th |

**Brazil is the named exception.** The Brasileirão sorts by **points, then wins,
then goal difference, then goals for, then club name** — a real CBF law that puts
wins above goal difference, carried on the competition's rules row as
`wins_before_gd`.

**Greece is a named exception.** Super League 1 and Super League 2 sort by
points, then head-to-head points, then head-to-head goal difference, then — after
the Super League 1 split only — the regular-season finish, then overall goal
difference, then overall goals for, then club name. Head-to-head counts every
meeting that season, including the split games, and is used only once every pair
in the tied group has played both ways. Until then the table falls back to
overall goal difference, then goals for. A tie of three or more clubs is sorted
once, not by breaking the group apart and sorting again. There is no extra
decider match.

**Czechia is a named exception.** Chance Liga and Chance Národní Liga sort by
points, then head-to-head points, then head-to-head goal difference, then
head-to-head goals for, then overall goal difference, then overall goals for,
then club name. Head-to-head counts every meeting that season, including the
split leg in the championship and relegation bands, and is used only once every
pair in the tied group has played both ways. Until then the table falls back to
overall goal difference, then goals for. There is no regular-season-finish step
and no extra decider match.

**Austria is a named exception.** The Austrian Bundesliga and 2. Liga sort by
points, then head-to-head points, then head-to-head goal difference, then
head-to-head goals scored, then overall goal difference, then overall goals
scored, then total wins, then away wins, then away goals scored, then club name.
Head-to-head counts every meeting that season. In the split bands that is all
four meetings per pair (two before the split, two after), so a tie after the
split is settled on the whole season's head-to-head, as the real league carries
its regular-season duels into the split tables unchanged. The mini-table is used
only once every pair in the tied group has played both ways. Until then the
table falls back to overall goal difference, then goals scored, then wins. A tie
of three or more clubs is sorted once. There is no extra decider match.

**Norway is a named exception.** Eliteserien and OBOS-ligaen sort by points,
then **overall goal difference**, then **overall goals for**, then head-to-head
points, then head-to-head goal difference, then head-to-head goals for, then
club name. The overall steps come first, per NFF law. The head-to-head
mini-table counts every meeting that season and is used only when points,
overall goal difference and overall goals for are all level. The table then
reads at most one batch query, and none when the tie is already broken. An
exact tie of three or more clubs is sorted once.

**Turkey is a named exception.** Süper Lig and 1. Lig sort by points, then
head-to-head points, then head-to-head goal difference, then head-to-head goals
for (no away goals), then overall goal difference, then overall goals for, then
fewer forfeit losses, then club name. Head-to-head counts every meeting that
season and is used only once every pair in the tied group has played both ways.
Until then the table falls back to overall goal difference, then goals for, then
forfeit losses. A tie of three or more clubs is sorted once, not by breaking the
group apart and sorting again. There is no decider match.

**Poland is a named exception.** Ekstraklasa and I liga sort by points, then
head-to-head points, then head-to-head goal difference, then head-to-head goals
scored, then overall goal difference, then overall goals scored, then club name.
Head-to-head counts every meeting that season and is used only once every pair
in the tied group has played both legs. Until then the table falls back to
overall goal difference, then goals scored. A tie of three or more clubs is
sorted once, not by breaking the group apart and sorting again. There is no
away-goals edge, no fair-play ranking and no decider match.

**Denmark is a named exception.** The 3F Superliga and Betinia Liga sort by
points, then goal difference, then goals scored, then **total away goals
scored**, then club name. The away-goals step is the raw total across every
played league match (pre-split and post-split combined), not an
away-goals-per-match rate. There is no head-to-head mini-table and no decider
match: the real deciding play-off for exact ties is omitted in v1.

**Sweden is a named exception.** Allsvenskan and Superettan sort by points, then
overall goal difference, then overall goals scored, then head-to-head points,
then head-to-head goal difference, then head-to-head goals scored, then club
name. As in Norway the overall steps come first: the head-to-head mini-table
counts every meeting that season and is read only when points, goal difference
and goals scored are all level, so the table reads at most one batch query and
none when the tie is already broken. The real deciding play-off match for exact
ties is omitted in v1.

### Head-to-head tiebreaks

A competition that names a head-to-head chain on its rules row uses one shared
mini-table before its overall steps. The mini-table scores the tied clubs' own
league meetings that season with the competition's win and draw points.

- **Both-legs gate.** The mini-table is read only once every pair in the tied
  group has played both legs. Until then the table falls back to the overall
  steps its chain names — overall goal difference, then goals scored, then any
  later step.
- **One pass.** A tie of three or more clubs is sorted once in a single pass;
  the group is never broken apart and sorted again.
- **Cost.** One batch query reads the meetings when a points tie needs the
  mini-table, and none is read when no tie exists.
- **No extras.** Away goals, fair-play ranking and a decider match are not part
  of the mini-table in v1.

The chain is per-competition data, not code: Turkey and Poland run the
head-to-head-first chains above, while the house chain remains the default for
every other league.

The other leagues written up here keep the European chain.

This row is the top-flight template: the Premier League and La Liga ship these
integers (Spain's own band counts match England's in this window), while each
second tier carries its own row — no European places, and its own promotion,
play-off and drop counts. The template is per competition, so the tiers can
diverge without a schema change. A place is also an **entry** once the save runs
the UEFA club competitions: the access list, not the place count alone, decides
which competition and which round, and a club that loses a European tie drops
into the competition below rather than going out. The domestic cups fill the
access list's cup-winner slots with a real winner ([Domestic cups and
supercups](domestic-cups)); a winner already placed higher passes the place down
the league table. See [UEFA club competitions](uefa).

Every row keeps the official aggregates and, beside them, the same six figures
**for home and for away** (played, won, drawn, lost, goals for, goals against).
A result moves the home club's home record and the away club's away record in
the same write that moves the overall row, so the two never disagree. The table
is recomputed from the played fixtures whenever a save opens — that is also the
repair path for a save written before the side columns existed — and moved
incrementally by each result. Points and goal difference stay official-league
figures; there is no separate home or away points total.

## Linked tiers

The seed ships these **chains** (plus the Brazilian and Argentine pairs, and
Turkey's Süper Lig over 1. Lig): England from the Premier League down to the
National League, the German pair, the Italian pyramid through Serie D ([DR-20261225-19](dr-20261225-19), extending [DR-20261128-18](dr-20261128-18)), the
Spanish pyramid through Segunda Federación ([DR-20261128-33](dr-20261128-33),
[DR-20261206-03](dr-20261206-03)), the Dutch pair, the French pair (Ligue 1 over
Ligue 2), the Portuguese pair (Liga Portugal 1 over Liga Portugal 2, #1363), the
Belgian pair (Belgian Pro League over Challenger Pro League, #1383), the
Scottish pyramid through League Two (#1485; [DR-20261225-20](dr-20261225-20)), the
Greek pair (Super League 1 over Super League 2, #1886), the
Czech pair (Chance Liga over Chance Národní Liga, #1892), the Austrian pair
(Austrian Bundesliga over 2. Liga, #1897) and the Polish pair
(Ekstraklasa over I liga, #1902), plus the Norwegian
pair (Eliteserien over OBOS-ligaen, #1907) on its March–November calendar year,
the Swedish pair (Allsvenskan over Superettan, #2364) on its April–November
calendar year, the Swiss pair (Swiss Super League over Swiss Challenge League,
#2555; FC Vaduz counts as Liechtenstein and sits in the Challenge League, with a
closed Swiss Challenge League floor), and the Colombian, Uruguayan, Ecuadorian and Chilean pairs on the South
American calendar year ([DR-20261222-05](dr-20261222-05), [DR-20261225-21](dr-20261225-21)).
Each chain is one graph (`LeagueTiers`), and a save may run any **contiguous**
run of it — the Premier League alone, the English pyramid, or a whole country
next to another.

| Chain | Tiers, top flight first |
|-------|-------------------------|
| England | Premier League (20) · Championship · League One · League Two · National League (24 each) |
| Germany | Bundesliga · 2. Bundesliga (18 each) |
| Italy | Serie A · Serie B (20 each) · Serie C (3×20; four Serie A U23 sides) · Serie D (9×18, closed floor) |
| Spain | La Liga · La Liga 2 (20 · 22) · Primera Federación (2×20) · Segunda Federación (5×18) |
| Netherlands | Eredivisie (18) · Eerste Divisie (20) |
| France | Ligue 1 · Ligue 2 (18 each; AS Monaco counts as French) |
| Portugal | Liga Portugal 1 · Liga Portugal 2 (18 each; Benfica B and Porto B are reserves) |
| Belgium | Belgian Pro League (18) · Challenger Pro League (16; Club NXT, Jong Genk, Jong KAA Gent and RSCA Futures are U23 sides) |
| Scotland | Scottish Premiership (12) · Scottish Championship · League One · League Two (10 each) |
| Switzerland | Swiss Super League (12) · Swiss Challenge League (10, closed floor; FC Vaduz counts as Liechtenstein) |
| Turkey | Süper Lig (18) · 1. Lig (20) |
| Greece | Super League 1 (14) · Super League 2 (16; PAOK B, Olympiacos B and Asteras Tripolis B are reserves) |
| Czechia | Chance Liga (16) · Chance Národní Liga (16; Slavia Prague B and Baník Ostrava B are reserves) |
| Austria | Austrian Bundesliga (12) · 2. Liga (16; FC Liefering, Rapid Wien II, Sturm Graz II and Austria Wien II are reserves) |
| Poland | Ekstraklasa (18) · I liga (18; no reserve sides) |
| Norway | Eliteserien (16) · OBOS-ligaen (16; no reserve sides; March–November calendar year) |
| Sweden | Allsvenskan (16) · Superettan (16; no reserve sides; April–November calendar year) |
| Brazil | Brasileirão Série A · Série B (20 each) |
| Argentina | Primera División (30) · Primera Nacional (36) |
| Colombia | Categoría Primera A (20) · Categoría Primera B (16) |
| Uruguay | Primera División (16) · Segunda División (14) |
| Ecuador | LigaPro Serie A (16) · LigaPro Serie B (10) |
| Chile | Primera División (16) · Primera B (16) |

A save never starts a lower tier without the tiers above it: the New League
wizard cascades the choice ([UX — League season](ux/league-season)), and naming
a lower tier by hand closes over its chain at creation.

### English place bands (2026/27)

| Competition | Automatic up | Play-offs | Automatic down |
|-------------|-------------:|-----------|----------------|
| Premier League | — | — | 18–20 → Championship |
| Championship | 1–2 | 3–8 (six teams, one place) | 22–24 → League One |
| League One | 1–2 | 3–6 (four teams, one place) | 21–24 → League Two |
| League Two | 1–3 | 4–7 (four teams, one place) | 23–24 → National League |
| National League | 1 | 2–7 (six teams, one place) | 21–24: `RELEGATED` only |

Every rule above is one row of `league_rules`, so the table's bands, the podium
and the swap read the same numbers.

### Italian place bands (2026/27)

| Competition | Automatic up | Play-offs | Automatic down |
|-------------|-------------:|-----------|----------------|
| Serie A (`SA`) | — | — | 18–20 → `SB` |
| Serie B (`SB`) | 1–2 | 3–8 (own six-team bracket, one place); 16th v 17th play-out (loser → `SC3`) | 18–20 → `SC3` |
| Serie C (`SC3`) | 1st of each group (3) | 2nd–5th of each group (12 clubs, one place); 16th v 19th and 17th v 18th per group play-out (six losers → `SD`) | 20th of each group (3) → `SD` |
| Serie D (`SD`) | 1st of each group (9) | none | closed floor: bottom two of each group read `RELEGATED` and stay |

Serie A's European band is the 4 / 1 / 1 cut. Serie B, Serie C and Serie D have no European places. All four tiers use the house tiebreak — points, then goal difference, then goals scored, then club name; Italy's real head-to-head chain is a known simplification.

**The chain and structure.** Italy is a **four-tier pyramid**: Serie A (`SA`, 20 clubs, 38 matchdays) → Serie B (`SB`, 20, 38) → Serie C (`SC3`, 3 groups of 20 = 60 clubs, 38 matchdays each, 1,140 fixtures) → Serie D (`SD`, 9 groups of 18 = 162 clubs, 34 matchdays each, 2,754 fixtures). A save may run any contiguous run — `SA`; `SA + SB`; `SA + SB + SC3`; or all four — and the bottom of the deepest active Italian tier is a **closed floor**: its bottom clubs read `RELEGATED` and keep their membership. `SC3` ships `promotion_places: 1`, `promotion_playoff_places: 4`, `relegation_places: 1`, `relegation_playoff_places: 0`, `playout_places: 4`, `promotion_skip_gap: 0` and `playoff_format: "serie_c_twelve"`; `SD` ships `promotion_places: 1`, `floor_places: 2` and no promotion play-off. `SB` keeps its 14-point skip in `serie_b_six`. Table bands are `UP` (Serie C and Serie D 1st), `PLO` (Serie C 2nd–5th), `PLAY-OUT` on wide / `PLY` on phone (Serie C 16th–19th), and `RELEGATION` / `REL` (Serie C 20th, Serie D 17th–18th). Group tabs read `GIRONE A`–`GIRONE I` for Italian competitions.

**Serie B's play-out.** Serie B's 16th plays its 17th over two legs; the better-placed club hosts the second leg and survives a level aggregate on its league place — no extra time, no penalties. On a save where `SC3` is active the play-out loser drops with Serie B's 18th–20th: **four clubs go down to `SC3`**. The old rule that the play-out loser stays in Serie B is retired when `SC3` is active.

**The Serie C promotion play-off — `serie_c_twelve`.** In each `SC3` group, read the final table in order and keep only clubs eligible for `SB` (see the U23 law below). The first eligible club is the group's automatic promotion; the next four eligible clubs are its four play-off seeds, so each group sends four seeds (12 in all). Sort the seeds by group position first (all 2nds, then 3rds, then 4ths, then 5ths; a skipped ineligible U23 slides the next eligible club into that order), then points, goal difference, goals scored, group letter A–C, club id, and number them 1–12. Seeds 1–4 have a bye to the quarter-finals. Round 1 is 5 v 12, 6 v 11, 7 v 10, 8 v 9; the quarter-finals and semi-finals pair the highest remaining seed with the lowest remaining seed; the final is the last two seeds. Every round is two legs, with the higher seed hosting the second leg. A tie is settled on aggregate; a level aggregate goes to extra time, then the higher seed advances. There are no penalties. The winner goes up with the three group winners: **4 clubs promoted**. The format is its own module and does not change `serie_b_six` or Spain's `primera_fed_eight`.

**The Serie C play-outs.** In each `SC3` group, 16th plays 19th and 17th plays 18th over two legs; the higher-placed club hosts the second leg. The tie is settled on aggregate only; a level aggregate keeps the higher-placed club up (no extra time, no penalties). There is no point-gap skip: all four clubs play out every season. The two losers per group (6) join the three 20th-placed clubs, so **9 clubs are relegated to `SD`**. When `SD` is inactive, those nine read `RELEGATED` and stay in `SC3`.

**Serie A U23 sides (filial law).** Four Serie A U23 sides are seeded in `SC3` with `club.reserve_of`: Juventus Next Gen (Juventus, `ITA-JUV1`), Atalanta U23 (Atalanta, `ITA-ATA1`), Milan Futuro (Milan, `ITA-MIL1`) and Inter U23 (Inter, `ITA-INT1`). A club is a reserve side only through `club.reserve_of`; the game never guesses one from a name. A U23 side is **never** promoted into or seeded in `SA`, and **never** shares its parent's tier: it may hold a place in tier X only when X is not `SA` and its parent is strictly above X for next season. A U23 is eligible for an automatic or play-off place into X only under the same rule; ineligible U23s are skipped in table order for automatic places and in the eligible order for play-off seeds, passing the place to the next eligible club. A U23 keeps its table position and may be relegated like any club. **Cohabitation resolution:** after all normal swaps, if a U23 still shares its parent's tier and a tier exists below, the U23 drops one tier with the reason `SENIOR ENTERED THE TIER`, and the vacated place is filled by a replacement promotion of the best-ranked club that finished in that lower tier, did not move in the normal swap, and is eligible for the upper tier (ranked by points, goal difference, goals scored, group letter, club id). If the U23 is in `SD` (no lower tier), it is expelled from the active league (`stub = 1`) and one seeded `SD` reserve stub is activated in its place, keeping `SD` at exactly 162 active clubs; reserve stubs are excluded from every count, fixture list and table. The reason is recorded in save meta and the settle payload for the table, rules sheet and podium. Spain's auto-drop helper is scoped to Spanish tiers so Italy's resolver owns every Italian U23 move. U23 sides are also **never eligible for the Coppa Italia**.

**Girone groups and regional rebalancing.** Each `SC3`/`SD` club carries an ordered Italian region tag in `club.region`, north to south: `ITA-NW` (Piemonte, Valle d'Aosta, Liguria), `ITA-LOM` (Lombardia), `ITA-NE` (Trentino-Alto Adige, Veneto, Friuli-Venezia Giulia), `ITA-EMI` (Emilia-Romagna), `ITA-CEN` (Toscana, Umbria, Marche), `ITA-LAZ` (Lazio, Abruzzo, Molise), `ITA-SUD` (Campania, Puglia), `ITA-CAL` (Basilicata, Calabria), `ITA-ISL` (Sicilia, Sardegna). On save creation and every rollover, for `SC3` and `SD`: take the tier's active clubs; sort by region-tag order, then club id; write consecutive chunks of the declared group size (20 or 18) into groups `A`–`C` / `A`–`I`; rewrite `group_member` from that assignment before generating the new season's fixtures inside those groups. The seed writes `zone = "Group A"` … `"Group I"` as well as the region tag, so season one starts on the real regional split. Promoted and relegated clubs join their region's group in the new tier, with overflow shifting to the next group in region order.

**Italian pyramid swaps.** `SA` ↔ `SB`: 3 up (Serie B 1–2 plus the `serie_b_six` winner) against Serie A 18–20. `SB` ↔ `SC3`: 4 up (three `SC3` group winners plus the `serie_c_twelve` winner) against 4 down (Serie B 18–20 plus the Serie B play-out loser). `SC3` ↔ `SD`: 9 up (each `SD` group winner, eligible order) against 9 down (`SC3` 20th of each group plus the six `SC3` play-out losers). A link runs only when both tiers are active. Every adjacent pair swaps equal sizes, so `SA` stays 20, `SB` stays 20, `SC3` stays 3×20 and `SD` stays 9×18 after every rollover. The applied links and the six `SC3` play-out ties are stored in the save, so a reopened save reads the same answer and never applies a swap twice. The Italian chain, its play-off, play-outs, U23 law, regional groups and live Coppa Italia pool are [DR-20261225-19](dr-20261225-19), extending [DR-20261128-18](dr-20261128-18).

### Spanish place bands (2026/27)

| Competition | Automatic up | Play-offs | Automatic down |
|-------------|-------------:|-----------|----------------|
| La Liga | — | — | 18–20 → La Liga 2 |
| La Liga 2 | 1–2 | 3–6 (own four-team bracket, one place) | 19–22 → Primera Federación |
| Primera Federación | each group's champion (2) | 2nd–5th of each group (8 clubs, two places) | bottom five of each group → Segunda Federación |
| Segunda Federación | each group's champion (5) | 2nd–5th of each group (20 clubs, five places) | bottom five of each group, plus the permanence play-out → floor |

La Liga keeps the 4 / 1 / 1 cut and the three direct drops its row already
carried; La Liga 2 has no European places and its own bracket. Primera and
Segunda Federación ship no European places and read as **groups**, so their
"automatic up" and "automatic down" are per group and the play-off field is the
union of every group's 2nd–5th. The four tiers, their ladders and their floor are
[DR-20261206-03](dr-20261206-03), extending [DR-20261128-33](dr-20261128-33).

**Group tables.** Primera and Segunda Federación are group-first: each group is a
league of its own for the standings, the table bands and the group table, and
the tier's promotion picture reads across the groups. A group table paints the
same promotion, play-off and relegation bands a single-table league does, over
that group's own places.

**The Segunda bracket.** `segunda_four_two_leg` plays two-leg semi-finals (3rd v
6th and 4th v 5th of the eligible order, first leg at the lower place) and a
two-leg final, first leg at the lower-placed finalist and the return at the
higher place. A tie is settled on aggregate with no away-goals rule. An
aggregate level after 90 minutes of the return goes to extra time; still level,
**the higher regular-season place goes up** — Spain takes no penalties in this
bracket.

**The Primera and Segunda Federación play-offs.** Each tier runs its own
cross-group ladder. `primera_fed_eight` seeds the 2nd–5th of each Primera
Federación group (8 clubs) for two places; `segunda_fed_twenty` seeds the
2nd–5th of each Segunda Federación group (20 clubs) for five places. Both fill
their seeds from the **eligible** order — a filial is skipped and the next
eligible club takes the slot — and settle every tie on two legs, extra time,
then the better regular-season place, with no penalties.

**The Segunda Federación permanence play-out.** `segunda_fed_permanence` takes
the four **worst** 13th-placed clubs across Segunda Federación's five groups
(the best 13th is safe) and plays them for two more relegations. It is not a
promotion bracket and awards no place; it settles on two legs, extra time, then
the better regular-season place, with no penalties.

**The filial block.** A reserve side cannot go up. The automatic places and the
play-off places of every Spanish tier are filled with the highest-placed
**eligible** clubs in table order, so a filial's place passes to the club below
it and the play-off always holds its full field of eligible clubs, seeded in
that same eligible order. A club is eligible unless its seed row carries
`club.reserve_of`, the senior club's id.

**Filial cohabitation and auto-drop.** A filial can never share its senior's
tier and can never enter La Liga. If a filial's senior is relocated into the
filial's tier by a swap or a rollover, the filial is automatically dropped one
tier rather than the two sharing a division. A filial keeps its table place and
its standings row, and it relegates like any other club.

### Dutch place bands (2026/27)

| Competition | Automatic up | Play-offs | Automatic down |
|-------------|-------------:|-----------|----------------|
| Eredivisie | — | — | 17–18 → Eerste Divisie, and 16th into the nacompetitie |
| Eerste Divisie | 1–2 | six entrants (own seven-club nacompetitie, one place) | none: the bottom reads `RELEGATED` only |

The Eredivisie ships 3 / 1 / 0 Europe plus a four-club **European play-off** band
(5th–8th), and its 16th plays the nacompetitie against six Eerste Divisie clubs.
The Eerste Divisie promotes two automatically and sends four period winners plus
the two highest-placed eligibles — six entrants, seeded by final league place —
into the same seven-club bracket. Its floor reads `RELEGATED` with nowhere to go:
the real Drop is a gated series against the amateur Tweede Divisie, which is
deferred, so `relegation_places` is 0 and no Jong side can hold a promotion place
(`club.reserve_of`). The pair, its bands and its whole end of season are
[DR-20261203-06](dr-20261203-06).

**The nacompetitie (standing seven-club shape).** Round 1 is three ties
(#3 v #8, #4 v #7, #5 v #6 of the six entrants), round 2 is winner A v winner B
and the Eredivisie 16th v winner C, then the final. Every tie is two legs, **no
away goals**, and a level aggregate goes to extra time then penalties. In the two
cross-tier ties the **Eredivisie club hosts the second leg** whatever its place —
tier decides the venue, not position. Every leg is a settle-time synthetic tie
from the season seed, exactly as the German Relegation is: no calendar rows. The
2025/26 one-off shape (six Eerste Divisie clubs, the 16th entering only the
final) was a World Cup-calendar grant; the game plays the standing law from
season one.

**The period titles, as data.** The Eerste Divisie's four periods are the
`period_rounds` field on its `league_rules` row (`1-9,10-19,20-28,29-38`), read
from the archived fixtures at settle. Each period crowns one winner, one place
each; plus the two highest-placed eligible clubs without a place make six. A
place is **substituted inside its own period** — a winner already up or already
holding a place (a double period winner consumes one and passes the other) hands
it to the next eligible club in that same period; a Jong side cannot hold a place
and passes it down. Periods decide **entry**, the final table decides
**seeding**. No period state is persisted: each period table is recomputed from
the archive, so the in-season table is free and a refresh cannot break it.

**The European play-off.** One leg per round at the higher-placed club: 5 v 8 and
6 v 7, then a one-leg final at the higher place, extra time then penalties. The
field reads the cup, because the winner enters UECL Q2:

| KNVB winner finished | The cup's UEL LP slot | Play-off field |
|----------------------|-----------------------|----------------|
| 1–4 | the **5th** takes it and leaves the play-off | **6, 7, 8, 9** |
| 5–8 | the **winner** takes it and leaves the play-off | the remaining three of 5–8, plus **9th** |

With `uefa` off there is no place, so the ties are **not played** and the band
still paints, with a named reason (the Serie B `_skipped` pattern). No silent
outcome. The playoff is drawn at settle, after the KNVB final.

### French place bands (2026/27)

| Competition | Automatic up | Play-offs | Automatic down |
|-------------|-------------:|-----------|----------------|
| Ligue 1 | — | — | 17–18 → Ligue 2, and 16th into the barrage |
| Ligue 2 | 1–2 | 3rd–5th (single-leg stepladder, one place) | none: the bottom reads `RELEGATED` only |

Ligue 1 ships 4 / 1 / 1 Europe (1st–3rd to the Champions League league phase,
4th to its third qualifying round, the cup and 5th to the Europa League league
phase, 6th to the Conference League) and its 16th plays a two-leg **barrage**
against the Ligue 2 play-off winner. Ligue 2 promotes two automatically and runs
a 3rd–5th stepladder for the third place. Its floor reads `RELEGATED` with
nowhere to go: Ligue 3 (National) is out of scope, so `relegation_places` is 0.

**The Ligue 2 stepladder.** Play-off 1: the 4th **hosts** the 5th, a single leg,
and a level 90 minutes goes **straight to penalties** (no extra time). Play-off
2: the 3rd hosts the Play-off 1 winner, a single leg, straight to penalties. The
winner carries the barrage place.

**The barrage (two legs).** The Ligue 2 play-off winner hosts **leg one** and the
Ligue 1 16th hosts **leg two** (the opposite of the German Relegation, whose top
flight hosts the second leg). **No away goals**; a level aggregate after leg two
goes to 30 minutes of extra time, then penalties. The swap is conditional — two
up and two down when the Ligue 1 16th survives, three up and three down when the
Ligue 2 club wins — so both leagues stay at eighteen. Both ties are settle-time
synthetic ties from the season seed.

**A known simplification.** The game keeps its house European tiebreaker (points,
then goal difference, then goals for, then name) and per-competition yellow-card
table (5 / 10 / 15). The real LFP (from 2025/26) uses an 8-step tiebreaker (goal
difference, head-to-head points, head-to-head goal difference, goals for, wins,
away wins, discipline, lots) and a pooled five-yellow suspension across Ligue 1,
Ligue 2, the Coupe de France and the Trophée des Champions.

### Portuguese place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Liga Portugal 1 (`LP1`) | — | 16th into the play-off | 17–18 → Liga Portugal 2 |
| Liga Portugal 2 (`LP2`) | 1–2 (next eligible) | next eligible club after the automatic places | none: the bottom two read `RELEGATED` only |

Liga Portugal 1 ships 2 / 1 / 1 Europe (1st–2nd to the Champions League league
phase, the Taça de Portugal winner to the Europa League league phase, 3rd to UEL
Q2 and 4th to UECL Q2 at season one's frozen rank 7).

**The two-leg play-off.** Liga Portugal 1's 16th meets the next **eligible** Liga
Portugal 2 club after the two automatic promotion places (usually 3rd). **Two
legs**; the leg order is a **50/50 draw from the season seed at settle time**, a
settle-time synthetic tie with no calendar rows, and the bracket prints the drawn
order. **No away goals**; a level aggregate after leg two goes to extra time,
then penalties. The swap is conditional — two up and two down when the Liga
Portugal 1 club survives, three up and three down when the Liga Portugal 2 club
wins — so both leagues stay at eighteen.

**Reserve sides.** Benfica B and Porto B play in Liga Portugal 2 with
`reserve_of` pointing at their seniors. A reserve side can be relegated but
**never** takes a promotion or play-off place: those pass to the next eligible
club. Senior and reserve cannot share a professional tier (the Spanish rule); as
Portugal has no playable tier below Liga Portugal 2, a reserve whose senior
relegates into its tier leaves the playable pyramid: it reads `RELEGATED` with
the named reason `SENIOR ENTERED THE TIER`, keeps its identity, and stays
drawable into the Taça de Portugal as a lower-tier club. Liga Portugal 2 stays at
eighteen (one in, one out).

**The closed floor.** Liga 3 and the Liga Portugal 2 / Liga 3 play-off are out of
scope; Liga Portugal 2's 17th and 18th read `RELEGATED` only.

**A known simplification.** The game keeps its house European tiebreaker and
per-competition yellow-card table; the real Liga Portugal tiebreak differences
are noted here rather than implemented.

### Belgian place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Belgian Pro League (`JP`) | — | — | 17–18 → Challenger Pro League |
| Challenger Pro League (`CPL`) | 1st | 2nd–5th of the eligible order (two-leg semis + final, one place) | none: the bottom two read `RELEGATED` only |

The Pro League returns to the classic 18-club, 34-matchday season: the champion
is 1st after the regular season (no Champions'/Europe/Relegation play-offs), and
17th–18th go down. The Challenger ships a house 16-club, 30-matchday field: 1st
goes up automatically, and 2nd–5th **of the eligible order** play a four-club
bracket for the second place.

**The Challenger bracket (`belgium_playoff`).** Two-leg semi-finals: 2nd v 5th and
3rd v 4th of the eligible order, the higher regular-season place hosting the
second leg; then a two-leg final with the same hosting law. A level aggregate
goes to extra time, then penalties, and only the final winner is promoted. The
bracket is a settle-time synthetic tie from the season seed.

**U23 sides.** Club NXT (Club Brugge), Jong Genk, Jong KAA Gent and RSCA Futures
(Anderlecht) carry `reserve_of`. A U23 side can be relegated but **never** takes a
promotion or play-off place; the place passes to the next eligible club. U23
sides do not enter the Croky Cup (real 2026/27 law). If a senior is relegated into
the U23's own tier, the U23 leaves the playable pyramid: it reads `RELEGATED` with
the reason `SENIOR ARRIVES`, and the Challenger runs the next season one club
smaller with no stub refill (the Belgian filial rule rather than Portugal's
refill).

The Pro League ships 2 / 1 / 1 Europe at frozen rank 8: 1st–2nd to the
Champions League (league phase and Q3 league path), the Croky Cup winner to the
UEFA Europa League play-off round, 3rd to UEL second qualifying round and 4th to
the Conference League second qualifying round. No `playoff` slot.

**A known simplification.** The game keeps its house tiebreaker (points → goal
difference → goals for → name) and its per-competition yellow-card table. Real
Belgian law (both tiers) sorts points → matches won → goal difference → goals for
→ away wins → away goal difference → away goals; those away-based steps are not
modelled. The house Challenger also ships 16 clubs / 30 matchdays (the real
2026/27 has 15 with a bye).

### Scottish place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Scottish Premiership (`SPL`) | — | 11th enters the Premiership play-off final | 12th → Scottish Championship (`SCH`) |
| Scottish Championship (`SCH`) | 1st | 2nd–4th enter the SPFL play-off ladder; 9th enters the lower play-off bracket as #1 seed | 10th → SPFL League One (`SL1`) |
| SPFL League One (`SL1`) | 1st → `SCH` | 2nd–4th enter the lower play-off bracket; 9th enters the `SL1`↔`SL2` lower play-off bracket as #1 seed | 10th → SPFL League Two (`SL2`) |
| SPFL League Two (`SL2`) | 1st → `SL1` | 2nd–4th enter the `SL1`↔`SL2` lower play-off bracket | closed floor of 1: 10th reads `RELEGATED` only |

The chain runs **Scottish Premiership (12) → Scottish Championship (10) → SPFL League One (10) → SPFL League Two (10)**, and a save may run any contiguous top-down slice. A band whose lower tier is inactive is provisional: with League One off, `SCH` 9th–10th stay put and no lower bracket runs; with League Two off, `SL1` 9th–10th stay put and no lower bracket runs ([DR-20261225-20](dr-20261225-20)).

The Premiership is a **12-club, 38-matchday 33+5 split**. Matchdays 1–33 are a
triple round robin (198 fixtures; every pair meets three times, 2H/1A or 1H/2A,
and every club plays 16H/17A or 17H/16A). When every pre-split fixture has
played — from an Auto continue, a watched full time, or a save reopened after
the last result — the top six and bottom six **lock**, and matchdays 34–38 are
generated as a five-round Berger circle inside each half. The home side of a
post-split pair is the club that hosted only once before the split, so every
four-meeting pair finishes exactly 2H/2A. Points, wins, draws, goals for and
against carry over intact: there is no halving. `LeagueStandings` always orders
the locked top six in positions 1–6 and the locked bottom six in 7–12, so 7th
can finish with more points than 6th and still stay below it; the archive,
Europe, pyramid and prize settlement all read that lock. The five split dates
are pre-allocated after MD 33 and deconflicted against cup and UEFA fixtures by
`FixtureScheduler`.

Real mode imports the real `sco.1` MD 1–33 from the seed and generates MD 34–38
from the live MD 33 table; generated mode builds the whole shape from the club
list. Both modes carry the split across rollovers: a new season clears the lock
and installs a fresh 33 pre-split rounds. The 12th goes down directly; 11th
enters the SPFL play-off final and stays up if it wins.

The Championship, League One and League Two are each a **10-club, 36-matchday
quadruple round robin** (exact 2H/2A per opponent, 18H/18A per club, 180
fixtures). 1st is promoted; 2nd–4th enter that tier's play-offs (the
Championship's SPFL play-off ladder; the lower play-off bracket for League One
and League Two). The Championship's 10th goes down to League One and its 9th
enters the lower play-off bracket; League One's 10th goes down to League Two and
its 9th enters the lower play-off bracket as #1 seed; League Two sits on a
**closed floor of one**, so its 10th reads `RELEGATED` only and stays in the
tier. The 20 new League One and League Two clubs replace the old cup stubs,
leaving only the 10 Highland and Lowland clubs as stubs. Season one uses real
`sco.3` and `sco.4` fixtures where available, else generated calendars; both
modes carry across rollovers.

**The SPFL play-off ladder (`scottish_playoff`).** Quarter-final: `SCH` 3rd v
4th, two legs with 3rd hosting the second. Semi-final: the winner v `SCH` 2nd,
two legs with 2nd hosting the second. Final: the winner v `SPL` 11th, two legs
with `SPL` 11th hosting the second. No away goals; a level aggregate plays 30
minutes of extra time, then penalties. Only a Championship winner's promotion is
added to the automatic swap, so a Premiership 11th that wins stays put.

**The SPFL lower play-off (`scottish_lower_playoff`).** Each adjacent pair with
both tiers active runs a four-club, two-legged cross-tier bracket (`SCH` 9th
with `SL1` 2nd–4th; `SL1` 9th with `SL2` 2nd–4th). Seeds: the upper tier's 9th
is #1, the lower tier's 2nd #2, its 3rd #3 and its 4th #4. Semi-final 1 is #1 v
#4 and semi-final 2 is #2 v #3, each over two legs with the lower seed hosting
the first leg and the higher seed the second. The two winners meet in a two-leg
final, the higher seed hosting the second leg. No away goals; a level aggregate
plays 30 minutes of extra time, then penalties. A lower-tier winner swaps with
the upper tier's 9th (one up, one down); if the upper tier's 9th wins, no swap.
The bracket is skipped with no swap when either tier is inactive.

The Premiership ships **2 / 0 / 2** Europe at frozen rank 14: 1st to the UCL
play-off (champions path), 2nd to UCL second qualifying round (league path), the
Scottish Cup winner to the UEL third qualifying main path, and 3rd–4th to the
Conference League second qualifying main path. No `playoff` slot. Scotland plays
**no Super Cup**; the Scottish Cup and Scottish League Cup are its only cups.

**A known simplification.** The game keeps its house European tiebreaker and
per-competition yellow-card table (`SPL` MD 19/32/38; `SCH`, `SL1` and `SL2` MD
19/32/36). Real SPFL tiebreak differences are noted here rather than
implemented. Tier 5 (Highland & Lowland Leagues) stays cup stubs only, and the
SPFL Pyramid Play-off, Scottish Challenge Cup and Scottish League Cup group
stage stay out of scope ([DR-20261225-20](dr-20261225-20)).

### Swiss place bands (2026/27)

| Competition | Automatic up | Play-off / Barrage | Automatic down |
|-------------|-------------:|--------------------|----------------|
| Swiss Super League (`SSL`) | — | 11th enters the two-leg Barrage against `SCL` 2nd | 12th → Swiss Challenge League (`SCL`) |
| Swiss Challenge League (`SCL`) | 1st → `SSL` | 2nd enters the two-leg Barrage against `SSL` 11th | closed floor of one: 10th reads `RELEGATED` only |

The chain runs **Swiss Super League (12) → Swiss Challenge League (10)**, and a save may run `SSL` alone or both tiers ([DR-20261225-21](dr-20261225-21)). `SCL`'s bottom is a **closed floor of one**: the Promotion League is cup stubs only, with no reserve B teams. On an `SSL`-only save, 12th reads `RELEGATED · LINKED TIER INACTIVE`, the Barrage is not played and no membership changes. `SSL` shows `UCL` (1st), `UECL` (2nd–3rd, with a Vaduz band passing down and named), `BARRAGE` (11th) and `RELEGATION` (12th); `SCL` shows `PROM` (1st), `BARRAGE` / `BARR` on phone (2nd) and `RELEGATION` (10th).

**The Swiss Super League split.** `SSL` is a **12-club, 38-matchday 33+5 split**. Matchdays 1–33 are a triple round robin (198 fixtures; every pair meets three times, 2H/1A or 1H/2A; every club plays 16H/17A or 17H/16A). When every fixture with `matchday <= 33` has played — from an Auto continue, a watched full time, or a reopened save — the top six **Championship Group** and bottom six **Relegation Group** lock under `ssl_split_lock`; matchdays 34–38 are five rounds (30 fixtures), one round-robin inside each group of six. The home side of a post-split pair is the club that hosted only once in the three pre-split meetings, so every four-meeting pair finishes 2H/2A. **Every point carries in full** (the SFL abolished halving from 2023/24); the final order is band-locked, so 1–6 always finish above 7–12. The lock is idempotent, survives save/reload and clears on rollover; the split rounds run 25 April – 30 May 2027 after a winter break following MD 19. Season one's `SSL` clubs are BSC Young Boys, FC Basel 1893, FC Lausanne-Sport, FC Lugano, FC Luzern, FC Sion, FC St. Gallen 1879, FC Thun, FC Winterthur, FC Zürich, Grasshopper Club Zürich and Servette FC; season one's `SCL` clubs are FC Aarau, AC Bellinzona, Étoile Carouge FC, FC Stade Lausanne-Ouchy, FC Stade Nyonnais, FC Rapperswil-Jona, FC Vaduz (`LIE`), FC Wil 1900, Neuchâtel Xamax FCS and Yverdon Sport FC.

**The Barrage (`swiss_barrage`).** Played after both leagues complete: `SSL` 11th vs `SCL` 2nd over two legs. The `SCL` 2nd hosts leg 1; the `SSL` 11th hosts leg 2. Aggregate score, no away goals; a level aggregate plays extra time, then penalties after leg 2. The winner plays in `SSL` next season. Branch sizes are equal: if `SSL` 11th wins, 1 up / 1 down (`SCL` 1st up, `SSL` 12th down); if `SCL` 2nd wins, 2 up / 2 down (`SCL` 1st and 2nd up, `SSL` 11th and 12th down). The bracket is built at season settle and stored in the settle payload under `playoffs["SCL"]`; a reopened save recovers it and the membership swap applies once. The Barrage is skipped when `SCL` is inactive and never grants or removes a UEFA place, including for the Swiss Cup winner.

**Tiebreaks (`SSL` and `SCL`).** Points → overall goal difference → overall goals scored → head-to-head points → head-to-head goal difference → head-to-head goals scored → greater number of away games in direct encounters → club name (the deterministic house fallback for the SFL committee draw). The head-to-head mini-table counts every league meeting that season, pre-split and post-split combined; there is no both-legs gate. The English Wikipedia summary's "away goals scored" line is not used.

**FC Vaduz and UEFA.** The Super League ships **1 / 0 / 2** Europe at frozen rank 17: 1st to the UCL second qualifying round (champions path), the Swiss Cup winner to the UEL second qualifying round, and 2nd–3rd to the UECL second qualifying main path. FC Vaduz is one club row with association `LIE`: it plays `SSL`/`SCL`, the split and the Barrage normally, is **never in the Swiss Cup**, **never takes a `SUI` UEFA place** (the place passes down to the next eligible `SUI` club in `SSL` order), and is **never Swiss champion** (if it finishes 1st, the table keeps Vaduz first and the champion honour and `UCL Q2CH` slot go to the highest-placed `SUI` club). Liechtenstein's one `UECL Q2MP` place stays a `CUP_ONLY` slot selecting FC Vaduz every season with source `LIECHTENSTEIN CUP WINNER`; no playable Liechtenstein Cup exists and no second `LIE` club is minted. No `playoff` slot; Switzerland plays **no Super Cup**; the Swiss Cup is its only cup. See [UEFA club competitions](uefa).

**A known simplification.** The real Swiss Cup round-one regional draw and the real round-one (no SFL vs SFL) and round-two (no `SSL` vs `SSL`) separation restrictions are deferred; the shared open draw, lower-tier hosting and neutral final apply. The Promotion League and below stay cup stubs only, and the deciding play-off for exact ties is omitted ([DR-20261225-21](dr-20261225-21)).

### Turkish place bands (2026/27)

| Competition | Automatic up | Play-off / final | Automatic down |
|-------------|-------------:|------------------|----------------|
| Süper Lig (`TSL`) | — | — | 16–18 → 1. Lig |
| 1. Lig (`TL1`) | 1st–2nd | 3rd–7th enter the 1. Lig play-off ladder | none: the bottom four read `RELEGATED` only |

The Süper Lig is an **18-club**, 34-matchday double round-robin (306 fixtures),
14 August 2026 – 23 May 2027, with no split. Season one's clubs are Alanyaspor,
Amed SFK, Beşiktaş, Çorum FK, Erzurum BB, Eyüpspor, Fenerbahçe, Galatasaray,
Gaziantep FK, Gençlerbirliği, Göztepe, Kasımpaşa, Konyaspor, Kocaelispor,
Çaykur Rizespor, Samsunspor, İstanbul Başakşehir and Trabzonspor. 16th–18th go
straight down to 1. Lig. Real mode uses the 2026/27 calendar; generated mode
builds the same shape.

1. Lig is a **20-club**, 38-matchday double round-robin (380 fixtures),
14 August 2026 – 16 May 2027, with no split. Season one's clubs are Adana
Demirspor, Altay, MKE Ankaragücü, Bandırmaspor, Bodrum FK, Boluspor, Erokspor,
Iğdır FK, İstanbulspor, Kayserispor, Keçiörengücü, Fatih Karagümrük, Yeni
Malatyaspor, Manisa FK, Pendikspor, Sakaryaspor, Sivasspor, Serik Belediyespor,
Ümraniyespor and Şanlıurfaspor. 1st and 2nd are promoted automatically. The next
five places play the **1. Lig play-off ladder** (`turkey_playoff`):

| Round | Tie |
|-------|-----|
| Quarter-finals | 4th hosts 7th and 5th hosts 6th, one leg each |
| Semi-final | the two winners meet over two legs; the lower regular-season place hosts the first leg |
| Final | 3rd v the semi-final winner, one leg at the Atatürk Olympic Stadium |

Every ladder tie plays extra time, then penalties; there are no away goals. The
ladder winner is the third promoted club: three go up and the Süper Lig's
16th–18th go down. The bottom four of 1. Lig read `RELEGATED` only on a closed
floor, because the lower tiers are cup stubs. A Süper Lig-only save skips the
ladder. Neither league carries reserve B teams.

**Europe.** At frozen rank 10, 1st goes to the Champions League league phase,
2nd to the Champions League second qualifying round (league path), the Türkiye
Kupası winner to the Europa League play-off, 3rd to the Europa League second
qualifying round, and 4th to the Conference League second qualifying main path.
The five Turkish UEFA stubs become real Süper Lig clubs. Season one keeps the
frozen entrants; season two refills the same rank-10 shape from the live table
and cup, with a qualified cup winner cascading down the Süper Lig table. From
season three the shape can move with the live coefficients. The full list is
[UEFA club competitions](uefa). The Süper Kupa has no European place.

**Registration.** Any non-Turkish nationality is foreign (no EU or EEA
exemption), and there is no labour-permit floor. Each league's domestic A-list
holds at most 28 slot-counted players: the Süper Lig at most 14 foreigners, at
most 10 senior foreigners and at least 14 Turkish players; 1. Lig at most 8
foreigners, at most 6 senior foreigners and at least 18 Turkish players. An
under-21 player takes no slot of any nationality (the 28 ceiling counts players
21+), while an under-21 foreigner stays in the 14 / 8 foreign totals. A foreign
player is senior when born before 1 January of the season's start year minus 23
(before 1 January 2003 in 2026/27). An over-cap signing lands unregistered with
`foreign_cap` or `senior_foreign_cap`, and repair at window close sheds excess
foreigners under both the total and senior foreign caps while keeping two
goalkeepers and the Turkish floors. 1. Lig league play enforces at most 6
foreigners on the pitch at once, checked on the starting eleven and at every
live substitution; the Süper Lig has no on-pitch cap. The cap relaxes only when
enforcing it would leave fewer than seven selectable players, and only by the
smallest amount needed. In Season 1 the Türkiye Kupası applies that cap to 1. Lig
clubs only and lets contracted seniors who are domestic-unlisted or over the
foreign or senior-foreign cap play; other ineligible rows and cup-tied players stay barred.
From Season 2 each club reads its own tier's A-list in the cup and the cap does
not apply. Windows run 30 June–12 September and 2 January–6 February. The detail
is [Registration and associations](registration).

**A known simplification.** The house yellow-card table stays (5 / 10 / 15).
The table order is the Turkish head-to-head chain above, not the house
goal-difference chain. Lower tiers below 1. Lig are cup stubs only. Grandfathered
Turkic / mavi kart extras, a young-domestic sub-floor and women's leagues are
out of scope ([DR-20261220-02](dr-20261220-02)).

### Greek place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Super League 1 (`GSL`) | — | — | 13–14 → Super League 2 |
| Super League 2 (`GSL2`) | 1–2 (next eligible) | — | none: the bottom four read `RELEGATED` only |

Super League 1 is a **14-club** league. Matchdays 1–26 are a double round-robin
(182 fixtures). When every one of those fixtures has been played — from an Auto
continue, a watched full time, or a save reopened after the last result — the
table **locks into three bands**, and the rest of the season is played inside
each band. Season one's clubs are AEK Athens, Aris, Asteras Tripolis,
Atromitos, Iraklis 1908, Kalamata, Kifisia, Levadiakos, OFI Crete, Olympiacos,
Panaitolikos, Panathinaikos, PAOK and Volos NFC.

| Band | Clubs | Extra matchdays | Points carried in |
|------|------:|----------------:|-------------------|
| 1–4 Championship | 4 | 6 (matchdays 27–32) | every regular-season point |
| 5–8 Europe | 4 | 6 (matchdays 27–32) | regular-season points halved and rounded up |
| 9–14 Relegation | 6 | 10 (matchdays 27–36) | every regular-season point |

That is 54 extra fixtures, 236 in the whole season. The Europe band starts on
`(regular points + 1) / 2`. A club on 31 points starts that band on 16. The lock
stores the points taken off (16 − 31 = −15) so a reload shows the same total.
The championship band decides the champion and the top European places. The
Europe band's winner finishes 5th overall. After the lock, places 1–4 always
sit above 5–8, and 5–8 always sit above 9–14, even when a relegation club has
more points after its extra games. 13th and 14th, the bottom two of the
relegation band, go straight down. There is no barrage match.

Real mode imports the 2026/27 regular-season dates and builds the split from
the live matchday-26 table. Generated mode builds the whole shape. A new season
clears the lock.

Super League 2 is **one** 16-club division (no north/south split), 30 matchdays,
double round-robin, and no league play-offs. The top two **eligible** clubs go
up. A reserve that finishes in a promotion place passes it down the eligible
order. The bottom four read `RELEGATED` only, because Gamma Ethniki is cup
stubs. The next season always opens with 16 clubs: two eligible clubs go up,
four leave at the floor, any reserve sent out because its senior came down also
leaves, and two clubs come down from Super League 1. Senior Gamma Ethniki stubs
fill the empty places (`refill = 4 +` the reserves sent out). A B team is never
one of the clubs promoted, and a B team is never added to refill the division.

**Reserve sides.** PAOK B, Olympiacos B and Asteras Tripolis B play in Super
League 2 with `reserve_of` pointing at their seniors. A reserve can be
relegated but never takes a promotion place, and it never enters the Greek
Football Cup. If its senior is relegated into Super League 2, the reserve
leaves the playable pyramid: it reads `RELEGATED · SENIOR ENTERED THE TIER`
and keeps its identity.

**Europe.** At frozen rank 12, 1st goes to the Champions League play-off
(champions path), 2nd to the Champions League third qualifying round (league
path), the Greek Football Cup winner to the Europa League play-off, and 3rd to
the Europa League second qualifying round. The Conference League second
qualifying main path goes to **5th** when the cup winner finished 1st–4th (that
5th is the Europe-band winner), and to **4th** when the cup winner finished
5th–14th. A Super League 2 or lower cup winner keeps the Europa League place.
The full list is [UEFA club competitions](uefa).

**Registration.** EU and EEA players are exempt, and Greece has no
labour-permit floor. Super League 1 lists at most 25 seniors, at most 8 non-EU
players, and at most 5 of those non-EU players may be senior. Super League 2
lists at most 5 non-EU players. A matchday sheet in either league, the cup or
the Super Cup holds at most 5 non-EU players. Windows run 1 July–11 September
and 2 January–5 February. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays (5 / 10 / 15).
The table order is the Greek head-to-head chain above, not the house
goal-difference chain. Gamma Ethniki is not a playable league. The real Greek
Cup's league phase, an on-pitch Greek under-21 rule, and a barrage decider are
out of scope.

### Czech place bands (2026/27)

| Competition | Automatic up | Barrage | Automatic down |
|-------------|-------------:|---------|----------------|
| Chance Liga (`CZ1`) | — | 14th and 15th | 16th → Chance Národní Liga |
| Chance Národní Liga (`CZ2`) | 1st eligible | 2nd and 3rd eligible | none: 15th–16th read `RELEGATED` only |

Chance Liga is a **16-club** league. Matchdays 1–30 are a double round-robin
(240 fixtures). When every one of those fixtures has been played, the table
**locks into three bands** (`cz1_split_lock`) and every point carries. Season
one's clubs are the 2026/27 sixteen: Baník Ostrava, Bohemians 1905, Hradec
Králové, Jablonec, Mladá Boleslav, Pardubice, Sigma Olomouc, Slavia Prague,
Slovácko, Slovan Liberec, Sparta Prague, Teplice, Viktoria Plzeň, Zbrojovka
Brno, Zlín and Artis Brno.

| Band | Clubs | Extra matchdays | Points carried in |
|------|------:|----------------:|-------------------|
| 1–6 Championship | 6 | 5 (matchdays 31–35) | every regular-season point |
| 7–10 Middle | 4 | none — locked at matchday 30 | every regular-season point |
| 11–16 Relegation | 6 | 5 (matchdays 31–35) | every regular-season point |

That is 30 extra fixtures, 270 in the whole season. In each six-club band the
top three host three matches and the bottom three host two. The championship
band decides the champion and the European places. After the lock, places 1–6
always sit above 7–10, and 7–10 always sit above 11–16, so a 35-match club
cannot finish above a 30-match one. 16th goes straight down. 14th plays Chance
Národní Liga's 3rd and 15th plays its 2nd: two legs, the Chance Liga club at
home in the second, aggregate then extra time then penalties, no away goals. A
Chance Liga-only save skips the barrages. Real mode uses the 2026/27 calendar;
generated mode builds the same shape. A new season clears the lock.

Chance Národní Liga is **one** 16-club division, 30 matchdays, double
round-robin, and no split. The first **eligible** club goes up. The next two
eligible clubs enter the barrages above. A reserve in a promotion or barrage
place passes it down the eligible order. The bottom two read `RELEGATED` only,
because ČFL and MSFL are cup stubs. The next season refills to 16 from senior
lower-tier stubs.

**Reserve sides.** Slavia Prague B and Baník Ostrava B play in Chance Národní
Liga with `reserve_of` pointing at their seniors. A reserve never takes a
promotion or barrage place, and it does not enter the MOL Cup. If it finishes
15th or 16th it reads `RELEGATED` and leaves the floor. If its senior is
relegated into Chance Národní Liga, the reserve leaves the playable pyramid and
reads `RELEGATED · SENIOR ENTERED THE TIER`.

**Europe.** At frozen rank 9, 1st goes to the Champions League league phase,
2nd to the Champions League third qualifying round (league path), the MOL Cup
winner to the Europa League play-off, 3rd to the Europa League second
qualifying round, and 4th to the Conference League second qualifying main path.
The five Czech stubs become real Chance Liga clubs, which closes the last
permanent Champions League league-phase stub. The full list is
[UEFA club competitions](uefa).

**Registration.** EU and EEA players are exempt, and Czechia has no
labour-permit floor. The domestic list is the standard 25, with no extra non-EU
cap on the list. A matchday in either league or the MOL Cup may have at most 5
non-EU players on the pitch at once. Windows run 21 June–8 September and
15 January–15 February. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays. The table order
is the Czech head-to-head chain above. ČFL and MSFL are not playable leagues.
The real 7th–10th prize bracket, fair-play and random-draw tiebreakers, and a
Czech Super Cup are out of scope ([DR-20261217-04](dr-20261217-04)).

### Austrian place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Austrian Bundesliga (`ABL`) | — | the Austrian Conference League play-off (Europe only) | 12th → 2. Liga |
| 2. Liga (`AL2`) | 1st eligible | — | none: 14th–16th read `RELEGATED` only |

The Austrian Bundesliga is a **12-club** league. Matchdays 1–22 are a double
round-robin (132 fixtures). When every one of those fixtures has been played,
the table **locks into two halves of six** (`abl_split_lock`). From 2026/27
every regular-season point carries over in full: the old rule that halved the
points at the split is abolished. Season one's clubs are the 2026/27 twelve:
Austria Lustenau, Austria Wien, Grazer AK, LASK, Rheindorf Altach, Rapid Wien,
Red Bull Salzburg, SV Ried, TSV Hartberg, Sturm Graz, Wolfsberger AC and WSG
Tirol.

| Band | Clubs | Extra matchdays | Points carried in |
|------|------:|----------------:|-------------------|
| 1–6 Championship Group | 6 | 10 (matchdays 23–32) | every regular-season point |
| 7–12 Qualification Group | 6 | 10 (matchdays 23–32) | every regular-season point |

Each band is a double round-robin: every pair meets twice more, once at each
ground. That is 60 extra fixtures, 192 in the whole season. The Championship
Group decides the champion and the direct European places. After the lock,
places 1–6 always sit above 7–12, even when a Qualification Group club has more
points. 12th, the bottom of the Qualification Group, goes straight down. Real
mode uses the 2026/27 calendar; generated mode builds the same shape. A new
season clears the lock.

**The Austrian Conference League play-off.** After matchday 32 and the ÖFB-Cup
final, a short bracket decides Austria's last Conference League place. It keeps
the real Bundesliga law — one club gets a bye to the final, a one-leg
semi-final, a two-leg final — but starts one Championship Group place lower than
the real league, because the game's rank-13 shape already sends 3rd straight
into the Conference League.

- The ÖFB-Cup winner takes the Europa League place and never plays in the
  play-off, whatever its finish or tier.
- **Final bye:** the best-placed Championship Group club from 4th down that is
  not the cup winner.
- **Semi-final (one leg):** the next Championship Group club against the
  best-placed Qualification Group club (7th, or 8th when 7th won the cup). The
  Qualification Group club hosts. Level after 90 minutes: extra time, then
  penalties.
- **Final (two legs):** the bye club hosts the first leg and the semi-final
  winner the second. Aggregate, then extra time, then penalties; no away goals.

| ÖFB-Cup winner finished | Semi-final (Qualification Group club hosts) | Final bye |
|-------------------------|---------------------------------------------|-----------|
| 1st–3rd | 5th v 7th | 4th |
| 4th | 6th v 7th | 5th |
| 5th | 6th v 7th | 4th |
| 6th | 5th v 7th | 4th |
| 7th | 5th v 8th | 4th |
| 8th–12th, a 2. Liga club or a stub | 5th v 7th | 4th |

The play-off field always reads this table. When the cup winner already holds a
direct place (1st–3rd), the cup's Europa League place passes down the table by
the usual cascade, and a play-off winner that already holds a place passes the
Conference League slot down the table in the same way; both are named on the
entrants reading. With UEFA off the play-off is not played and the band still
paints with a named reason, as in the Netherlands.

2. Liga is **one** 16-club division, 30 matchdays, double round-robin (240
fixtures), and no split. The first **eligible** club goes up. A reserve in the
promotion place passes it down the eligible order. 14th–16th read `RELEGATED`
only, because the Regionalliga is cup stubs. The next season always opens with
16 clubs. Senior Regionalliga `AUT-*` stubs fill the gaps:

`refill = seniors lost (the promoted club + bottom-three seniors) + reserve exits − seniors gained (the Bundesliga's 12th)`

A reserve exit is a reserve that finished in the bottom three, or one sent out
because its senior came down. In a plain season that is 1 + 3 − 1 = 3 new
stubs. The same Regionalliga stubs also fill the ÖFB-Cup's first round.

**Reserve sides.** FC Liefering (the reserve of Red Bull Salzburg), Rapid Wien
II, Sturm Graz II and Austria Wien II (Young Violets) play in 2. Liga with
`reserve_of` pointing at their seniors. A reserve never takes the promotion
place, and it does not enter the ÖFB-Cup. If it finishes 14th–16th it reads
`RELEGATED` and leaves the floor. If its senior is relegated into 2. Liga, the
reserve leaves the playable pyramid and reads
`RELEGATED · SENIOR ENTERED THE TIER`.

**Europe.** At frozen rank 13, 1st goes to the Champions League play-off
(champions path), 2nd to the Champions League second qualifying round (league
path), the ÖFB-Cup winner to the Europa League third qualifying main path, 3rd
to the Conference League second qualifying main path, and the play-off winner
to the second Conference League second qualifying main path place. The five
Austrian stubs become real Bundesliga clubs. Season one keeps the frozen
entrants; season two refills the same shape from the live table, cup and
play-off; from season three the shape can move with the live coefficients. The
full list is [UEFA club competitions](uefa).

**Registration.** EU and EEA players are exempt, and Austria has no
labour-permit floor. The domestic list is the standard 25, with no non-EU cap
on the list or on the pitch. Windows run 23 June–3 September and
3 January–8 February. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays. The table order
is the Austrian head-to-head chain above. The Regionalliga is not a playable
league. The voluntary *Österreichertopf* TV-money bonus, the pre-2026/27 points
halving (and its half-point tiebreak), an Austrian Supercup and women's leagues
are out of scope ([DR-20261221-02](dr-20261221-02)).

### Polish place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Ekstraklasa (`EKS`) | — | — | 16th–18th → I liga |
| I liga (`PL1`) | 1st–2nd | 3rd–6th (single-leg semi-finals + final, one place) | none: 16th–18th read `RELEGATED` only |

Ekstraklasa is an **18-club, 34-matchday** double round-robin with no split
(306 fixtures). Season one's clubs are the 2026/27 eighteen: Cracovia, GKS
Katowice, Górnik Zabrze, Jagiellonia Białystok, Korona Kielce, Lech Poznań,
Legia Warsaw, Motor Lublin, Piast Gliwice, Pogoń Szczecin, Radomiak Radom,
Raków Częstochowa, Śląsk Wrocław, Widzew Łódź, Wieczysta Kraków, Wisła
Kraków, Wisła Płock and Zagłębie Lubin. 16th–18th go down directly to I liga.

I liga is an **18-club, 34-matchday** double round-robin with no split (306
fixtures). 1st and 2nd go up automatically. 3rd–6th enter the promotion
play-offs for the third promotion place; the play-offs are skipped on an
Ekstraklasa-only save. The bottom three read `RELEGATED` only, because II liga
and III liga are cup stubs, and there are no reserve sides in either league.

**The I liga play-offs (`polish_playoff`).** Single-leg semi-finals: `3rd` hosts
`6th` and `4th` hosts `5th`, extra time then penalties. The Final is also a
single leg, hosted by the higher regular-season seed among the two semi-final
winners; extra time then penalties, and only the winner is promoted. Every tie
is drawn from the season seed and writes a synthetic report once settled.

Ekstraklasa ships **2 / 1 / 2** Europe at frozen rank 15: 1st to the Champions
League second qualifying round (champions path), 2nd to the Champions League
second qualifying round (league path), the Puchar Polski winner to the Europa
League third qualifying main path, and 3rd–4th to the Conference League second
qualifying main path. No `playoff` slot.

**A known simplification.** The game keeps the house yellow-card table. The
table order is the PZPN head-to-head chain above. II liga and III liga are not
playable leagues, and the *Młodzieżowiec* under-22 Polish-minutes scheme and
women's leagues are out of scope ([DR-20261221-01](dr-20261221-01)).

### Norwegian place bands (2026/27)

| Competition | Automatic up | Play-off / final | Automatic down |
|-------------|-------------:|------------------|----------------|
| Eliteserien (`ELS`) | — | 14th into the two-leg final | 15–16 → OBOS-ligaen |
| OBOS-ligaen (`OBO`) | 1–2 | 3rd–6th step-ladder; its winner into the two-leg final | none: 15th–16th read `RELEGATED` only |

Eliteserien is a **16-club** league on its real **March–November calendar
year**: 30 matchdays, a double round-robin (240 fixtures), and no split. Season
one's clubs are Aalesund, Bodø/Glimt, Brann, Fredrikstad, HamKam, IK Start,
KFUM Oslo, Kristiansund BK, Lillestrøm, Molde, Rosenborg, Sandefjord, Sarpsborg
08, Tromsø, Vålerenga and Viking. 15th and 16th go straight down. 14th enters
the two-leg promotion/relegation final. Real mode imports the 2026 calendar;
generated mode builds the same shape. A new season clears the tables and opens
the next calendar year.

OBOS-ligaen is **one** 16-club division, 30 matchdays, double round-robin, no
split, on the same March–November calendar. 1st and 2nd are promoted
automatically. 3rd–6th play a **single-leg step-ladder** inside the higher
place:

| Round | Tie |
|-------|-----|
| 1 | 5th hosts 6th |
| 2 | 4th hosts the round 1 winner |
| 3 | 3rd hosts the round 2 winner |

Every step-ladder tie is one leg, settled by extra time then penalties. The
round 3 winner meets Eliteserien's 14th in a **two-leg final**: the step-ladder
winner hosts the first leg and the Eliteserien club hosts the second. A level
aggregate plays extra time, then penalties; there are no away goals. The swap is
conditional — two up and two down when the Eliteserien club survives, three up
and three down when the OBOS-ligaen side wins — so both leagues stay at 16. A
save that runs Eliteserien only has no OBOS-ligaen entrant, so the step-ladder
and the final are not played. The bottom two read `RELEGATED` on a closed floor,
because PostNord-ligaen is cup stubs only. Neither league carries reserve B
teams.

**Europe.** At frozen rank 11, 1st goes to the Champions League play-off round
(champions path), 2nd to the Champions League third qualifying round (league
path), the NM Cupen winner to the Europa League play-off round, 3rd to the
Europa League second qualifying round, and 4th to the Conference League second
qualifying main path. The five Norwegian stubs become real Eliteserien clubs.
From season two the June rollover reads the most recently completed
calendar-year Eliteserien table and the May NM Cupen winner. The full list is
[UEFA club competitions](uefa).

**Registration.** Norway has no non-EU cap and no labour-permit floor; any
player trained abroad, EU and EEA nationals included, counts toward the quota
of 9 non-locally-trained players. The domestic A-list is the standard 25 with
at most 9 non-locally-trained players, so at least 16 places are Norwegian or
association-trained (or Norwegian club-trained); under-21 Norwegian-trained
players are slot-exempt above 25. An over-cap signing lands unregistered with
`non_local_cap` rather than being refused, and the club repairs itself at
window close while keeping two goalkeepers and its local floors. Windows run
30 January–31 March and 24 July–31 August. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays (5 / 10 / 15).
The table order is the NFF chain above, not the house goal-difference chain.
PostNord-ligaen is not a playable league, the OBOS-ligaen 14th-place 2.
divisjon barrage is out of scope, and there is no Norwegian Super Cup
(*Mesterfinalen* has been inactive since 2018)
([DR-20261219-01](dr-20261219-01)).

### Brazilian place bands (2026)

| Competition | Automatic up | Automatic down |
|-------------|-------------:|----------------|
| Brasileirão Série A | — | 17–20 → Série B |
| Brasileirão Série B | 1–4 | 17–20: `RELEGATED` only |

Série A sorts by points → wins → goal difference → goals for → name (the CBF
law). Four up, four down, a balance of four. Série B's bottom four read
`RELEGATED` with nowhere to go (Série C is out of scope)
([DR-20261204-01](dr-20261204-01)).

### Argentine place bands (2026)

| Competition | Automatic up | Automatic down |
|-------------|-------------:|----------------|
| Primera División (`APD`) | — | 2 → Primera Nacional |
| Primera Nacional (`APN`) | 2 | 4: `RELEGATED` only (bottom 2 per zone) |

The full 2026 AFA law, with the multi-table detail below.

**Primera División — two zones, two tournaments, three tables.** Thirty clubs sit
in **Zone A** and **Zone B** of fifteen. Each zone plays **Apertura** (first half)
and **Clausura** (second half): sixteen regular-season rounds each (fourteen
intra-zone, one interzonal derby, one other interzonal), then a **16-club
single-leg knockout** (top eight per zone: R16 → QF → SF → F, higher seed hosts
through the semi-final, neutral final) crowning two tournament champions. No
final between the Apertura and Clausura champions; the two are separate titles.

| Table | Matches | Decides |
|-------|--------:|---------|
| Apertura / Clausura | 16 + knockout | the two tournament champions |
| Annual Table | 32 combined regular-season | continental qualification and **1 direct relegation** (its bottom club) |
| Promedio (3-year) | season + 2 prior | the **2nd direct relegation** (its bottom club) |

- Exactly **two** clubs relegate every season. If the same club is bottom of both
  the Annual Table and the Promedio, the **next-lowest Annual Table** club
  relegates, so the count is still two.
- The Promedio divides points by matches played across the current season plus the
  two before it. Season one seeds the **2024 and 2025 points and matches played**
  per club as frozen priors; later seasons read the archived totals.

**Primera Nacional — two zones, a Final and a Reducido.** Thirty-six clubs in two
eighteen-club zones, 34 matchdays each. The two **zone winners** meet in a
one-match **neutral Final** for **Promotion #1**. The Final loser plus places
2nd–8th from each zone (**15 clubs**) play the **Reducido** knockout bracket for
**Promotion #2**. The bottom two per zone (four total) read `RELEGATED` only.
Membership sends exactly **two up** (`APN`) and **two down** (`APD`).

A save running both Argentine tiers swaps 2 up / 2 down. A save running only one
marks the deepest tier's bottom `RELEGATED`, exactly as the National League and
La Liga 2 do.

### Colombian, Uruguayan, Ecuadorian and Chilean place bands (2026)

| Competition | Clubs | Automatic up | Automatic down |
|-------------|------:|-------------:|----------------|
| Categoría Primera A (`CPA`) | 20 | — | bottom 2 → Primera B |
| Categoría Primera B (`CPB`) | 16 | 1–2 | none (closed floor) |
| Primera División, Uruguay (`URU1`) | 16 | — | bottom 2 → Segunda |
| Segunda División, Uruguay (`URU2`) | 14 | 1–2 | none (closed floor) |
| LigaPro Serie A (`ECU1`) | 16 | — | bottom 2 → Serie B |
| LigaPro Serie B (`ECU2`) | 10 | 1–2 | none (closed floor) |
| Primera División, Chile (`CHI1`) | 16 | — | bottom 2 → Primera B |
| Primera B, Chile (`CHI2`) | 16 | 1–2 | none (closed floor) |

Each league is one straight double round robin on the house table order, from
late January or February to late November or early December. The real
Apertura/Clausura tournaments, title play-offs and relegation averages are
simplified away. A save running both tiers of a nation swaps two up and two
down. A save running only one tier swaps nothing. Primera A opens on 25 January
2026; the others open between 1 February and 28 March
([DR-20261222-05](dr-20261222-05)).

### Australian place bands (2026/27)

| Competition | Clubs | Promotion / Relegation | Finals Series |
|-------------|------:|------------------------|---------------|
| A-League Men (`ALM`) | 12 | **Closed league** (no promotion, relegation, floor drop, or play-out) | Top 6 (1st–2nd SF bye; 3rd–6th EF) |

- **12 clubs (`closed: true`):** 10 Australian clubs plus New Zealand's
  Wellington Phoenix and Auckland FC. Western United's participation was
  terminated on 10 August 2026 and is not seeded ([DR-20261222-03](dr-20261222-03)).
- **26-match regular season:** Season 1 (`real` mode) uses the 2026/27 ESPN
  `aus.1` schedule (156 matches across 28 matchweeks, 16 October 2026 – late
  April 2027). Generated seasons (Season 2+) play a 22-round double round-robin
  plus 4 rounds from a fresh deterministic Berger rotation seeded from
  `(save_seed + season_index * 7919 + 409)` so every club plays **4 distinct
  opponents** a third time (never 4×) with an exact 2 home + 2 away split
  (**13 home, 13 away** total).
- **12-step ladder tiebreak order:**
  1. Points (desc)
  2. Overall goal difference (desc)
  3. Overall goals scored (desc)
  4. Overall wins (desc)
  5. Head-to-head points among tied clubs (desc)
  6. Head-to-head goal difference among tied clubs (desc)
  7. Fewest Fair Play points (asc)
  8. Away goal difference (desc)
  9. Away goals per away match (desc; exact integer cross-multiplication `a_gf * b_played > b_gf * a_played`, `0` played = `0`)
  10. Home goal difference (desc)
  11. Home goals per home match (desc; same exact integer cross-multiplication)
  12. Deterministic seeded drawing of lots (`save_seed | season_index | "ALM_LOTS" | club_id`)
  - H2H (steps 5–6) activates once every pair in the tied group has played at
    least twice (all 2 or 3 regular-season meetings count); otherwise sorting
    skips straight to step 7.
  - **Fair Play scoring** (played regular-season `ALM` fixtures only, `stage == ''`):
    direct yellow card = **1 pt**; second-yellow dismissal = **3 pts** total
    (replacing the two yellows); straight red card = **4 pts**.
- **Live May–June Finals Series & dual honours:** Regular-season 1st place wins
  the **Premiers** Plate. The top six enter three live, calendar-scheduled
  knockout rounds (watchable via `WATCH`/`AUTO` and Teams of Interest; excluded
  from `league_table` and regular-season tiebreaks):
  - **Elimination Finals (`FINALS_EF`, single leg, mid-May):** 3rd hosts 6th;
    4th hosts 5th.
  - **Semi-Finals (`FINALS_SF`, two legs, late May):** 1st vs lowest-ranked EF
    winner; 2nd vs highest-ranked EF winner; higher regular-season seed hosts
    Leg 2; **no away goals**; extra time (2×15) then penalties after Leg 2 if
    aggregate is level.
  - **Grand Final (`FINALS_GF`, single leg, 5–6 June):** higher regular-season
    placed finalist hosts; extra time then penalties. Winner is crowned
    **Champions** and earns a 20% Champions bonus on top of the regular-season
    league prize pool.
  - **Finals cards:** Regular-season yellow accumulation resets entering the
    Finals Series; unserved regular-season bans still carry in. A straight red
    or second yellow in Finals bans 1 Finals match (unserved bans carry to next
    season's `ALM` opener).
- **Asian places (live, [AFC Continental Competitions](afc),
  [DR-20261223-02](dr-20261223-02)):** Highest eligible Australian club on the
  `ALM` regular-season ladder → **ACL Elite league stage (`ACLE`)**; next
  eligible → **ACL Elite preliminary stage (`ACLE PS`**, formerly painted
  `ACLE PO`**)**; Australia Cup winner → **ACL Two group stage (`ACL2`)**. The
  2026/27 ladder feeds the AFC 2027/28 field, drawn on 1 August 2027. If an eligible Australian `ALM` club wins the Australia Cup
  and is already 1st- or 2nd-eligible (or if `AUC` is turned off), `ACL2` passes
  down to the 3rd-highest eligible Australian club on the ladder. If a
  lower-league stub wins `AUC`, that stub holds `ACL2` directly (no pass-down).
  **Wellington Phoenix and Auckland FC are never eligible for AFC places** (they
  remain eligible for Premiers, Finals Series and Champions).

### Japanese place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| J1 League (`J1L`) | — | — | 18th–20th → J2 League |
| J2 League (`J2L`) | 1st–2nd | 3rd–6th (single-match semi-finals + final, one place, higher seed goes through on a draw) | none: 18th–20th read `RELEGATED` only |

J1 League is a **20-club, 38-matchday** double round-robin with no split (380
fixtures). Season one runs from 7 August 2026 to 6 June 2027 with a winter
break after 19 December (back on 13 February). Season one's clubs are the
2026/27 twenty: Avispa Fukuoka, Cerezo Osaka, Fagiano Okayama, FC Machida
Zelvia, FC Tokyo, Gamba Osaka, JEF United Chiba, Kashima Antlers, Kashiwa
Reysol, Kawasaki Frontale, Kyoto Sanga, Mito HollyHock, Nagoya Grampus,
Sanfrecce Hiroshima, Shimizu S-Pulse, Tokyo Verdy, Urawa Red Diamonds,
V-Varen Nagasaki, Vissel Kobe and Yokohama F. Marinos. 18th–20th go down
directly to J2 ([DR-20261222-07](dr-20261222-07)).

J2 League is a **20-club, 38-matchday** double round-robin with no split (380
fixtures), from 8 August 2026 to 23 May 2027 with a winter break after 13
December (back on 20 February). Season one's clubs are Albirex Niigata,
Blaublitz Akita, Kataller Toyama, Hokkaido Consadole Sapporo, Fujieda MYFC, FC Imabari,
Iwaki FC, Júbilo Iwata, Montedio Yamagata, Oita Trinita, RB Omiya Ardija,
Sagan Tosu, Shonan Bellmare, Tegevajaro Miyazaki, Tochigi City, Tokushima
Vortis, Vanraure Hachinohe, Vegalta Sendai, Ventforet Kofu and Yokohama FC.
1st and 2nd go up automatically and 3rd–6th play for the third place. The
bottom three read `RELEGATED` only, because J3 is cup stubs. Neither league
carries reserve sides.

- **Table order (J1 and J2):**
  1. Points
  2. Goal difference
  3. Goals scored
  4. Head-to-head among the tied clubs: points, then goal difference, then
     goals scored
  5. Fewest disciplinary points
  6. A seeded drawing of lots (`save_seed | season_index | "J1L_LOTS"` or
     `"J2L_LOTS" | club_id`)
  - **Disciplinary points** (league matches only): yellow card 1; sending-off
    for a second yellow 3 in total (replacing the two yellows); straight red 3;
    yellow then straight red 4.
- **The J1 Promotion Play-offs (`japan_playoff`).** Single-match semi-finals:
  3rd hosts 6th and 4th hosts 5th. The final is one match hosted by the
  higher-placed of the two winners. Every match is 90 minutes only: **if it is
  level after 90 minutes, the club that finished higher in J2 goes through** —
  no extra time and no penalties. Only the winner is promoted. Season one dates:
  semi-finals 30 May 2027, final 5 June 2027 (later seasons keep the
  month-days). The play-offs are skipped on a J1-only save. Club licensing is
  out of scope, so every 3rd–6th club is eligible.
- **Asian places (live, [AFC Continental Competitions](afc),
  [DR-20261223-02](dr-20261223-02)).** The J1 table paints the places the
  fixed 2026/27 AFC table gives Japan; the finished 2026/27 J1 feeds the AFC
  2027/28 field, drawn on 1 August 2027:
  - J1 1st–4th → **ACL Elite league stage (`ACLE`)**
  - J1 5th → **ACL Elite preliminary stage (`ACLE PS`)**; a club that loses
    there drops to ACL Two, so the band reads `ACLE PS / ACL2`
  - Emperor's Cup winner → **ACL Two group stage (`ACL2`)**. A cup winner
    already in J1's top five passes this place to J1 6th; a stub winner keeps
    it. With the Emperor's Cup off, J1 6th takes it.
  - This replaces the display-only 1st–3rd / 4th / cup bands of
    [DR-20261222-07](dr-20261222-07).
- **A known simplification.** J3 is not a playable league, the Japanese Super
  Cup and the early-2026 bridge tournament are left out, and club-licence
  refusals never change who goes up or down.

### South Korean place bands (2026)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| K League 1 (`KL1`) | — | 11th v `KL2` 2nd; 10th v the `KL2` ladder winner (both two legs) | 12th → K League 2 |
| K League 2 (`KL2`) | 1st | 2nd into a cross-tier play-off; 3rd–5th single-match ladder, its winner into the other | none (closed floor) |

K League 1 is a **12-club, 38-matchday 33+5 split**
([DR-20261222-08](dr-20261222-08)). Matchdays 1–33 are a triple round-robin
(198 fixtures; every pair meets three times, and every club plays 16H/17A or
17H/16A). When every pre-split fixture has played, the top six (**Final A**)
and bottom six (**Final B**) **lock**, and matchdays 34–38 are a five-round
circle inside each half. The home side of a post-split pair is the club that
hosted only once before the split. Points and goals carry over intact.
Final A always ranks 1st–6th and Final B 7th–12th, so 7th can have more
points than 6th and still stay below it. This reuses the Scottish split lock
(§Scottish place bands). Season one's clubs are the 2026 twelve: Bucheon FC
1995, Daejeon Hana Citizen, FC Anyang, FC Seoul, Gangwon FC, Gimcheon Sangmu,
Gwangju FC, Incheon United, Jeju SK, Jeonbuk Hyundai Motors, Pohang Steelers
and Ulsan HD.

K League 2 is a **14-club, 39-matchday triple round-robin** (273 fixtures; every
club plays 19H/20A or 20H/19A). Season one's clubs are the 2026 K League 2
field without its three 2026 newcomers (Gimhae FC 2008, Yongin FC and Paju
Frontier, which become cup stubs): Ansan Greeners, Busan IPark, Cheonan City,
Chungbuk Cheongju, Chungnam Asan, Daegu FC, Gimpo FC, Gyeongnam FC, Hwaseong
FC, Jeonnam Dragons, Seongnam FC, Seoul E-Land, Suwon FC and Suwon Samsung
Bluewings. The floor is **closed**: K3 and K4 are cup stubs, so no K League 2
club goes down and nobody reads `RELEGATED`.

- **Table order (K League 1 and K League 2) — goals scored first:**
  1. Points
  2. **Goals scored**
  3. Goal difference
  4. Wins
  5. Head-to-head among the tied clubs: points, then goals scored, then goal
     difference — used only once every pair in the tied group has met the same
     number of times at home and away (split games count); until then the later
     step decides
  6. Club name (alphabetical; no drawing of lots)
  - The Rules screen says so in one line: "Level on points? Goals scored
    decides before goal difference."
- **Gimcheon Sangmu** is an ordinary club: it can go down, come up and hold an
  Asian place like anyone else.
- **The K League 2 ladder (`korea_playoff`).** Round 1: 4th hosts 5th. Round 2:
  3rd hosts the round 1 winner. Single matches of 90 minutes: **if level, the
  higher-placed club goes through** — no extra time, no penalties.
- **The two cross-tier play-offs.**

  | Tie | K League 1 club | K League 2 club |
  |-----|-----------------|-----------------|
  | A | 11th | 2nd |
  | B | 10th | K League 2 ladder winner |

  Each is two legs: the K League 2 club hosts the first leg (2 December), the
  K League 1 club the second (5 December). No away goals; a level aggregate
  plays extra time, then penalties. If the K League 2 club wins it goes up and
  the K League 1 club goes down; otherwise both stay. Both leagues therefore
  stay at 12 and 14. In both ties **each club may name at most 4 foreign
  players**, the K League 2 limit ([Registration and associations](registration)).
  A save that runs K League 1 only marks 12th `RELEGATED` and plays no
  play-offs.
- **Asian places (live, [AFC Continental Competitions](afc),
  [DR-20261223-02](dr-20261223-02)).** The K League 1 table paints the places
  the fixed 2026/27 AFC table gives Korea. A calendar-year season feeds the
  **following** autumn: the 2026 table feeds the AFC 2027/28 field, drawn on
  1 August 2027, because the 2026/27 AFC season started in August 2026.
  - K League 1 1st–3rd → **ACL Elite league stage (`ACLE`)**
  - K League 1 4th → **ACL Elite preliminary stage (`ACLE PS`)**
  - Korea Cup winner → **ACL Two group stage (`ACL2`)**. A cup winner already
    in K League 1's top four passes this place to 5th; a stub winner keeps it.
    With the Korea Cup off, 5th takes it.
  - This replaces the display-only 1st–2nd / 3rd / cup bands of
    [DR-20261222-08](dr-20261222-08).
- **A known simplification.** The one-off growth of K League 1 to 14 clubs
  (2027) and of K League 2 to 17 (2026) is left out, as are Gimcheon Sangmu's
  military and relocation rules, playable K3 and K4, the under-22 matchday
  rules and a Korean Super Cup.

### Danish place bands (2026/27)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| 3F Superliga (`DSL`) | — | European play-off (single leg; dynamic host and guest) | 11th–12th → Betinia Liga (linked tier inactive: `RELEGATED · LINKED TIER INACTIVE`) |
| Betinia Liga (`DSL2`) | 1st–2nd | — | none: 11th–12th read `RELEGATED` only (closed floor) |

The 3F Superliga is a **12-club** league ([DR-20261223-01](dr-20261223-01)).
Matchdays 1–22 are a double round-robin (132 fixtures). When every one of those
fixtures has been played, the table **locks into two halves of six**
(`dsl_split_lock`) — Championship (1–6) and Qualification (7–12) — and every
point, goal difference, goals scored and away goals scored carries over in
full. Each half plays a double round-robin for 10 more matchdays (23–32): 60
more fixtures, 192 in all. After the lock, places 1–6 always sit above 7–12,
even when a Qualification Group club has more points. 11th and 12th relegate
directly to `DSL2` with no relegation play-off; on a `DSL`-only save they keep
membership and read `RELEGATED · LINKED TIER INACTIVE` on the Rules screen. Real
mode uses the 2026/27 calendar from **24 July 2026 to 30 May 2027**, with a
winter break after matchday 17 (early December); generated mode builds the same
shape. A new season clears the lock. Season one's clubs are the 2026/27 twelve:
AC Horsens, AGF, Brøndby, Copenhagen, Lyngby, Midtjylland, Nordsjælland, OB,
Randers, Silkeborg, Sønderjyske and Viborg.

| Band | Clubs | Extra matchdays | Points carried in |
|------|------:|----------------:|-------------------|
| 1–6 Championship | 6 | 10 (matchdays 23–32) | every regular-season point |
| 7–12 Qualification | 6 | 10 (matchdays 23–32) | every regular-season point |

Betinia Liga is a **12-club** league on the same shape: 22-matchday double
round-robin, a split after matchday 22 (`dsl2_split_lock`) into Promotion (1–6)
and Relegation (7–12) halves of six, then a 10-matchday double round-robin in
each half with every point and goal carried over (192 fixtures in all). The
final order is band-locked (1–6 always above 7–12). 1st and 2nd promote directly
to `DSL`. 11th and 12th read `RELEGATED` only — the **closed floor**, because
the 2nd Division is cup stubs with no membership change or refill. There are no
play-offs and no reserve B-teams. Season one's clubs are the 2026/27 twelve:
AaB, AB, Aarhus Fremad, Esbjerg fB, FC Fredericia, HB Køge, Hillerød, Hobro,
Hvidovre, Kolding, Vejle and Vendsyssel.

**Split dividers are per competition.** A split lock looks up by
`competition_id`, so `ABL`, `DSL` and `DSL2` never collide. Before the lock:
`CHAMPIONSHIP / QUALIFICATION SPLIT AFTER MD 22` on `DSL` and `PROMOTION /
RELEGATION SPLIT AFTER MD 22` on `DSL2`. After the lock: `CHAMPIONSHIP (1–6) /
QUALIFICATION (7–12)` and `PROMOTION (1–6) / RELEGATION (7–12)`.

**The Danish European play-off (`europe_playoff_den`).** Settled at season end
after `DSL` matchday 32 and the DBU Pokalen final, whenever `uefa == "on"` and
Denmark's live `season + 1` UEFA access binding carries a `playoff` slot (frozen
rank 16, or live ranks 13 and 6 — the same hook as the Netherlands and Austria).

- If `uefa == "off"`, record as skipped: `not played — UEFA OFF`.
- If Denmark moves in season 3+ to a live rank whose bundle carries no `playoff`
  slot (such as rank 15 or 17), record as skipped: `not played — NO CONTINENTAL
  SLOT AT THIS RANK`, and fill every Conference League berth straight from the
  league table.
- If another association without a domestic European play-off moves into rank
  16, it fills that slot from its own league table.
- **Pairing rule (every rank, every cup outcome):**
  1. Resolve Denmark's non-play-off European slots from the live `season + 1`
     access binding in `UCL → UEL → UECL` order (using the live DBU Pokalen
     winner for the cup slot, or the league cascade if the cup is off or its
     winner already holds a higher place) to build the set `taken`.
  2. **Host:** the highest-placed Championship-round club (1st–6th) not in
     `taken`.
  3. **Guest:** the highest-placed Qualification-round club (7th–12th) not in
     `taken` — **7th normally, or 8th if 7th won the DBU Pokalen**, so the cup
     winner is never double-entered.
  4. **Format:** a single leg at the host's ground, extra time then penalties.
     The winner takes the `UECL Q2MP` `playoff` berth.
  5. **Walkover:** if all six Championship-round clubs are already in `taken`,
     the Qualification-round entrant takes the `UECL Q2MP` berth with no match
     played (`walkover: true`, `skipped: false`, `winner_club_id = guest`, text
     `<Club> took the Conference League play-off by walkover`).

At frozen rank 16 (`UCL Q2CH = 1st`, `UEL Q2 = DBP`, `UECL Q2MP = 2nd + play-off
winner`):

| `DBP` winner finished | `UCL Q2CH` | `UEL Q2` | `UECL Q2MP #0` | Play-off (single leg, host first) |
|---|---|---|---|---|
| 1st | 1st | 2nd (cascade) | 3rd | **4th vs 7th** |
| 2nd | 1st | 2nd (`DBP`) | 3rd | **4th vs 7th** |
| 3rd | 1st | 3rd (`DBP`) | 2nd | **4th vs 7th** |
| 4th, 5th or 6th | 1st | cup winner (`DBP`) | 2nd | **3rd vs 7th** |
| 7th | 1st | 7th (`DBP`) | 2nd | **3rd vs 8th** |
| 8th–12th, `DSL2` or stub | 1st | cup winner (`DBP`) | 2nd | **3rd vs 7th** |
| `DBP` off (cups disabled) | 1st | 2nd (fallback) | 3rd | **4th vs 7th** |

**Non-contiguous Superliga table bands.** Paint `1st` (`UCL`), `2nd` (`UECL`),
**`3rd` and `7th`** (`ECL PLAY-OFF`, shifting dynamically to `4th` if `DBP` is
off or won by 1st–3rd, and to `8th` if won by 7th), and `11th–12th` (`REL`), so
4th–6th are never mislabelled as play-off places. Play-off results display in
the End-of-Season Podium and the Rules what-if sheet; there is no separate
orphan screen.

**Europe.** At frozen rank 16, 1st goes to the Champions League second
qualifying round (champions path), the DBU Pokalen winner to the Europa League
second qualifying round, 2nd to the Conference League second qualifying main
path, and the play-off winner to the second Conference League second qualifying
main path place (a `playoff` slot). The four `DEN` UEFA stubs (AGF, Midtjylland,
Nordsjælland, Copenhagen) become real Superliga clubs, which keeps the access
list's entrant counts unchanged. Season one keeps the frozen 2026/27 entrants;
season two refills from the live table, cup and play-off; from season three the
shape can move with the live coefficients. The full list is
[UEFA club competitions](uefa).

**Registration.** EU and EEA players are exempt, and Denmark has no
labour-permit floor. The domestic list is the standard 25, with no foreign or
non-EU cap on the list or on the pitch. Transfer windows run 15 June–2 September
and 2 January–2 February. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays. The table order
is the Danish chain above (points, goal difference, goals scored, total away
goals scored, club name). The 2nd Division and below are cup stubs only, the
real 104-club cup size and regional pre-qualifying are not played, the deciding
play-off match for exact league ties is omitted, and there is no Danish Super
Cup or women's Kvindeligaen ([DR-20261223-01](dr-20261223-01)).

### Swedish place bands (2026)

| Competition | Automatic up | Play-off | Automatic down |
|-------------|-------------:|----------|----------------|
| Allsvenskan (`ASV`) | — | 14th into the two-leg play-off final | 15th–16th → Superettan (linked tier inactive: `RELEGATED · LINKED TIER INACTIVE`) |
| Superettan (`SUP`) | 1st–2nd | 3rd v 4th two-leg Stage 1; its winner into the final | none: 15th–16th read `RELEGATED` only (closed floor) |

Allsvenskan is a **16-club** league on its real **April–November calendar
year**: 30 matchdays, a double round-robin (240 fixtures), no split, and a
named bench of 9 (5 substitutions in 3 stoppages). Season one's clubs are the
2026 sixteen: AIK, BK Häcken, Degerfors IF, Djurgårdens IF, IF Elfsborg, GAIS,
IFK Göteborg, Halmstads BK, Hammarby IF, Kalmar FF, Malmö FF, Mjällby AIF,
Örgryte IS, IK Sirius, Västerås SK and IF Brommapojkarna. 15th and 16th go
straight down. 14th enters the play-off final. On an `ASV`-only save 15th and
16th keep their membership and read `RELEGATED · LINKED TIER INACTIVE` on the
Rules screen. Real mode imports the 2026 calendar; generated mode builds the
same shape. A new season clears the tables and opens the next calendar year
(§Swedish calendar-year cycle (Sweden)).

Superettan is **one** 16-club division on the same shape, calendar and bench.
1st and 2nd are promoted automatically. 15th and 16th read `RELEGATED` only —
the **closed floor**, because Ettan is cup stubs with no membership change or
refill. There are no reserve B-teams. Season one's clubs are the 2026 sixteen:
Falkenbergs FF, GIF Sundsvall, Helsingborgs IF, IFK Norrköping, IFK Värnamo, IK
Brage, IK Oddevold, Landskrona BoIS, Ljungskile SK, Nordic United FC, Norrby IF,
Sandvikens IF, Varbergs BoIS, Örebro SK, Östers IF and Östersunds FK.

**The two-stage play-off (`sweden_playoff`).** Played after matchday 30 of both
leagues, before the December rollover:

| Stage | Tie | Leg 1 host | Leg 2 host |
|-------|-----|------------|------------|
| 1 (preliminary) | `SUP` 3rd v `SUP` 4th | 4th | 3rd |
| 2 (final) | Stage 1 winner v `ASV` 14th | the Superettan side | the Allsvenskan side |

Each tie is decided on aggregate with no away goals; a level aggregate plays
extra time in leg 2, then penalties. The final's winner plays in Allsvenskan
next season, so the swap is conditional — two up and two down when the
Allsvenskan club wins, three up and three down when the Superettan side wins —
and both leagues stay at 16. On an `ASV`-only save there is no Superettan
entrant, so neither stage is played and `ASV` 14th stays up. Play-off state is
written as each leg settles and survives save and load.

**Europe.** At frozen rank 20, 1st goes to the Champions League second
qualifying round (champions path), the Svenska Cupen winner to the Europa
League second qualifying round, and 2nd and 3rd to the Conference League
second qualifying main path. The four Swedish stubs (Mjällby AIF, Hammarby IF,
GAIS and IFK Göteborg) become real Allsvenskan clubs in those same slots. A cup
winner already placed passes the place down the table by the standard cascade:

| `SVC` winner finished | `UCL Q2CH` | `UEL Q2` | `UECL Q2MP` |
|---|---|---|---|
| 1st | 1st | 2nd (cascade) | 3rd, 4th |
| 2nd | 1st | 2nd (`SVC`) | 3rd, 4th |
| 3rd | 1st | 3rd (`SVC`) | 2nd, 4th |
| 4th–16th, `SUP` or stub | 1st | cup winner (`SVC`) | 2nd, 3rd |
| `SVC` off (cups disabled) | 1st | 2nd (fallback) | 3rd, 4th |

From season two the June rollover reads the most recently completed
calendar-year Allsvenskan table and the May Svenska Cupen winner. The full list
is [UEFA club competitions](uefa).

**Registration.** The domestic list is the standard EU/EEA 25 with no foreign or
non-EU cap and no labour-permit floor. The SvFF *hemmafostrade* rule applies to
the **matchday squad** instead: at least half homegrown (a strict majority when
odd) and at most 9 non-homegrown players named. Windows run 29 January–25 March
and 7 July–31 August. The detail is
[Registration and associations](registration).

**A known simplification.** The house yellow-card table stays. The table order
is the SvFF chain above. Ettan and below are cup stubs only, the Ettan v
Superettan 13th/14th play-off is not played, the deciding play-off match for
exact league ties is omitted, Svenska Cupen's winter group stage is deferred,
and there is no Swedish Super Cup or women's Damallsvenskan
([DR-20261223-03](dr-20261223-03)).

### The play-offs

A bracket is named by `playoff_format` and drawn from the places right under the
automatic promotion places:

| Format | Shape |
|--------|-------|
| `six_two_leg` (Championship) | one-leg eliminators 5v8 and 6v7 at the higher place, two-leg semi-finals for 3rd and 4th (the higher place hosts the second leg), one-off final |
| `four_two_leg` (League One, League Two) | two-leg semi-finals 3v6 and 4v5, one-off final |
| `scottish_lower_playoff` (League One, League Two) | four-club two-leg cross-tier bracket: upper 9th (#1) v lower 4th (#4) and lower 2nd (#2) v lower 3rd (#3), the lower seed hosting leg 1; two-leg final, the higher seed hosting leg 2; aggregate, then extra time, then penalties, no away goals; a lower-tier win swaps one club each way, an upper-9th win swaps none; skipped when either tier is inactive |
| `six_one_leg` (National League) | one-leg eliminators 5v6 and 4v7, one-leg semi-finals, one-off final |
| `serie_b_six` (Serie B) | one-leg preliminaries 5v8 and 6v7 at the higher place, two-leg semi-finals for 3rd and 4th, two-leg final |
| `serie_c_twelve` (Serie C) | cross-group: 12 eligible seeds (2nd–5th of each group) sorted by group position then points, goal difference, goals scored, group letter, club id; seeds 1–4 bye to the quarter-finals; round 1 5v12, 6v11, 7v10, 8v9; quarter-finals and semi-finals pair highest v lowest; final last two; every round two legs (higher seed hosts the second leg), aggregate → extra time → higher seed, no penalties; only the final winner is promoted |
| `segunda_four_two_leg` (La Liga 2) | two-leg semi-finals 3v6 and 4v5, two-leg final, no penalties: a level tie after extra time goes to the higher league place |
| `primera_fed_eight` (Primera Federación) | cross-group: the 2nd–5th of each group (8 clubs) into two-leg ties, one from each half of the eligible order, two-leg final, no penalties: a level tie after extra time goes to the higher league place |
| `segunda_fed_twenty` (Segunda Federación) | cross-group: the 2nd–5th of each group (20 clubs) into two-leg ties, one from each half of the eligible order, two-leg final, no penalties: a level tie after extra time goes to the higher league place |
| `segunda_fed_permanence` (Segunda Federación) | the four worst 13th-placed clubs into two-leg ties, two-leg final, no penalties: a level tie after extra time goes to the higher regular-season place; two more relegations |
| `belgium_playoff` (Challenger Pro League) | two-leg semi-finals 2nd v 5th and 3rd v 4th of the eligible order, then a two-leg final; the higher regular-season place hosts the second leg; a level aggregate goes to extra time, then penalties; only the final winner is promoted |
| `norway_step_ladder` (OBOS-ligaen) | one-leg step-ladder 5v6 at the 5th, then the winner at the 4th, then the winner at the 3rd, extra time then penalties; the round 3 winner meets Eliteserien's 14th in a two-leg final, the step-ladder winner hosting the first leg; aggregate, then extra time, then penalties, no away goals; the final is not played on an Eliteserien-only save |
| `sweden_playoff` (Superettan) | two-leg Stage 1 between 3rd and 4th, 4th hosting the first leg; its winner meets Allsvenskan's 14th in a two-leg final, the Superettan side hosting the first leg; aggregate, then extra time, then penalties, no away goals; not played on an Allsvenskan-only save |
| `polish_playoff` (I liga) | single-leg semi-finals 3rd v 6th and 4th v 5th at the higher place, then a single-leg final hosted by the higher regular-season seed among the two winners; extra time then penalties; only the final winner is promoted |

- The better-placed club hosts a one-leg match and the second leg of a tie.
- A level tie goes to extra time (half an hour at a third of the fixture's own
  expected goals) and then to penalties, by the same shootout the Relegation
  uses. Three brackets are exceptions. Serie B's preliminaries settle level
  games on the higher league place, and a level semi-final goes to the higher
  place after points and goal difference; only a final between two clubs that
  finished the league on equal points goes to extra time and penalties. Serie
  C's `serie_c_twelve` never takes penalties: a level aggregate goes to extra
  time, then the higher seed advances. Spain's
  bracket never takes penalties: a level tie goes to extra time, and then the
  higher regular-season place wins.
- Serie C's per-group play-outs settle on aggregate only: a level aggregate
  keeps the higher-placed club up, with no extra time and no penalties, and
  there is no point-gap skip. Each group's 16th plays 19th and 17th plays 18th
  over two legs; the higher-placed club hosts the second leg ([DR-20261225-19](dr-20261225-19)).
- Every leg is drawn from the save's seed with the season's own Poisson model,
  so a save settles its brackets the same way every time. A play-off leg is not
  a league fixture and never joins a league table; once the tie is settled it
  does however write a full synthetic match report, the same kind a league or
  cup fixture gets — goals, assists, cards, injuries, player lines and absences,
  with extra-time goals stamped after 90. See Synthetic reports below.
- A bracket is settled only when its tier and the tier above it are both
  playing; a play-off with nowhere to promote is not played.

### Membership swap

When every active calendar is played, each adjacent active pair swaps: the tier
below sends its automatic promotions plus the play-off winner up, and the tier
above sends exactly its relegation places down. The counts match by
construction, so no tier grows or shrinks. The season's own fixtures and table
rows stay with the competition that was played — only who belongs where moves.
The five membership and access facts are named and proved in
[Season geometry constraints](season-geometry-constraints).

The deepest active tier keeps its drop: with no tier below it there is nowhere
to go, so the National League's bottom four, Serie D's bottom two per group when
Italy runs through the fourth tier (and Serie C's bottom when `SD` is inactive),
and Segunda Federación's bottom when Spain runs through the fourth tier, simply
read `RELEGATED`. That kept membership
is `C-GEOM-03`, and the equal-size swap is `C-GEOM-04`, in
[Season geometry constraints](season-geometry-constraints).

**Italy's four-tier swaps.** `SA` ↔ `SB` swaps 3↔3; when `SC3` is active,
`SB` ↔ `SC3` swaps 4↔4 (three Serie C group winners plus the `serie_c_twelve`
winner against Serie B's 18–20 plus the play-out loser) and `SC3` ↔ `SD` swaps
9↔9 (each Serie D group winner against Serie C's three 20th-placed clubs plus
the six play-out losers). A link runs only when both tiers are active, and each
pair swaps equal sizes including a U23 replacement promotion. The applied links
and the six Serie C play-out ties are stored in the settle payload, so a
reopened save reads the same answer and never applies a swap twice
([DR-20261225-19](dr-20261225-19)).

**Swiss swaps and the Barrage.** When both tiers are active, `SCL` 1st and
`SSL` 12th swap directly (one each way). When `SCL` 2nd wins the two-leg Barrage
against `SSL` 11th, 2 up / 2 down follow (`SCL` 1st and 2nd against `SSL` 11th
and 12th); when `SSL` 11th wins, only the direct swap applies. A link runs only
when both tiers are active, so an `SSL`-only save keeps its 12 clubs. The
settled Barrage is stored in `playoffs["SCL"]`, so a reopened save reads the
same answer and never applies a swap twice ([DR-20261225-21](dr-20261225-21)).

The outcome is stamped in the save (`linked_end`), so a reopened season reads the
same brackets and never shuffles its clubs twice. The next season is the podium's
rollover, not a second pass of this one ([Multi-season](multi-season)).

**The 14-point skip.** Serie B promotes its 3rd directly when that club is more
than 14 points clear of the 4th, and the six-team bracket is not played. The
third promotee is the 3rd-placed club either way, so the swap still sends
exactly three up and three down.

Germany's extra place is a different mechanism: its 16th plays the 2.
Bundesliga's 3rd over two legs, and the winner belongs to the top flight
(`LeagueRelegation`). Both mechanisms read the same tier graph, which is how the
two countries coexist in one save. See [DR-20261126-17](dr-20261126-17).

## The encyclopedia

The club, player and competition pages read the save while it is open: each
competition's own standings, its played fixtures, its scorer chart and each
player's own line (apps, goals, assists, cards). While a save is bound there is
no `SNAPSHOT`, `REAL DATA`, `THE SNAPSHOT ENDS HERE` or snapshot date chrome:
the footer reads `SAVE · <D/MMM/YYYY>` from the save clock. Competitions not in
the save say `NOT SIMULATED IN THIS SAVE` instead of falling back to snapshot
tables, and empty active blocks carry explicit notes. Without a save open the
encyclopedia still reads the real-world snapshot with its `SNAPSHOT` labels.
The season keeps no per-match shots for an auto result, which is synthetic; it
does store a competitive appearance rating in `player_form` for the Player Wiki
([Players of Interest](#players-of-interest)). See
[DR-20261125-08](dr-20261125-08) and [DR-20261224-04](dr-20261224-04); the
per-competition hub is [DR-20261126-01](dr-20261126-01).

A player page also reads the season **match by match**: under his season line,
`MATCH BY MATCH` lists the fixtures he scored, assisted, was booked or was hurt
in, newest first, with the day, the gameweek, the opponent and the score. The
save player page shows `FORM` (when played), `SEASON · <label>`, `CAREER`,
`CAREER BY CLUB` / `TRANSFER HISTORY` when non-empty, then `MATCH BY MATCH`,
and drops the old `IN FOOTBALLSIM · SEASON` duplicate. It is the same
`match_event` rows the report and the goal clips read, so a game the player
watched and one the save auto-settled show the same kinds: a watched goal is
written with the helper the engine validated, so it carries its `1 ASSIST` cell
as an auto goal does. The season line stays the total; the log is where it came
from ([DR-20261127-10](dr-20261127-10), [DR-20261128-19](dr-20261128-19)).

A club page also reads the season **ahead**: `RESULTS` are the games already
played, and `NEXT FIXTURES` are the ones still to come, soonest first, from the
open season's clock — an unplayed fixture never reads as a `0 – 0` result, and
an inactive competition reads `NOT SIMULATED IN THIS SAVE`. With no save open
the page reads the snapshot's remaining schedule instead
([DR-20261125-10](dr-20261125-10)).

A club page also draws the season's **shape**: `POSITION · n FIXTURE DAYS` charts
the club's place after every day the competition has played, from the open
season's ledger or the snapshot's played results. The table is recomputed one
date at a time under the same order as the standings (points → goal difference →
goals for → club name), so the last day always equals the club's own table row;
`BEST n` and `WORST n` sit above the line and the current place in gold at its
end. The axis is the whole division, and a club with fewer than two played days
has no chart, because one point is not a race. The reading is presentation only:
no table, calendar or save changes ([DR-20261128-10](dr-20261128-10)).

## Availability

Every club carries its absentees through the season, on both outcome paths
([DR-20261125-14](dr-20261125-13)).

- **Injuries** are graded when they land (knock → muscle → ligament → severe),
  carry a hidden day count and heal on **every calendar advance** of the season
  clock by the elapsed days × the injury's rate. The player reads weeks or
  months; the days stay in the save, and the return day always matches them.
  Full table: [Injuries](injuries).
- **Suspensions** follow one house table for every domestic league — five
  yellows by gameweek 19, ten by 32, fifteen by the league's own last matchday
  (19 and 32 clamp down for a shorter league), plus straight and second yellows —
  and are served by the club's next fixture **in the competition that booked
  them** ([DR-20261129-12](dr-20261129-12)). A league ban does not touch a cup
  XI, and a cup or European red does not touch the league XI
  ([DR-20261128-34](dr-20261128-34)). Full table: [Suspensions](suspensions).
- **Injuries are body-wide**: a knock in any fixture keeps the player out of
  every competition until his return date, and an open injury is never cleared
  at the season boundary — it carries into the new season and keeps healing by
  calendar days. **Bans are not**: cups and Europe book
  a straight red or second yellow for one match of their own, and a ban still
  unserved when the competition runs out of fixtures carries into next season.
  When the competition leaves the player — relegation, promotion, a sale or a
  loan — the ban re-scopes once to the same kind of football at his current club,
  keeping its count, or lapses at the season boundary if there is nowhere to
  serve it ([Suspensions](suspensions)).
- Both paths settle a finished fixture the same way (`LeagueSettle`), so an
  auto-simmed match and a watched one leave identical availability — including a
  watched cup tie and the UEFA league phase, which settle their own tournament's
  cards.
- Condition is a season quantity: a `player_condition` row carries each player's
  stamina between fixtures, `+0.10` per calendar day (capped at 1.0) and reset to
  1.0 at the season boundary. The watch path writes each player's final stamina;
  the auto path uses the same drain law at one assumed exertion, so the auto path
  is no longer fatigue-free ([Match](match#stamina),
  [Stamina constraints](stamina-constraints),
  [DR-20261203-05](dr-20261203-05)).
- Rows live in `league_absence`, one per absent player **per competition**; the
  league's yellow counts and thresholds live in `league_discipline`, per player
  and competition. A save written before competitions were recorded gets both
  tables rebuilt on open and starts with nobody out.
- The pre-match briefing lists the absentees under `OUT`, with the weeks or
  months he is out — and only the bans that apply to the fixture being played.
  The encyclopedia reads the same rows: a club page marks the squad row and a
  player page adds a `STATUS` cell, both carrying the kind
  (`INJ` / `BAN`) and the day he is back in the league's date form — `BACK
  5/SEP/2026` — with a ban naming the competition that serves it and the day
  projected from that competition's next fixture (`BACK AFTER SEASON` when a
  later season serves it, `LAPSES AT SEASON END` when it has nowhere to go). The saved day count is never printed on
  either surface ([UX — Team dashboard](team-dashboard),
  [UX — Player dashboard](player-dashboard)).

The named predicates and their tiers are [Availability
constraints](availability-constraints).

## Lineups

Each manager carries a **preferred shape** and an optional second, drawn from the
shape his side actually started in — the mode of its completed matches, cited
overrides aside; lower leagues take a stable shape from the club id. Before each
fixture the side scores its preferred and second shapes against today's eligible
and available pool and keeps the preferred unless the second's shirt score beats
it by more than the manager's stubbornness bar (`clamp(4 + 16·stubborn −
4·reactive − 2·risk, 0, 24)`); equality keeps the preferred, and no second means
no switch. The chosen shape is written on the club row with the eleven, so the
briefing, the HUD and the engine field one value ([DR-20261202-01](dr-20261202-01)).

Every club fills the strongest eligible player into each shirt of that shape: the
exact role first, then another role on the same line, then the best remaining
player (a keeper only keeps). A shirt is scored overall plus twelve for an exact
job and five for a same-family job, and two shirts may share a job. A player the season has ruled out (injured or suspended) is never fielded and
never named on the bench, with no exception; a player **ineligible** for the
competition — unregistered, unlisted or cup-tied — is likewise never fielded or
benched ([DR-20261217-01](dr-20261217-01)). With eleven or more fit bodies the
side fields eleven and fills the named bench from the remaining eligible, fit
bodies up to the competition cap. With seven to ten fit bodies it kicks off
short with every fit body and an **empty bench**. Slots fill contiguously from
1: slot 1 (keeper) first — the best fit keeper if one exists, otherwise the
highest-`def` fit outfielder (ties `phy`, `overall`, shirt number) — then
formation slots `2..N` best-first in published order, so trailing slots stay
empty and every starter holds a unique shirt in `1..N`. A ruled-out keeper is
never fielded in goal. The seven-player floor counts eligible fit bodies: with
fewer than seven the side never kicks off, forfeiting 0–3 (or 0–0 void when both
sides are short, with no points) ([DR-20261201-11](dr-20261201-11)). A forfeited
or voided competitive fixture serves one match of pending bans in that
competition for both sides; no cards, injuries, appearances or form rows are
written, and injuries keep healing by calendar days. Pre-season friendlies
follow the same fit-only rule for body-wide injuries, with competitive
suspensions unserved and non-blocking ([DR-20261215-07](dr-20261215-07)). The
chosen eleven is written into the save's own player rows, so the Poisson path
and the match engine read the same fit-only XI and floor decision all season.
The XI also names its keeper: the best fit keeper when one is fit; otherwise the
highest-`def` fit outfielder chosen into that XI, then higher `phy`, then higher
`overall`, then lower shirt number. That body wears the gloves in the watched
match, and the same order refills an emptied keeper slot mid-match
([DR-20261201-06](dr-20261201-06)). The lineup facts, including the catalogue,
shirt and preferred-bar invariants, are named and proved in
[Lineup constraints](lineup-constraints).

## Outcomes

| Path | Who decides the score |
|------|-----------------------|
| Auto | [Dixon–Coles Poisson model](poisson-model), seeded from the save seed and the fixture id |
| Watch | The full [match engine](match), started from the same save |

For a knockout tie — a cup or continental leg that cannot end level — the
round's own rule decides the decider on the pitch, and the engine owns a watched
leg's result: the recorded score, extra-time goals, shootout score and winner are
the ones the player watched, and the season draws no decider again for that leg.
A first leg never plays extra time or kicks, and a straight-to-kicks round takes
kicks at 90. Both paths share one shootout law ([DR-20261130-02](dr-20261130-02)), and both price one conditions value per fixture — the same weather and the same neutral flatten — so a watched result and its auto replay read the same game ([Poisson outcome model](poisson-model), [DR-20261203-02](dr-20261203-02)).

Both write the same ledger rows, so either way a fixture becomes a historical
report. Watched matches keep the engine's own goals, assists, cards and player
lines, written as they happen: a goal or booking stays on the report when the man
who made it is later replaced or sent off, and the live commentary's own trimming
can never take a row with it, so the goal rows always total the stored score
([DR-20261128-04](dr-20261128-04)). The helper the engine validates on a goal is
written with it, so a watched fixture records an `assist` row exactly as an auto
one does ([DR-20261128-19](dr-20261128-19)). A watched own goal is stored as a
`kind = 'goal'` row with `own_goal = 1`, never a separate kind, so its goal row
still counts in the score and its clip count: the row sits under the benefiting
club and names the defender on the conceding side, his `league_player_stat.goals`
does not rise, and the benefiting side's last touch inside the sixteen-second
window is written beside it as the assist. A watched penalty goal carries
`penalty = 1`; an own goal never does. The flag and the helper survive a save and
a reopen ([DR-20261203-13](dr-20261203-13)).

## Synthetic reports (auto path)

The scoreline is turned into scorers, assists and cards with documented position
priors, then weighted by the ability the role uses (finishing, passing, the
defensive side). The full tables are in [DR-20261124-01](dr-20261124-01); the
shape is:

- goals: ST ~44%, wingers 15% each, CAM 11%, pivots 7%, full-backs 3%, centre-backs 1%
- assists: 62% of goals carry one, favouring wide and creative roles
- cards: ~1.8 yellows per side, 4% chance of a red, favouring pivots and the back line
- penalties: about one goal in eight is a converted spot kick — the share the
  physics engine's own matches produce (a 12-match seeded sample: 41 goals, 5
  from penalties). A penalty carries no assist. The report and the roundup mark
  the scorer `(PEN)`, the shape the HUD gives an own goal, and the auto clip is
  a spot kick. The tag never moves the scoreline: it is one of the Poisson
  sample's own goals, never an extra one.
- own goals: about one goal in thirty is an own goal — the share the physics
  engine's own matches produce (a fixed sample of 48 whole watched matches: 143
  goals, 5 own goals). The man named is a defender on the side that conceded,
  the keeper included; the goal is credited to the side that gained it; any
  assist belongs to that side; and a penalty is never also an own goal. The
  report and the roundup mark the man `(OG)`, and the player's match-by-match
  row reads `1 OWN GOAL`. The tag never moves the scoreline, so a watched night
  and an auto night show the same kinds of line ([DR-20261203-04](dr-20261203-04)).

Every draw is seeded per fixture, so replaying a save reproduces the same
report — penalties and own goals included. The tag is saved with the event, so a reopened
report still marks its spot kicks ([DR-20261125-16](dr-20261125-16)) and its own goals
([DR-20261203-04](dr-20261203-04)).

The goal rows always number the stored score. A side the score asks for a goal
draws it at a minute when a player from that selection was still on the pitch;
if no player was available the saved score is trimmed to the goals the report
can attribute, so the scoreline and the event list never disagree. The rule is
proved by `C-MATCH-14` on [Match report constraints](Match-report-constraints).

## Goal clips

Every goal on a report carries a short commentary line and a pitch clip, on both
paths. The clip is a pack cut from engine ticks: ball and body positions, the
clock, the score, the official and whether the goal has landed, ten seconds of
match time at twelve poses a second. See [DR-20261201-10](dr-20261201-10).

| Path | How the clip is made |
|------|----------------------|
| Auto | Re-enacted: the live AI plays the passage with a goal intent, run on first open, and the goal is committed at the strike |
| Watch | Cut from the live picture: the viewer's snapshot ring around the goal that was actually scored |

- An auto clip is the AI playing the passage, not a posed sketch — the same shape,
  press and decisions a goals-only fast-forward shows, so the whole cast moves.
  The clip director is gone ([DR-20261201-10](dr-20261201-10)); the engine fields
  the report's XI and only `MatchAI.update` runs (the clock end, substitutions
  and injuries stay suspended).
- Two facts the report owns are locked: only the tagged assister may pass to the
  tagged striker, and only the tagged striker may strike. Everything else is the
  AI's. The committed strike is a `planned_goal`, which the engine never saves,
  never turns onto the woodwork and never intercepts before the line, so scorer,
  assist, minute and scoreline always match the report rows.
- A tagged penalty's auto clip is a forced conversion taken by the report's
  scorer. It still reads the report's minute and score
  ([DR-20261125-16](dr-20261125-16)).
- The finish is guaranteed: the committed strike sets a planned goal, which the
  engine never saves, never turns onto the woodwork and never intercepts before
  the line. Scorer, assist, minute and scoreline on the clip always match the
  report rows (proved by the clip predicates C-MATCH-25 and C-MATCH-26).
- The background is still not the match that happened. The scoreline and the
  minute are imposed on the chance, and fatigue, tactics, substitution windows
  and table state are not simulated.
- An auto clip's seed is the save seed, the fixture id and the goal's ordinal in
  that fixture, so the same seed, XI and report row rebuild the same clip.
- Packs live in the save's `goal_highlight` table, one row per goal, gzipped.
  Opening a save written before this feature creates the table on the spot. The
  picture is drawn lazily on a report's first ▶: a cached row plays at once, and
  the first open shows a loading wait while the short sim finishes.
- Every frame of a pack carries the official's pitch position and facing, and
  playback places him from that frame. A watched clip shows the engine's own
  official; a re-enactment shows the official the run produced. A watched pack
  keeps its stored version and is never redrawn as an auto clip.
- ▶ on the report plays the clip through the normal broadcast viewer, with the
  same pause, speed and skip controls.

## End of season

The podium shows one section per active competition — champion, runner-up, the
European places and the relegated clubs, all read from that competition's
`league_rules` row — plus each league's season top scorer. Beside the champion's
points it names the **prize that place actually paid**, and each cup and
continental honour carries the money its crown paid; a competition that paid
nothing shows none ([Finances](finances)). It appears only when
every active competition has no fixture pending, or — in a save with more than
one cycle — when every competition of the finishing cycle has none.
**NEW SEASON** beside `TABLE`
and `MAIN MENU` runs one ordered rollover and sets the clock to season 2's first
fixture ([Multi-season](multi-season)).

Italian group tiers read per group on the podium: Serie C shows each of Girone
A–C's champion and promotion, the `serie_c_twelve` play-off path from round 1 to
the final, the six play-outs and the nine relegated clubs; Serie D shows each of
Girone A–I's champion and promotion plus its closed floor of bottom-two
`RELEGATED` clubs that stay ([DR-20261225-19](dr-20261225-19)).

Swiss podium sections show the `SSL` champion (never FC Vaduz, even when it
finishes 1st), the `SUI` UEFA qualifiers with any Vaduz pass-down named, the
two-leg Barrage result, and the relegated club; the `SCL` section shows the
promoted club, the Barrage outcome and the relegated club; and a
`LIE · UEFA VIA LIECHTENSTEIN CUP` line carries FC Vaduz's own `UECL Q2MP`
place ([DR-20261225-21](dr-20261225-21)).

## Out of scope (v1)

Club-manager career, training, live data, mid-season seed refreshes of an
existing save, and any domestic competition beyond the shipped chains. The
Coppa Italia Serie C and the Serie D Poule Scudetto, and
a German-style cross-tier Relegation for Italy stay out of scope: Italy's end of
season is the four tiers (Serie A, Serie B, Serie C and Serie D), the
`serie_b_six` bracket and 14-point skip, the 16th–17th play-out, the
`serie_c_twelve` play-off, the six Serie C play-outs and the Serie D floor
([DR-20261225-19](dr-20261225-19)); Spain's end of season is the four tiers,
their ladders, the permanence play-out and the floor. Below
Brazil and Argentina, Brazil's state championships,
the Copa do Nordeste and Copa Verde, Série C and D, and Argentina's provincial
cups, Primera B and Federal A stay out of scope
([DR-20261204-01](dr-20261204-01)). Paraguay, Peru, Bolivia and Venezuela stay
CONMEBOL stubs, and the lower divisions below the four new South American pairs
stay cup stubs only ([DR-20261222-05](dr-20261222-05)). Greece's Gamma Ethniki stays cup stubs
only, and the Greek Cup ships as a knockout rather than a league phase
([DR-20261217-03](dr-20261217-03)). Czechia's ČFL and MSFL stay cup stubs
only, the 7th–10th prize bracket is not played, and there is no Czech Super Cup
([DR-20261217-04](dr-20261217-04)). Austria's Regionalliga stays cup stubs
only, the voluntary *Österreichertopf* bonus is not run, the old points halving
is not played, and there is no Austrian Supercup
([DR-20261221-02](dr-20261221-02)). Norway's PostNord-ligaen stays cup stubs
only, the OBOS-ligaen 14th-place barrage is not played, and there is no
Norwegian Super Cup ([DR-20261219-01](dr-20261219-01)). Poland's II liga and III
liga stay cup stubs only, the *Młodzieżowiec* under-22 incentive is not run,
and there is no Polish head-to-head away-goals edge, fair-play ranking or
decider match ([DR-20261221-01](dr-20261221-01)). Denmark's 2nd Division and
below stay cup stubs only, the real 104-club DBU Pokalen size and regional
pre-qualifying are not played, the Superliga deciding play-off for exact ties is
omitted, and there is no Danish Super Cup
([DR-20261223-01](dr-20261223-01)). Sweden's Ettan and below stay cup stubs
only, the Ettan v Superettan 13th/14th play-off and Svenska Cupen's winter group
stage are not played, the deciding play-off for exact ties is omitted, and there
is no Swedish Super Cup ([DR-20261223-03](dr-20261223-03)). Scotland's tier 5
Highland and Lowland Leagues stay cup stubs only, the SPFL Pyramid Play-off is
not played, and the Scottish Challenge Cup and Scottish League Cup group stage
stay out of scope; the house tiebreak and yellow-card table stay.
Switzerland's Promotion League and below stay cup stubs only, the Swiss Cup's
real round-one regional draw and the SFL-vs-SFL round-one and `SSL`-vs-`SSL`
round-two separation restrictions are deferred, and the deciding play-off for
exact ties is omitted; Switzerland plays no Super Cup
([DR-20261225-21](dr-20261225-21)).

The UEFA club competitions are **not** in this list: a save may run the Champions
League, Europa League and Conference League beside its domestic leagues on the
same clock ([UEFA club competitions](uefa), [DR-20261128-15](dr-20261128-15)).
Nor are CONMEBOL's: a save may run the Copa Libertadores, Copa Sudamericana and
Recopa Sudamericana beside its leagues and beside UEFA
([CONMEBOL club competitions](conmebol)).
The domestic cups are **not** in this list either: each shipped country's cups and
supercups run beside its leagues, and the Italian pyramid's cups ship with the
Italian pyramid through Serie D ([Domestic cups and supercups](domestic-cups),
[DR-20261128-17](dr-20261128-17), [DR-20261225-19](dr-20261225-19)).

Nor are transfers, club finances or a second season: a save holds contracts,
registrations, windows, club money and the season rollover beside its football
([Transfers](transfers), [Finances](finances),
[Multi-season](multi-season), [Registration and associations](registration)).
What stays out is any coefficient roll into a second season.

## Matchday storylines

Today's Fixtures, Results and Match Report read saved facts into storyline
tags, whole-day headline cards and Match Stories
([DR-20261217-02](dr-20261217-02), [Storyline constraints](storyline-constraints)).
Scoring starts at matchweek one: the whole pre-season window
(`friendly_window_start..friendly_window_end`), forfeits and voids emit no tag,
headline, Match Story or suggestion candidate.

- **Pre-match priority** (at most one tag per fixture): `FINAL`, `SEMI-FINAL`,
  `KNOCKOUT`, `TITLE RACE`, `TOP-4 CLASH`, `RELEGATION`, `DERBY`,
  `GIANT-KILLING`, `STREAK` (5+ unbeaten or winless league run), `HOT SEAT`
  (board pressure). A lower-tier host against a higher tier in a knockout tie
  takes `GIANT-KILLING` over the generic `KNOCKOUT` tag.
- **Post-match priority** (at most one tag per result): `SHOOTOUT`, `EXTRA TIME`,
  `UPSET`, `LATE WINNER` (decisive goal from minute 85), `10-MAN WIN`,
  `COMEBACK`, `HAT-TRICK`, `NEW LEADERS`, `STREAK SNAPPED`, `STREAK`, then
  calm-finish fallbacks `FINAL` and `DERBY`.
- **Fact-backed claims.** Every tag implies its saved fact: the shared derby
  catalogue pair, table band on the date, late goal minute, winning-side red
  card, three non-own goals by one player, a goal-sequence lead change, or a
  tier/reputation gap. Table-band tags (`TITLE RACE`, `TOP-4 CLASH`,
  `RELEGATION`) need a played sample for both clubs, so matchweek one stays
  quiet; pre-match streak copy names the club, never its raw id. Weighted
  score breaks same-tag ties, then fixture id.
- **Whole-day headlines (D2).** Today's Fixtures headlines score the whole
  unfiltered day: pre-match cards while an unplayed competitive fixture remains,
  then post-match stories once all are played. Results scores the whole
  unfiltered roundup, including multi-day `ADVANCE TO DATE` roundups. Active
  competition and `FOLLOWED` filters hide list rows only and never shrink or
  reshuffle headlines. One to three distinct cards show, or none when nothing
  qualifies.
- **Match Story.** Every played competitive report shows a truthful 1–2 line
  story with an optional tag pill above the event columns; quiet matches get a
  grounded factual line, and friendly/forfeit/void reports show none.
- **Suggest Watches.** No round-5 or top-six gate. Pressing it picks the top
  3–5 storyline-qualified unplayed fixtures across active competitions, sets
  `suggested`, and additively arms `WATCH` unless the player explicitly set that
  fixture to `AUTO`, never clearing existing watches.
- **Invariants.** `C-STORY-01..12` prove fact-backed single tags, priority
  order, headline bounds, determinism, friendly exclusion and truthful stories
  via the runtime oracle and seeded fuzz.

## Constraints

Season membership and access are proved by
[Season geometry constraints](season-geometry-constraints); the boundary order
is proved by [Rollover constraints](rollover-constraints), schedule integrity by
[Fixtures constraints](fixtures-constraints) and the follow promise by
[Interest constraints](interest-constraints).


## Projected qualification

Every league place can be read before the season ends. A read-only projection re-runs the
promotion, play-off, relegation, barrage, play-out and permanence places from the current
table and the real rules, marks a filial that cannot be promoted (`FILIAL · NO PROMOTION`,
with the place passing down), and flags a filial whose senior club sits in the relegation
zone above as a `COHABITATION DROP`. A post-season tie projects its **bracket entry**
(`PROMOTION PLAY-OFF · SEMI-FINALS`, `RELEGATION BARRAGE`, `PLAY-OUT`), never a simulated
winner, and a points gap, period title or Promedio law stays live and is named in one line.
`C-GEOM-11` checks the projection against the season's actual movers.

The A-League Men, J1 League and K League 1 tables project their **live AFC places** the same
way, from the same ordering and pass-down the 1 August AFC draw uses (New Zealand clubs
skipped), and name the AFC season they feed (`FEEDS AFC 2027/28`)
([AFC Continental Competitions](afc)).

Italian tables project the lower pyramid the same way: an ineligible Serie A
U23 is marked `FILIAL · NO PROMOTION` (or `U23 · NO PROMOTION`) with the place
passing down the eligible order, the Serie C table shows the `UP` / `PLO` /
`PLAY-OUT` / `RELEGATION` bands and a U23 sharing its parent's tier reads
`COHABITATION DROP` with the reason `SENIOR ENTERED THE TIER`
([DR-20261225-19](dr-20261225-19)).

Swiss tables project the same way: an `SSL` place held by FC Vaduz (association
`LIE`) is shown as a pass-down to the next eligible `SUI` club, named in the
table notice line without hover, and the `SSL` 11th/`SCL` 2nd Barrage entry is
shown as a bracket entry rather than a simulated winner
([DR-20261225-21](dr-20261225-21)).
