# UX — League season

| Field | Value |
|-------|-------|
| **Purpose** | Run a god-mode season of one or more top flights (Premier League, La Liga, Bundesliga, 2. Bundesliga, Serie A, Serie B) or a whole pyramid through its deepest tier (Spain to Segunda Federación): set it up, plan each matchday, watch what you choose, browse each league, finish on the podium |
| **Entry** | Main menu → **NEW LEAGUE** or **LOAD LEAGUE** |
| **Exits** | Left panel → `SYSTEM` → `MAIN MENU` (hides the hub, keeps the season loaded so the menu offers `RESUME SEASON`; [DR-20261201-01](dr-20261201-01)) or `QUIT`. `BACK` / `Esc` / `Backspace` walk the season's own page history and stop at its root, where `BACK` is disabled ([DR-20261125-18](dr-20261125-18)) |
| **Rules** | [Season](season) · [UEFA club competitions](uefa) for the continental tournaments |

## Screens

| Screen | Contents |
|--------|----------|
| New league | Save name, opening blank with `My League Sim` painted in the box as a hint ([DR-20261128-11](dr-20261128-11)); when at least one valid saved custom club exists, a `CUSTOM CLUBS` cue row sits below `SAVE NAME` with `N SAVED` / `N SAVED · M PLACED` and a `PLACE CLUBS` / `EDIT SWAPS` button, and the top-right primary door reads `NEXT: PLACE CLUBS` (`NEXT` under 560 design units), both opening Place custom clubs ([DR-20261225-05](dr-20261225-05)); then `COMPETITIONS` and one block per region — Europe first — with every nation in authored order on one row: its name, a **floor** select (`PREMIER LEAGUE · 1 LEAGUE`, `CHAMPIONSHIP · 2 LEAGUES`, … `NOT IN THIS SAVE`) and a `CUPS` tick ([DR-20261203-10](dr-20261203-10)); saved custom competitions add attached-below floors or a `CUSTOM COMPETITIONS` section ([Custom competitions](Custom-Competitions)); Europe ends with the full-width `UEFA CLUB COMPETITIONS (2026/27)` control and its `ADDS UCL · UEL · UECL` line, live only while a European nation is on ([UX — Europe](europe)); then the `SOUTH AMERICA` group with Brazil and Argentina and its `CONMEBOL CLUB COMPETITIONS (2026)` control ([UX — CONMEBOL](ux/conmebol)); the `SEASON START` picker (`EUROPE · JUL 2026` / `SOUTH AMERICA · JAN 2026`) with its `DEFAULT: …` / `CUSTOM OVERRIDE` caption ([Season](season) §Season Start); shared `REAL FIXTURES` / `GENERATED`, `CREATE SEASON`, `BACK` |
| Load league | One row per named save with its date, status and an active-league badge built from competition ids in list order, joined with `+` (`PL`, `PL+CH+L1+L2+NL`, `+UCL+UEL+UECL` when UEFA is on), then how long ago the save was written from its own stamp (`JUST NOW`, `2H AGO`, `3D AGO`) and `CURRENT` on the season that is open ([DR-20261208-05](dr-20261208-05)); the list scrolls through **every** save, newest first; tap to open, `X` raises `DELETE SAVE?` before the file goes ([DR-20261125-21](dr-20261125-21)); `BACK` |
| Hub | Title `Today's Fixtures` (the pose, never the save's name — title case, unlike every other sheet's caps kicker); caption `date · n OF m PLAYED` with `FINISHING THE WATCHED MATCH` while a left-behind watch settles and no per-league gameweek text; every competition group under its own full-width clickable heading naming the competition and its gameweek (`PREMIER LEAGUE · GW 7`), a single-league day included, opening that competition's in-season hub with a trailing `›`, desktop hover highlight and touch-sized hit row ([Competition headers](#competition-headers)); both clubs by full name, `AUTO`/`WATCH` chip on each unplayed game, and a played one as one compact `home score away` scorecard — no goals, cards or injuries on the hub — with the fixtures placed on the [Results grid](#results-grid) (two columns when the sheet is wide enough, one when it is not) ([DR-20261125-17](dr-20261125-17)); the scrollable whole-day headline strip (`TODAY'S HEADLINES` while unplayed competitive fixtures remain, `TODAY'S STORIES` once all are played; up to three cards on a 3/2/1-column grid, zero height when none qualify, 1 card capped at half-row on wide) and at most one sub-line storyline tag pill per qualifying row with the line-1 bands and chip hitbox unchanged; `SUGGEST WATCHES` from matchweek one whenever a qualifying unplayed fixture exists, picking the top 3–5 storyline fixtures and additively arming `WATCH` unless explicitly set to `AUTO`, with the hint line confirming the count (`N WATCHES SUGGESTED · CONTINUE OPENS THE NEXT WATCH` / `ALL TOP PICKS ALREADY ON WATCH`) ([DR-20261217-02](dr-20261217-02)); when the day spans two or more competitions a pinned strip of competition chips (`ALL` + one per competition with fixtures, each with its count) sits under the header and filters the list in place, with a `FOLLOWED` chip over it on any day that has a followed club ([Today's Fixtures filters](#todays-fixtures-filters), [DR-20261205-03](dr-20261205-03)); **no side table** — the standings live on the TABLE sheet; `BACK` top-left and `CONTINUE` top-right, with every other destination in the left panel ([League chrome](#league-chrome)) — the hub keeps no bottom door bar |
| Table | One tab per active league above the sheet, sharing the `COMPACT` / `FULL` / `FORM` reading and sort state. **Compact** is `#`, the club's full name and the whole overall record `P W D L GF GA GD PTS`; **Full** is the same record plus the `HOME` and `AWAY` `P W D L GF GA` splits, its group captions and column heads one two-tier `ChromeRhythm` stack whose bands track `ChromeDensity.read_size` with at least 8 units clear between the caption and head glyph boxes at every density ([DR-20261208-03](dr-20261208-03)); **Form** is `#`, club, the club's last five results as `W` / `D` / `L` pips, and `PTS` ([DR-20261128-12](dr-20261128-12)). The column-head stack (and Form's reading caption) stays pinned on phone and desktop while the club rows scroll under it; league and group tabs stay above that stack and the league tabs always paint a globally unique competition code, scrolling sideways and revealing the full name on hover or hold ([DR-20261215-06](dr-20261215-06)); the Full reading paints zebra guides, one soft/gold ink ladder and a content-capped club column ([DR-20261215-06](dr-20261215-06)); a scrollable table shows `MORE BELOW`; the same sticky contract covers Europe / CONMEBOL stage tables and encyclopedia tables ([DR-20261209-02](dr-20261209-02)). Every table that labels a club names it in full — the table, the hub's side table, the Stats leaders and the encyclopedia's league, results, scorer and log tables alike — shortening a name wider than its column with an ellipsis ([DR-20261128-13](dr-20261128-13)). Every number column header sorts (tap again to reverse); a coloured band per place with a legend that reads **this league's** own rules — UCL, UEL, UECL and relegation on a top flight, `UP`, `PLO` and `REL` on a promoting tier, plus `PLY` for a play-out place; every club row opens that club's team page; `BACK` top-left and the three reading doors alone in the bottom bar. **Brazil** paints LIB GS (1–4), LIB Q2 (5–6), SUD GS (7–12) and relegation (17–20), and its caption names the CBF order `PTS · WINS · GD · GF`. **Argentina** carries a table switcher: `APD` reads `APERTURA`, `CLAUSURA` (each with its zone tabs and knockout bracket), `ANNUAL` and `PROMEDIO`; `APN` reads `ZONE A`, `ZONE B`, the Final and the Reducido. The switcher stays readable on a phone as a scrolling tab line. **Spain's Primera and Segunda Federación** are group-first: the league tab carries a group switcher (`GROUP A`, `GROUP B`, …) and each group table paints its own promotion, play-off and relegation bands over that group's places; a filial's row is marked `· FILIAL` beside its name in every Spanish table, and the mark does not move the place number ([Season](season) §Spanish place bands) |
| Rules & qualification | One pushed sheet for the league table's active competition, reached from the pinned `RULES` door at the table's top right (clear of the `COMPACT | FULL | FORM` bar on a 360 px phone) and from the Europe / CONMEBOL `QUALIFICATION` chips: **Rules & berths** names the points, the tiebreak chain, the structure and every promotion, play-off, relegation, barrage, play-out and permanence place, plus the filial and special laws; **Continental slots** lists the exact season + 1 rounds and their source (`UCL · LEAGUE PHASE ×4 (PLACE)`, `UEL · LEAGUE PHASE ×1 (FA CUP)`), with live EPS, title-holder and provisional `N+2` lines marked as information; **What-if** focuses a club by tapping its row and steps its finish inside its own group, with a three-state cup chip (`TOP SPOTS` / `FOCUS WINS` / `OUTSIDE WINS`), the Dutch `ECL PLAY-OFF` chip and `RESET`, and the projection updates immediately with no save write; **Projected outcomes** is a columnar table (`#`, club with flag and club door, projected destination, why) whose column band stays pinned while the rows scroll ([DR-20261209-02](dr-20261209-02)) and whose reason names the cascade, the filial skip, the cohabitation drop, `PROVISIONAL` for an undecided cup, or `UEFA OFF IN THIS SAVE` ([DR-20261210-01](dr-20261210-01)) |
| Calendar | Month grid with a played/total count on fixture days, named once on the month's line (`FIXTURES PLAYED / TOTAL`, shortened to `PLAYED / TOTAL` when the lane is tight and drawn only when the month has counters) ([DR-20261128-09](dr-20261128-09)), and a league mark when more than one is active; pre-season days mark `FRIENDLY` or the friendly cup name and the filter strip carries a `FRIENDLY` chip ([Friendlies (pre-season)](friendlies), [DR-20261215-07](dr-20261215-07)); `<`/`>` month doors, the selected day's fixtures below grouped by league and placed on the same [Results grid](#results-grid) (two columns when wide, one when narrow, full-width heads restarting it), each clickable competition heading opening that competition's in-season hub ([Competition headers](#competition-headers)); a future day puts `ADVANCE TO DATE` in the header, which force-Autos day by day to that date and leaves its fixtures unplayed, except it stops on a followed club's pre-season friendly rather than skipping the pre-season window; while it runs that door reads live `STOP · <N>` (days remaining, counting down) and the calendar line reads `<CURRENT_DATE> · <N> LEFT`, and pressing it (or `Esc` on desktop) stops at the next clean day boundary, landing `STOPPED AT <date>` with that day selected and unplayed ([DR-20261206-01](dr-20261206-01)); `BACK` top-left |
| Set up teams of interest | The one-time step between `CREATE SEASON` and Today's Fixtures: a compact nation-grouped league picker directly below `QUICK SEARCH`, then the club list and multi-select ([DR-20261225-09](dr-20261225-09)). The closed picker is one row (`34` desktop / `44` touch design units on `UiChrome.tap_h`) showing the nation flag and `<Nation> · <League>` in title case with a caret; it defaults to the top tier of the first active nation, and a save with one active league shows the row disabled. Opening it shows a scrollable popover anchored below the row over `CLUBS`: up to `10` visible rows on desktop and `7` on touch, clamped to the room below its anchor, with a scroll indicator and wheel/trackpad/touch-drag scrolling. Active nations appear once in authored order as non-selectable muted title-case headings with flags, their active leagues indented below in tier order with title-case names, and ungrouped active leagues under a trailing `Other` heading with no flag. Opening scrolls the selected league and its nation heading into view when possible. Picking a league closes the popover and refreshes `CLUBS`; `Up`/`Down`/`W`/`S` skip headings, `Home`/`End` jump to the first/last league, and `Enter`/`Space` picks the highlighted league. `Esc`, the phone's Back key or a tap/click outside closes the popover without changing the selection and consumes the dismiss input; it never raises `ABANDON NEW SAVE?`, which waits for the next `BACK`/`Esc`/Back press with the picker closed. Quick search searches all clubs, closes and hides the picker while non-empty, and clearing it restores the picker at the last selected league; switching the narrow `PICK CLUBS` / `SELECTED` tabs closes the popover. `YOUR CLUBS` carries per-club `ALERTS ▾` transfer settings, the `AUTO ADVANCE` toggle is carried only while a club is followed, and `START SEASON` / `SKIP` sit top-right. `BACK` / `Esc` / the phone's Back key raises `ABANDON NEW SAVE?`; `ABANDON` deletes the just-created save and returns to New League with the wizard intact ([Teams of Interest Auto advance](#teams-of-interest-auto-advance)) |
| Teams of interest | The left panel's shortlist reading across **every** active league, cup and UEFA competition: `SEARCH CLUBS` filters the clubs and lists the matches with an `ADD` chip; `YOUR CLUBS` lists the followed clubs with a `REMOVE` chip each, a `WATCH ALL` chip that restores the club's Watch preference, an `ALERTS ▾` expander for that club's transfer-alert categories (all on except Rumours) and `n MARKED` in the header; the `AUTO ADVANCE` toggle sits above the list, hidden at zero followed clubs and shown at one or more while the stored value persists; an empty shortlist says "No teams yet — search above, or long-press a team name anywhere."; `BACK`. A followed club's league, cup, supercup, friendly and UEFA games default to `WATCH`; the player can turn a fixture to Auto or a whole club to Auto, and `WATCH ALL` restores the club. A new draw's ties take the club default the moment they install ([Season §Teams of Interest](season), [DR-20261130-01](dr-20261130-01)) |
| ToI News | The durable followed-club inbox, reached from the left panel once the shortlist is non-empty and automatically by an Auto advance stop: category chips (`ALL`, `TRANSFERS`, `INJURIES`, `SUSPENSIONS`, `JOBS` — `TRANSFERS` counts saga cards after the club lens), club chips at two or more clubs, and a two-column desktop / one-column phone card grid. One transfer saga is one card with a dated timeline: badge and latest date (gold stripe and `NEW` when any stage is unread), player, seller → buyer with both flags (stacked with a down arrow when narrow), latest plain-English outcome, a hairline, the five newest dated stages oldest-first, and `+N earlier stages`; a single tap anywhere on the card opens its war, deal or club page. Injuries, jobs, suspensions and club-level transfer kinds stay flat one-stage cards with four clear bands: badge and date, inline club flag + club name and `NEW` (flush when the club has no flag), headline, and detail ([ToI News flat cards](#toi-news-flat-cards), [DR-20261219-02](dr-20261219-02)). The NEW header counts cards with an unread stage. `CONTINUE` top-right marks the shown items viewed before advancing; `BACK` does the same before leaving ([ToI News saga cards](#toi-news-saga-cards), [DR-20261215-01](dr-20261215-01)) |
| World Pulse | Browse-only living-arc feed, opened from the left panel's `PULSE` row at position #2: `WORLD PULSE` title, `BACK` top-left only (no `CONTINUE`, no Auto-advance pause, no `YOU ARE SEEING THIS` pill); `WORLD <n>` / `MY TEAMS <n>` lens pills then `ALL <n>`, `HOT SEAT <n>`, `CLUBS <n>`, `PLAYERS <n>` chips (single row on desktop/tablet, 2×2 grid on narrow phones); a 2-column desktop / 1-column phone card grid capped at 12 cards per lens × category view with a muted `SHOWING TOP 12 OF <N> ARCS · FILTER BY CATEGORY TO SEE MORE` footer. Each card has a 3px severity stripe (`danger`, `gold`, `soft`, `live`), family/severity badge, date with a gold `★` when a followed club is involved in `WORLD`, flag and `CLUB · LEAGUE` line, headline, live sub-line, hairline, newest 2–4 dated beats oldest-first with `+N earlier beats`, and bottom doors: card body opens the manager, club or player page; `[ CLUB ]` / `[ TABLE ]` secondary door; one-tap `[ WATCH ]` / `[ WATCHING ]` toggle when an upcoming fixture exists. Named empty states: `NO ARCS · THE WORLD IS QUIET`, `NO FOLLOWED TEAMS · FOLLOW CLUBS OR PLAYERS TO TRACK THEIR ARCS` + `[ TEAMS OF INTEREST ]`, `NO ARCS FOR YOUR TEAMS · SWITCH TO WORLD TO BROWSE ALL LEAGUES` + `[ VIEW WORLD ]`, and `NO <CATEGORY> ARCS RIGHT NOW` + `[ SHOW ALL ]` ([DR-20261217-05](dr-20261217-05)) |
| Players of interest | The left panel's player shortlist beside Teams of Interest, across every active competition: `SEARCH PLAYERS` filters and lists matches with an `ADD` chip; `YOUR PLAYERS` lists each starred player as two concise lines — `Name · POS · OVR` and `Club · Next Fixture · Transfer Status` — with `REMOVE` and `n STARRED` in the header; 20 per page with `< PREV · PAGE X / Y · NEXT >` above one page; the empty state reads "No players yet — search above, star a player page, or long-press a player name anywhere."; a row opens the player page. Starring writes the shortlist only and never resyncs club Watch ([Season §Players of Interest](season#players-of-interest), [DR-20261209-01](dr-20261209-01)) |
| Stats | League chips (`ALL` + each active), a month filter, a team query field, and `GOALS` / `ASSISTS` leader doors. `MATCHDAY REPORTS` lists every played day that matches the filters as `MATCHDAY n`, its date and `n RESULTS`, each row opening that matchday's roundup; `PODIUM` sits beside the reports door once **every** active league is complete (a season with no played day says "No matchdays played yet."); `BACK` |
| Roundup | Every result from the matchday just played as a compact grid of scorelines: one row per fixture holding the home club's full name, the score and the away club's full name, plus, when the roundup qualifies, a scrollable whole-roundup storyline headline strip (`TODAY'S STORIES`, up to three cards, responsive 3/2/1 columns, tap opens that fixture's report even when a filter hides its row) and at most one sub-line storyline tag pill per qualifying result row — no goals, cards or injuries on the list ([Results grid](#results-grid), [DR-20261217-02](dr-20261217-02)). A mixed day carries a clickable competition heading before each competition's block and starts that block's own grid; clickable headings end with `›`, hover-highlight on desktop and take a touch-sized hit row on phone ([Competition headers](#competition-headers)); a mixed day also carries sticky competition chips (`ALL` + one per competition with results) and a `FOLLOWED` filter over them ([Results filters](#results-filters)); tapping a row opens that fixture's report, which keeps its two event columns, its assist brackets, its `(OG)` marks and its goal clips; `BACK` top-left and `CONTINUE` top-right, which leaves the roundup for Today's Fixtures (or Stats, when that opened it) and settles nothing ([issue #326](https://github.com/waigore/footballsim/issues/326)) |
| Pre-match | The briefing a watched fixture opens before the sim: both expected elevens on their own pitches, `OUT` lists, a manager quote per side, a desk blurb, `CONTINUE`, `SKIP` and `BACK` ([UX — Pre-match](ux/pre-match)); a season Watch's `SKIP` settles the fixture through the AUTO path and returns to **Today's Fixtures** for the current date, and `BACK` does the same without starting the match or clearing its `WATCH`, whichever league sheet opened the briefing (clearing stale report/roundup state and page history while same-day hub filters stay) ([DR-20261215-05](dr-20261215-05), [DR-20261225-16](dr-20261225-16)), while a picker single match shows `KICK OFF` and no `SKIP`; a season friendly is a live Watch briefing captioned `FRIENDLY` or the cup name and its round, never a league matchday, and a mixed picker friendly names both sides' leagues ([DR-20261215-07](dr-20261215-07)) |
| Report | Big score line, then one column per club — its goals, cards and injuries in minute order, each with an icon; an assist rides its goal line in brackets and an own goal is marked `(OG)` under the side that gained it. A goal's commentary names the score in fixture order (home short, both totals, away short) wherever it appears — the live line, a stored clip or the report — while lead words stay scorer-relative ([DR-20261208-04](dr-20261208-04)). Between the date and the club captions, every played competitive report carries a full-width Match Story panel with an optional post-match tag pill and a truthful 1–2 line story (hidden on pre-season friendlies, forfeits and voids), shifting the captions and event columns down dynamically by its measured height plus clear air ([DR-20261217-02](dr-20261217-02)). A goal carries that commentary line and a `▶ PLAY` chip that plays a ten-second clip — a simulated chance on an `AUTO` fixture, the live picture on a watched one ([Season](season) goal clips); a goal with no stored clip shows the text only. A report with no events prints the score line and nothing under it; `BACK` top-left |
| System | The season's own save and exit actions, opened from the left panel's `SYSTEM` row: `QUICK SAVE` (rewrites this save), `SAVE AS` (writes a copy under a typed name; the season keeps playing its own file), `LOAD` (opens another save, unloading this one first), `MAIN MENU` (hides the hub and keeps the season waiting on the menu; [DR-20261201-01](dr-20261201-01)), `QUIT` (the shell's quit confirm); `BACK` top-left |
| Podium | One section per active league — champion, runner-up, European places (or, for a promoting tier, its promotion block with the playoff third marked), relegated clubs, top scorer — then one `RELEGATION` line for the two-leg tie when the save runs both German tiers, a settled play-off bracket reads as one `PLAY-OFFS` line inside its own league's block naming the final's winner, and `BACK` top-left, `TABLE`, `MAIN MENU` |
| Players of Interest · Season update | After `NEW SEASON` rollover, when one or more starred players retired, this brief opens before Today's Fixtures: each retired player's name, age, last club and `RETIRED · REMOVED FROM SHORTLIST`, with `CONTINUE` (lands on Today's Fixtures) and `PLAYERS OF INTEREST` (opens the shortlist). It stays on the save until dismissed, and is skipped silently when no starred player retired |

## League chrome

The hub is a full-height sheet with two doors in its header — `BACK` top-left,
`CONTINUE` top-right — and no bottom door bar. Every other destination is one
press away in the left panel.

The header band also carries the **global search**: on desktop a field centred
between the left cluster and `CONTINUE`, on touch a 44-unit magnifier beside the
drawer door that opens the field in its own band under the header. The page name
shortens with an ellipsis before the field shrinks and its caption drops before the
name does. The field is on every season sheet except New League and Load League; see
[UX §Global search](ux#global-search) for what it finds, the keys it owns and the
`Esc` ladder.

| Panel row | Opens |
|-----------|-------|
| `TODAY'S FIXTURES` | The hub's planner |
| `PULSE` | World Pulse living arcs ([DR-20261217-05](dr-20261217-05)) |
| `TABLES` | The table sheet |
| `EUROPE` | The UEFA hub, shown only while the save runs the UEFA club competitions ([UX — Europe](europe)) |
| `CONMEBOL` | The CONMEBOL hub, shown only while the save runs the CONMEBOL competitions ([UX — CONMEBOL](ux/conmebol)) |
| `CALENDAR` | The fixture calendar |
| `TEAMS OF INTEREST` | The club shortlist and its search |
| `TOI NEWS` | The followed-club inbox, shown once the shortlist is non-empty |
| `PLAYERS OF INTEREST` | The player shortlist, its search and `REMOVE` |
| `TRANSFERS` | The player market hub ([UX — Transfer hub](transfer-hub)) |
| `JOBS` | The managerial job market ([UX — Jobs hub](jobs-hub)) |
| `STATS` | Matchday reports and the podium |
| `SYSTEM` | Quick Save, Save As, Load, Main Menu, Quit |

`EUROPE` and `CONMEBOL` are **two separate rows**, each with its own icon and its
own page history, never one combined `CONTINENTAL` row. A save running only
Europe shows `EUROPE`; a save running only South America shows `CONMEBOL`; a mixed
save shows both, one tap apart ([DR-20261204-01](dr-20261204-01)).

- A door opens the panel. On a phone it is a labelled `NAV` square — three gold
  rules with the word under them — hung in the header band beside `BACK`, 44
  design units on a side, so it never sits over a row, a cell or a chip and a
  thumb can aim at it; a desktop keeps the tall sliver against the edge, where a
  mouse finds it and it covers no club row ([DR-20261126-05](dr-20261126-05),
  [DR-20261128-07](dr-20261128-07)).
- A phone's header band shares its width: `BACK`, the drawer door, the page name
  and the primary door. On a tight sheet the primary door gives way first — it
  narrows to its label (96 units) before the page name is shortened with an
  ellipsis, and only a header with less than 40 units left for the name drops it
  ([DR-20261128-07](dr-20261128-07)). A window narrower than 300 units keeps the
  mid-edge plate, which is the only sheet too narrow for the header cluster.
- The panel slides in from the left edge over a dimmed sheet and settles in
  about a fifth of a second; a press beside it, the tab, or `Esc` puts it away
  without changing the reading underneath. Once settled it costs no input.
- Each row carries its own icon and its label; on a phone the panel takes most
  of the window and never more than 300 design units, so its rows keep their
  width while the sheet behind it stays partly visible.
- Picking a row closes the panel and opens its sheet; the sheet keeps the
  scroll position it had, and `BACK` returns to the page it came from — the hub,
  or the sheet it was opened over.
- `BACK`, `Esc` and `Backspace` walk the season's own page history (up to thirty
  pages, oldest dropped first): a report returns to the table, calendar or Stats
  that opened it. At the root the door is dimmed and does nothing — it never
  opens the main menu. Only `SYSTEM` → `MAIN MENU` (or the podium's own doors)
  leaves the season ([DR-20261125-18](dr-20261125-18)).
- `CREATE SEASON`, `CONTINUE` and `ADVANCE TO DATE` show a busy door and hold
  the whole screen until they finish
  ([issue #874](https://github.com/waigore/footballsim/issues/874)). `CREATE SEASON`
  and `CONTINUE` flip to `◌ CREATING` / `◌ CONTINUING` in the dimmed style a
  clip's `◌ LOADING` uses, and every other door, key, scroll and the phone's
  drawer go quiet until the action ends; the label and input always come
  back — on success, on failure, and on an early return. `ADVANCE TO DATE` is the
  exception: its door stays live while it works and reads `STOP · <N>` (days
  remaining), then flips to dimmed `… STOPPING` when pressed
  ([DR-20261206-01](dr-20261206-01), [issue #1217](https://github.com/waigore/footballsim/issues/1217)).
  The flip paints on the frame the door is pressed and the work runs on the next
  one, so the label is
  visible before a long create or day advance starts. `BACK` takes the same lock:
  its label flips to `◌ WAITING`, every other door, key and scroll goes quiet, and
  the page changes on the frame after that label is painted.
- The hub's fixtures and table now run to the window's bottom edge, because no
  bar is reserved for doors. The table sheet keeps its own bottom bar with only
  its three reading doors (`COMPACT`, `FULL`, `FORM`); `BACK` is in the header like every
  other sheet, and the podium carries `BACK` beside `TABLE` / `MAIN MENU`.
- Every sheet hangs its `BACK` in the top-left corner, and only a primary door
  (`CONTINUE` on the hub and on a settled day's `RESULTS`) shares that header
  band on the right; the product rule is in [UX sheet chrome](ux). A phone also
  hangs the drawer's `NAV` door beside `BACK`, so nothing in the body sits under
  it ([DR-20261128-07](dr-20261128-07)).
- A settled day's `RESULTS` carries `CONTINUE` in the same corner, but it only
  leaves the sheet: the press returns to Today's Fixtures for the day the clock
  already stands on, or to the `STATS` list when that opened the roundup, and
  settles nothing. Season-settling Continue is the hub's own door ([issue
  #326](https://github.com/waigore/footballsim/issues/326) reverses [issue
  #180](https://github.com/waigore/footballsim/issues/180)). `BACK` stays the
  door that leaves the sheet. A single match report has no `CONTINUE`: it reads
  one fixture, not a day to move on from.
- The header band belongs to the title. `BACK` ends where the title starts, the
  phone's drawer door in between, and a title or caption that would reach the
  right-hand door is shortened with an ellipsis instead of being painted under
  it ([issue #180](https://github.com/waigore/footballsim/issues/180)).
- `CREATE SEASON` and a day's `CONTINUE` are also time-sliced, not blocking
  calls: the work steps across frames on a 12 ms budget (`LeagueBusyJob`, pumped
  by `LeagueBusy`), so the window keeps drawing and the door's count keeps
  moving while all eleven competitions are built or a 108-fixture day is played
  ([issue #875](https://github.com/waigore/footballsim/issues/875)). A save whose
  create was interrupted stays `building` and is dropped from the load list, and
  a Continue interrupted mid-day reopens and finishes the same day, because each
  fixture commits in its own transaction. A Continue that is resumed after the
  save was closed finishes the same day on the same table, because the league
  mean is rebuilt from the save's squads when the day starts. `BACK` does no
  heavy work: it takes the same lock and flips to `◌ WAITING`, but the page
  changes on the frame after its label is painted, so it never shows a count.

### The hub's own line

The hub names its page, not the save ([DR-20261127-03](dr-20261127-03)).

- The title is `Today's Fixtures` on every season, in title case — every other
  league sheet's title is an upper-case kicker. The save's name never titles the
  page, so a save called one thing can never read as another competition's hub.
- The caption is the day and the ledger: `26/SEP/2026 · 60 OF 380 PLAYED`, with
  `FINISHING THE WATCHED MATCH` while a left-behind watch settles. It carries no
  per-league gameweek text, so it cannot grow one chip per active league.
- Under the header is the hint line and nothing else: `CLICK A GAME TO SWITCH
  AUTO / WATCH` on a desktop, `TAP …` on a phone, or `CONTINUE OPENS THE NEXT
  WATCH` while a watch is pending. The title is never repeated there, and a day
  with nothing to say paints no line.
- Every fixture group opens with its league's heading — the competition's name
  and its gameweek, `PREMIER LEAGUE · GW 7` — on a one-league day as much as on a
  mixed one, so the list always says what is being simulated and which round of
  it. The gameweek lives on that heading, which is why the caption no longer
  lists it.
- A pending row starts its clubs at the row's own inset when the season has no
  kick-off time to print (a real-fixture save stores none), and after the time
  itself when it has one — never a fixed empty slot, and set once for the whole
  list so one long time never indents a single row. The gutter is always painted:
  a settled row prints `FT` there (or `FORFEIT` / `VOID`), never the time it was
  due to start, so no row leaves a blank slot ([issue
  #970](https://github.com/waigore/footballsim/issues/970)). The away name takes the
  scorecard's away band and the `v` sits on the row's midline; the result block
  that replaces the row at full time keeps both bands, so the day does not jump
  sideways at the whistle for either name ([issue
  #309](https://github.com/waigore/footballsim/issues/309),
  [DR-20261203-11](dr-20261203-11)).

## Table readings

| Reading | Columns | Default |
|---------|---------|---------|
| **Compact** | `#`, club, `P W D L GF GA GD PTS` | Phone |
| **Full** | `#`, club; **OVERALL** `P W D L GF GA GD PTS`; **HOME** `P W D L GF GA`; **AWAY** `P W D L GF GA` | Desktop |
| **Form** | `#`, club, the last five results as `W` / `D` / `L` pips, `PTS` | — |

- The gold door in the bottom bar is the reading on screen; the other two switch
  to theirs.
- Tap any number column header to sort by it; tap it again to reverse. `#` is never
  sorted: it always shows the official league place, and the coloured zone bands
  stay on that place whatever the list order.
- The place number sits beside its band, never on it: every reading puts the band
  at the row's own edge, the number one indent in, then the club column. Ranks
  1–6 are the rows a player reads first, so their digits are painted on the panel
  like every other row's ([issue
  #308](https://github.com/waigore/footballsim/issues/308)).
- The reading, the sorted column and the direction are remembered **in the save**,
  so leaving the table or reopening the season brings them back. A save that has
  never been changed opens Compact on a phone and Full on a desktop.
- A sort chosen in Full is kept when the reading switches to Compact or Form, but
  those readings list the official order while that column is hidden: the strip
  never sorts by a number the player cannot see.
- Compact and Full show the same overall record; Full only adds the home and away
  splits. The numbers share the row's width, so eight of them fill it instead of
  crowding one end and leaving a dead gap before points.
- **Full** gives its numbers room: the club column is capped by the widest measured
  club name plus its flag inset and an 8-unit cushion, never narrower than 150,
  never wider than 30% of the row, and reduced when needed so every number column
  keeps a 30-unit pitch. The 22 number columns share the rest evenly at that
  pitch; a name wider than the cap ellipsizes. Compact and Form keep their
  current share.
- **Full** uses one ink ladder: group captions and unsorted heads read `soft`,
  every number reads `text` with `PTS` in the bold, larger face, and the sorted
  head stays gold. No `dim` ink appears in the Full grid.
- **Full** paints a faint zebra band behind every second displayed row, counted
  after sorting and continuing across the top-six divider, so a club's band
  tracks across its overall, home and away groups. Compact and Form paint none.
- A league tab always paints its competition's short code, never an ellipsized
  full name. Codes are unique across the whole competition catalogue. When the
  strip outgrows the sheet it scrolls sideways by drag or wheel, keeps the
  selected code in view, shows an edge chevron while more codes wait, and stays
  pinned while the column heads pan. A mouse hover or a touch long-press reveals
  the full competition name; a long-press that showed the name does not also
  filter, while a normal tap still filters.
- **Form** answers one question the record cannot: who is on a run. Each row
  carries the club's **last five** results as one pip each, `W` in green, `D` in
  grey, `L` in red, **oldest first** with the most recent beside the points they
  earned; a caption under the head band, `LAST 5 · OLDEST FIRST`, names the
  order. A club with fewer than five results shows the pips it has, and a club
  with none shows an em dash — nothing is invented and no placeholder box reads
  as a defeat ([DR-20261128-12](dr-20261128-12)).
- The form comes from the save's own played fixtures in calendar order — the
  same rows the table, the roundup and the club page read — so the pips never
  disagree with the record. The `FORM` head carries no sort door: the reading
  lists the official order, and `PTS` still sorts when a player asks.
- A phone sheet keeps the whole record on one line: the number boxes and the air
  between them tighten before the club name does. Below that floor — a window
  narrower than a phone — the sheet pans sideways.
- A phone lays the club rows at one club per finger and the column band as a
  handhold of the same height, so a tap on a row or a header lands where it was
  aimed; the reading shows fewer clubs per screen and scrolls. A desktop keeps
  the dense pitch, twenty clubs and the whole record above the fold
  ([DR-20261126-05](dr-20261126-05)).
- On every pose the column-head stack stays pinned under the league (and group)
  tabs while the club rows scroll underneath — Full keeps its caption + head
  tiers together, Compact and Form keep their heads, and Form keeps
  `LAST 5 · OLDEST FIRST` with them. Sort taps stay on those pinned heads. When
  more clubs sit below the fold the sheet shows the shared `MORE BELOW` cue.
  Europe / CONMEBOL stage tables and encyclopedia tables obey the same sticky
  contract (wiki-style sticky when the head starts mid-sheet)
  ([DR-20261209-02](dr-20261209-02)).

## Results grid

A settled day's `RESULTS` is a scan, not a read: the list paints one compact
row per fixture holding only the home club's full name, the score and the away
club's full name. Goals, cards and injuries never appear on the list; the
fixture's own report, which still carries its two event columns, opens on click
or tap ([issue #680](https://github.com/waigore/footballsim/issues/680)).

- The grid is two columns whenever the sheet is wide enough for two readable
  columns of 460 design units, and one column when it is not — a 1280 × 720
  desktop pose splits, a 730 × 411 handset pose does not.
- Rows fill row-wise, left then right, so a day reads down the scorelines in
  order rather than down one long column.
- Each column keeps shared bands: the home name starts at the row's own inset,
  the score sits on the row's midline, and the away name is right-aligned to
  the same inset on the far side. Names line up down the grid, and a name too
  wide for its band is shortened with an ellipsis rather than pushing the score
  off the midline.
- **Every list that puts both clubs on one line reads these bands**, not only
  the settled roundup: Today's Fixtures, Europe Tonight and a Calendar day place
  a pending row's home name at the row's inset, its `v` on the row's midline
  where the score sits on a played row, and its away name right-aligned to the
  same far inset. The left band reserves the list's kick-off gutter — set once by
  the widest token the list prints, a kick-off time or a settled row's `FT` — and the right band reserves the
  AUTO / WATCH chip lane, which is also why a pending row never paints under its
  chip. A cup draw works the same way with one extra column: the pot label takes
  a single column sized by the widest pot in that list, and every pair's home
  and away names sit on the bands regardless of the label. A name too wide for
  its band is trimmed with an ellipsis in every case; no name is allowed to move
  the midline or the opposite edge.
- **The whistle never moves a name.** A pending row that settles keeps both
  name bands when it becomes the played scorecard, on the hub and on a Calendar
  day alike, so the day does not jump sideways at full time — now for both names,
  not only the home one ([DR-20261203-11](dr-20261203-11)).
- On a touch build the row is a thumb's height; a desktop row is one line of
  type.
- A new competition heading starts a fresh grid, so every fixture stays under
  its own league's block.

Today's Fixtures, a Calendar day's fixture list and Europe Tonight read the same
column rule: the same two columns on a wide sheet, one on a narrow one, the same
left-to-right fill and the same full-width league heads that restart the grid. The
hub draws its unplayed games as the planner row with the `AUTO`/`WATCH` door and a
played game as the same compact scoreline; the Calendar keeps its result cards
with their event columns and only shares the placement. Every one of them places
both names on the shared bands, so the kick-off time and the toggle chip each
reserve their lane once for the whole list
([DR-20261203-11](dr-20261203-11)).

## Competition headers

Competition headings are the fast way from a fixture list to the competition's
own page. The same rule covers Today's Fixtures, Daily Results and the Calendar
day list:

| Competition | Heading opens |
|-------------|---------------|
| Active domestic league | League Table with that league's tab pre-selected |
| Active domestic cup or supercup | That cup's Domestic Cup hub |
| Active UEFA, CONMEBOL or AFC competition | That competition's continental stage hub |
| Friendly tournament (Audi Cup, Emirates Cup, International Champions Cup, hosted nation cups) | Its Friendly Tournament Hub ([Friendlies (pre-season)](friendlies)) |
| One-off `FRIENDLY` fixture, inactive or unknown competition | Nothing; the heading stays plain with no chevron or hover |

Clickable headings paint a trailing `›`, highlight on desktop hover, and grow to
a 44-unit hit row on touch. `BACK` from the destination restores the previous
screen, its scroll position, active filters or selected calendar day.

## Results filters

A settled day's `RESULTS` opens on the whole day. When that day spans more than
one competition, a strip of chips sits under the header and stays there while
the list scrolls: `ALL` plus one chip per competition that has results, labelled
the way the Stats chips are and shortened to `PL` / `LL` when the chip is
narrow. A narrow chip falls back to a short code that stays distinct for every
competition in the catalogue. Choosing a chip cuts the list to that league and keeps its league
heading; choosing it again, or `ALL`, restores the whole day. A `FOLLOWED` chip
appears when the day has a match with a shortlisted club and keeps only those
matches; it combines with a league chip, and a league with no followed club then
says `No results match these filters.`. A single-league day hides the
competition chips — there is nothing to choose — and offers `FOLLOWED` only when
it can change the list. The filters belong to the visit, not the save: opening
another roundup starts on `ALL` with `FOLLOWED` off ([issue
#406](https://github.com/waigore/footballsim/issues/406)).

## Today's Fixtures filters

A crowded day's `Today's Fixtures` can be narrowed in place
([DR-20261205-03](dr-20261205-03)). When the day spans two or more
competitions, a strip of chips sits under the header and stays there while the
list scrolls: `ALL` plus one chip per competition that plays today, in today's
plan order, each carrying its fixture count (`ALL (40)`, `UCL (14)`,
`UECL (26)`). Choosing a chip cuts the list to that competition and keeps its
own heading (`UEFA NIGHT · CHAMPIONS LEAGUE · Q1`); choosing it again, or
`ALL`, restores the whole day. A single-competition day shows no competition
chips — there is nothing to choose.

A `FOLLOWED` chip appears whenever the day has a match with a shortlisted club,
even on a single-competition day, and keeps only those matches; it combines
with a competition chip. If a combined filter matches nothing the list says
`No fixtures match these filters.` and the strip and `CONTINUE` stay live.

The strip scrolls sideways when a busy day outgrows the sheet, so chips keep a
readable width instead of squashing or stacking into a second pinned row; on a
phone each chip is a thumb's height. A narrow chip falls back to a short code
that stays distinct for every competition in the catalogue; the count drops
before the code truncates.

The filter never changes the sim. `CONTINUE` still plays the whole unfiltered
day, `SUGGEST WATCHES` still reads the whole day, and the hint line still reads
the whole day (so `CONTINUE OPENS THE NEXT WATCH` shows even when a watched game
is hidden by the filter). While a filter is on, the list keeps the full-day
context on a line such as `SHOWING 14 OF 40 TODAY · CONTINUE PLAYS ALL`. The
filter belongs to the calendar day: it survives returning from a report, the
Tables, the Calendar, Europe or a briefing, and resets to `ALL` with `FOLLOWED`
off when the date advances (including after a Watch briefing exit or
Auto-advance pause lands on a new day) or another save opens; picking a competition with no
fixtures today also falls back to `ALL`.

## Storyline cues

Today's Fixtures, Results and Match Report surface matchday storylines from
saved data ([DR-20261217-02](dr-20261217-02)): a scrollable whole-day headline
strip (collapses to zero height when nothing qualifies), at most one compact
rounded tag pill on a second sub-line inside qualifying rows, and a Match Story
header on competitive reports. Pills use theme tokens only — gold for peak
stakes/drama, alert for relegation/hot seat/ten-man win, live accent for
giant-killing/comeback/streak — with ≥ 8 u left/right and ≥ 4 u top/bottom inset
and no corner-breaking edge stripes. Filters never change headline selection;
tapping a headline card whose row is filtered out still toggles, opens the
briefing or opens the Match Report directly. The pre-season window stays dark
(no headline strip, row tags or `SUGGEST WATCHES`). On touch, the hint,
`SUGGEST WATCHES` (its own full-width band below the hint), headline strip,
Results roundup and Match Report scoreline all clear the global search field;
pill text stays centred inside its pill and Match Report header flags hide
when leaving a report. See [Season](season#matchday-storylines).

## Dates

The hub caption, the table header, the load rows, a roundup header and a
report's kick-off line all show the date one way: `D/MMM/YYYY`, no zero padding
(`17/OCT/2026`).

- Hovering the date shows its weekday in a small bubble (`SAT`); on a phone,
  press and hold the date for the same bubble. Releasing puts it away.
- The calendar's month title (`OCTOBER 2026`), its day numbers and kickoff times
  are not dates and stay as they are.
- A fixture row shows a kickoff time when the calendar has one and stays blank
  when it does not — never a `MM-DD` scrap in the time slot.

See [UX date display](ux).

## New league

The wizard is one scrolling sheet: the save name, then `COMPETITIONS` and the
regions, then the calendar and the clock choices.

- The name field **opens blank**: the box paints `My League Sim` in dim type as
  a hint, and the first letter a player types is capitalised because the field
  starts empty ([DR-20261128-11](dr-20261128-11)). An untouched form saves as
  `My League Sim`; a typed name has its ends trimmed. A fresh save is not called
  `League 1`, because that reads as the English third tier the same sheet
  offers. A save already named `League 1` keeps that name: nothing renames a
  save on disk.
- Nations are grouped under **region headings** — Europe first — and every
  nation is one row: its name in caps, a **floor** select and a `CUPS` tick.
  Region order and the order of countries inside a region are authored, not
  alphabetical ([DR-20261203-10](dr-20261203-10)). A region with no seeded
  nation is not drawn.
- The **floor** is the lowest league simulated, and choosing it includes every
  league above it. Options read top-down and name what they buy, and the closed
  control prints the same string, so the cascade is legible without opening the
  list:

| Floor printed | The save runs |
|---------------|---------------|
| `PREMIER LEAGUE · 1 LEAGUE` | the Premier League |
| `CHAMPIONSHIP · 2 LEAGUES` | the Championship and the Premier League |
| `NATIONAL LEAGUE · 5 LEAGUES` | the whole English pyramid |
| `SEGUNDA FEDERACIÓN · 4 LEAGUES` | La Liga, La Liga 2, Primera Federación and Segunda Federación |
| `NOT IN THIS SAVE` | nothing from that nation |

- Saved custom competitions join the wizard. An attached-below custom league
  extends its country's floor list (e.g. `SUNDAY PREMIER · 6 LEAGUES`) and pulls
  the pyramid down into it. A `CUSTOM COMPETITIONS` section lists tier
  replacements (`REPLACE <tier> · <name>`), standalone leagues, cups and
  supercups; a second replacement of the same tier is disabled with
  `TIER ALREADY REPLACED`. Inline warnings stay scoped by link kind
  (`CLAIMS AN ACTIVE CLUB — …` for an attach/replace claim on any active shipped
  league, `DUAL MEMBERSHIP — FIXTURES MAY PILE UP` for a standalone league)
  ([Custom competitions](Custom-Competitions)).
- An open list is an **overlay**: no row on the sheet moves, the list is capped
  at about five options and scrolls, it flips up when there is no room below,
  the body does not scroll while it is open, and it never paints under the
  pinned door bar. A press outside closes it. `Esc` and `BACK` close the list
  before they leave the page.
- The `CUPS` tick is disabled in place, with `CUPS NEED A LEAGUE`, while its
  nation is off. The choice is remembered: turning a nation off and back on
  never silently switches its cups on
  ([Domestic cups and supercups](domestic-cups)).
- **Each region heading carries one `ALL` tri-state tick** on its right edge: a
  tick when every nation there is on, a dash when only some are, and an empty box
  when none are. A press on a dash or an empty box **fills that region only**:
  every nation drops to its deepest floor, its remembered cups-off choices are
  cleared so its cups run, and the region's continental control switches on when
  its data is available. A press on a tick **clears that region only**: every
  nation becomes `NOT IN THIS SAVE`, its remembered cups choices are wiped, and
  the continental control goes off with the floors. The other region never moves,
  and there is no confirmation because one fill press reverses it. A per-nation
  `CUPS` tweak made after a fill stays until the next fill or clear on that
  region. `UNGROUPED` nations get no select-all control.
- **Every nation off** dims `CREATE SEASON` and shows
  `Pick at least one nation to include.` The wizard never substitutes a league
  of its own, so a season is never created behind the player's back. This
  replaces the old "the last selected league off is refused" rule.
- `UEFA CLUB COMPETITIONS (2026/27)` sits at the foot of the Europe block as
  that region's continental control, with `ADDS UCL · UEL · UECL` beneath. It is
  live only while at least one European nation has a floor; otherwise it is
  disabled with `NEEDS A EUROPEAN NATION` and adds nothing
  ([UX — Europe](europe)).
- `SOUTH AMERICA` is a second region group beneath `EUROPE`, with Brazil and
  Argentina as nation rows (floor select and `CUPS` tick) and its own continental
  control at the foot of the block: `CONMEBOL CLUB COMPETITIONS (2026)`, sub-label
  `ADDS LIBERTADORES · SUDAMERICANA · RECOPA`. It is live only while Brazil or
  Argentina has a floor; otherwise it is disabled with
  `NEEDS A SOUTH AMERICAN NATION` and adds nothing
  ([UX — CONMEBOL](ux/conmebol), [CONMEBOL club competitions](conmebol)).
- **`SEASON START`** is a wizard control in the footer, above `CREATE SEASON`: two
  choices, `EUROPE · JUL 2026` and `SOUTH AMERICA · JAN 2026`
  ([Season](season) §Season Start). It **auto-tracks** the continent with strictly
  more active domestic leagues (Europe on a tie) until the player picks one, then
  locks that choice and reads a short caption — `DEFAULT: EUROPE`,
  `DEFAULT: SOUTH AMERICA`, or `CUSTOM OVERRIDE`. It is **always enabled**,
  including in a single-continent save; overriding a single-continent save to the
  other hemisphere's start prints a one-line kickoff note naming the season that
  continent will open (`SOUTH AMERICA KICKS OFF JAN 2027`).
- **Wide windows place up to three nation rows side by side**; a narrow window
  stays one column. Row height follows the touch target, so a phone gets
  finger-sized rows and a desktop a denser one. Every control answers exactly
  the rect it paints.
- A sheet too short to show the whole form **pins `CREATE SEASON` in a bar at
  its foot** and scrolls the regions between the header and that bar, so the
  door that finishes the form is on screen from the first frame. The `FIXTURES`
  row travels with the door: when the bar would reach it it holds it too, and
  the door sits below the chips, so `REAL FIXTURES` and `GENERATED` are always
  clickable and never answer the door instead. A phone whose tail is far below the fold keeps the
  shallow bar and scrolls to those rows. While rows remain below the fold the
  list paints a `MORE BELOW` fade and rule; it goes once the last row is
  reached. A sheet that shows the whole form keeps the door in the flow and
  draws no bar — a desktop window is unchanged
  ([DR-20261128-08](dr-20261128-08), [#804](https://github.com/waigore/footballsim/issues/804)).

See [DR-20261203-10](dr-20261203-10) and [DR-20261126-18](dr-20261126-18).

## Place custom clubs

Shown after `CREATE SEASON` only when valid custom clubs exist
([Custom clubs](custom-clubs), [DR-20261222-04](dr-20261222-04)).

```text
[ BACK ]  PLACE CUSTOM CLUBS        1 SWAP · OPTIONAL  [ SKIP ] [ CREATE SEASON (1) ]
ACTIVE SWAPS
[ REDWOOD ATHLETIC → REPLACES ARSENAL (PL)  × ]
YOUR CUSTOM CLUBS · TAP TO SELECT   | [ SEARCH CLUBS            ]
| Harbour Rovers        [SELECTED]  | [ • PL ]
| Redwood Athletic                  | ACTIVE LEAGUE CLUBS
|   PLACED → ARSENAL (PL)           | AFC Bournemouth          [ SWAP ]
                                    | Redwood Athletic         [ UNDO × ]
                                    |   WAS ARSENAL
```

- The header sub-line reads `OPTIONAL · SKIP TO KEEP EVERY CLUB` until a swap
  exists, then `n SWAP(S) · OPTIONAL`.
- Under 960 units the panes become `CUSTOM CLUBS (n)` / `LEAGUE CLUBS` tabs
  beneath the swaps strip; selecting a club jumps to the league tab, and `SWAP`
  with nothing selected jumps back with `Select a custom club first, then tap the
  club it replaces.`
- Chips and door labels use the reading size (13), not the 9-unit badge size.
- `Esc`/`BACK` clears a search first, then returns to the wizard.
- Custom league slots from the selected custom competitions are eligible swap
  targets, so a custom club can replace a club inside an attached, replacement
  or standalone custom league.
- Saved custom clubs already used as a competition participant are hidden from
  `YOUR CUSTOM CLUBS`, with `N CLUB(S) HIDDEN — ALREADY IN A CUSTOM COMPETITION`
  above the list; a club is used at most once per save.

## Load League block and Hub drift notice

- A save whose custom club or custom competition file is missing or invalid
  stays on Load League with a red banner above the list: `! Cannot open
  "<save>":`, then the club or competition line, then the file path on its own
  line.
- A save whose custom club or custom competition file was edited opens normally;
  the Hub shows a two-line `i` notice under the filter chips with `DISMISS  ×`
  on the right. Dismissing hides both notices for this save.

## Flow

1. **New league** → name it, set a floor per nation under Europe and tick the
   cups you want (the floor keeps each chain whole), pick the calendar → the
   hub opens on gameweek one.
2. **Plan** the matchday: tap a fixture's chip to switch `AUTO`↔`WATCH`; tap a
   watched fixture to open the match viewer. `SUGGEST WATCHES` picks the top
   3–5 storyline fixtures across the day and arms them on `WATCH` without
   clearing existing choices ([DR-20261217-02](dr-20261217-02)). A club on the **Teams of Interest**
   shortlist has its games on `WATCH` by default — league, cup and UEFA alike —
   and its name is gold wherever the season lists clubs. Turning Watch off on a
   followed tie opens the `STOP WATCHING?` sheet ([DR-20261224-05](dr-20261224-05)):
   its body reads `<HOME_ABBR> v <AWAY_ABBR> — choose how far this goes.`, or
   `<HOME_ABBR> v <AWAY_ABBR> — <OTHER_ABBR> still prefers Watch, so this match
   stays Watch.` when both sides are followed, only one `ALL FOR <ABBR>` row is
   ticked and the other side still prefers Watch; the single-line choice rows are
   `THIS MATCH ONLY` (ticked by default) and `ALL FOR <ABBR>` for each followed
   side, home then away; the doors are `CONFIRM` (danger) and `CANCEL` (plain).
   Turning Watch on for one fixture skips the confirm and leaves the club
   preference as it was. When a cup or UEFA round draws, its new ties install with interest
   already re-synced, so a followed club's new tie takes its club default and,
   when on Watch, holds the clock. **Hold** a club's name — press and hold on
   touch, click and hold with a mouse — for its card (`FOLLOW <ABBR>` /
   `STOP FOLLOWING <ABBR>`); a short tap on the name still opens the row it
   belongs to, and the team page carries the same door in its header
   ([Season](season), [DR-20261125-12](dr-20261125-12)). A **player's** name
   holds to the same grammar: the card wears the `PLAYERS OF INTEREST` eyebrow
   and one `STAR PLAYER` / `REMOVE STAR` door; a short tap still opens the
   player page, and starred names turn gold on the pitch, in leader tables, on
   report lines and in transfer rows
   ([UX §Holding a club or player name](ux#holding-a-club-or-player-name)).
3. **Continue** settles every `AUTO` fixture due today and then opens the next
   **Watch** the day still holds — the hint line reads `CONTINUE OPENS THE NEXT
   WATCH` while one is pending, so the main door never looks idle. When the day
   has only `AUTO` fixtures left, Continue shows the roundup and moves the clock.
   The roundup's own `CONTINUE` leaves it for Today's Fixtures on the day the
   clock already stands on — the next fixtures are read and set to Watch/Auto
   before anything else is played ([issue
   #326](https://github.com/waigore/footballsim/issues/326)).
4. **Full time** in a watched match keeps the broadcast's `FULL TIME` card
   (`PRESS SPACE` / `TAP TO RETURN TO THE SEASON`). The result is already saved;
   dismissing the card hands the hub that same day, played rows reading `FT` and
   the score, so the watched result and the day's `AUTO` results are read
   together. The next Continue moves the clock on.
5. **Leave a watched match** with `MENU` (or the match's own menu door): the hub
   comes straight back and plays the rest of that match out at its fastest behind
   the sheet. The caption reads `FINISHING THE WATCHED MATCH` until the result is
   saved, then today's fixtures and reports carry it like any other watch. The
   broadcast's single-match doors do not apply here: `Change teams`/`TEAMS`/`T`
   and `Restart`/`R` are dimmed and answer nothing, so `MENU` and the full-time
   card are the two ways out ([DR-20261128-14](dr-20261128-14)).
6. **Browse**: table, calendar, any played fixture as a historical report — and
   any club row (on the hub's table column or the full table) opens that club's
   team page, whose `‹ BACK` / `Esc` / `✕` returns to the season exactly where it
   was left. Inside the season, `BACK` walks the pages already visited: a report
   returns to the table, calendar or Stats that opened it, and the trail stops at
   the hub ([DR-20261125-18](dr-20261125-18)).
7. **Leave the season** with `SYSTEM` (left panel) → `MAIN MENU`; `BACK` never
   does it. The season stays loaded: the menu leads with `RESUME SEASON`, which
   reopens Today's Fixtures (the podium once the season is complete), and
   `NEW LEAGUE` asks `START A NEW SEASON?` first because the old save stays on
   disk ([DR-20261201-01](dr-20261201-01)). The dialog's other actions: `QUICK SAVE` stamps the save in place,
   `SAVE AS` writes a named copy and leaves the season on its own file, `LOAD`
   swaps saves (the old one unloads first), `QUIT` opens the shell's quit confirm.
8. **Finish**: the last result's card is dismissed, the next Continue opens the
   podium. `MAIN MENU` leaves it waiting and `RESUME SEASON` reopens the podium;
   **Load league** reopens the save.

## Actions

| Action | Mouse / keyboard | Touch |
|--------|------------------|-------|
| Choose a door or chip | Click, or `Enter` on the hub | Tap |
| Type the save name | Keyboard while the wizard is open | Tap `SAVE NAME` → the on-screen keyboard opens on the name it holds; its gold caret marks the box the typing lands in |
| Type a Save As name or a club search | Keyboard while the field is open | Tap `SAVE AS` (the keyboard opens at once) or `SEARCH CLUBS` |
| Put the on-screen keyboard away | n/a | Tap anywhere else, press BACK, or leave the sheet; tap the field again to bring it back |
| Back / previous page | `Esc`, `Backspace`, or the BACK door → one page back inside the season; at its root the door is dimmed and the keys do nothing | Tap BACK |
| Leave the season | `SYSTEM` in the left panel → `MAIN MENU` (the season waits; `RESUME SEASON` or `Enter` reopens the hub) | Tap the panel tab, `SYSTEM`, `MAIN MENU`, then `RESUME SEASON` |
| Continue on the hub | `Enter` | Tap CONTINUE |
| Stop an Advance to date | Click the header door while it runs, or `Esc` (not `Backspace`) — it stops at the next clean day boundary | Tap `STOP · <N>`; the phone's Back key/swipe does nothing during the advance |
| Leave a roundup | Click `CONTINUE` → Today's Fixtures for the next day, or the `STATS` list that opened it; nothing is settled | Tap CONTINUE |
| Dismiss a full-time card | `Space`, `Enter`, `Esc` or a click → the hub, on that day | Tap anywhere |
| Leave a watched match | `M`/`MENU` (or the hub's own door) → the season, while the rest of the match finishes and saves | Tap MENU |
| Open a club's team page | Click a club row on the hub table or the full table | Tap the row |
| Follow / unfollow a club | Hold a club's name (`FOLLOW` / `STOP FOLLOWING` on its card), or the team page's header door, while a season is open | Press and hold the name; tap the card's door, or the header door |
| Turn a followed fixture to Auto | Click its `WATCH` chip, then choose `THIS MATCH ONLY`, `ALL FOR <ABBR>` for each followed side, or `CONFIRM` / `CANCEL` in the `STOP WATCHING?` sheet; `↑`/`↓`/`W`/`S`/`Tab` cycle the choices and doors, `←`/`→`/`A`/`D` move between `CONFIRM` and `CANCEL` on the door row, `Space`/`Enter` picks the focused choice or door, and `Esc`/`Backspace` cancels. The hint reads `↑/↓ MOVE · ENTER SELECT · ESC CANCEL` | Tap the `WATCH` chip, tap the choices (one or both sides), then `CONFIRM`; `CANCEL` leaves it on Watch. The hint reads `TAP A CHOICE, THEN CONFIRM`; tapping the scrim does nothing |
| Restore a club's Watch | Click `WATCH ALL` on the club's Teams of Interest row | Tap `WATCH ALL` |
| Turn a followed fixture back to Watch | Click its `AUTO` chip; no confirm, and the club preference stays as it was | Tap the `AUTO` chip |
| Star / unstar a player | Hold a player's name (`STAR PLAYER` / `REMOVE STAR` on its card), or tap the Player Wiki header star, while a season is open; the shortlist's `SEARCH PLAYERS` and `REMOVE` do the same | Press and hold the name; tap the card's door, the header star, or the sheet's `REMOVE` |
| Open the season update brief | It opens by itself after `NEW SEASON` when a starred player retired | Same |
| Switch the table reading | Click `COMPACT`, `FULL` or `FORM` in the table's bottom bar | Tap the door |
| Sort the table | Click a column header; click again to reverse | Tap the header |
| Watch a goal | Click the `▶ PLAY` chip beside it, or press `1`–`9` for that goal | Tap the chip |
| Leave a goal clip | `S` skips it, or it ends by itself → the report, where it was left | Tap skip, or wait |
| Delete a save | Click the row's `X`, then `DELETE` (`Enter` answers it) | Tap `X`, then `DELETE` |
| Put a delete away | `CANCEL`, `Esc`, `Backspace` or `BACK` → the list, untouched | Tap `CANCEL` |
| Save or swap a save | Click `SYSTEM` in the left panel, then a row | Tap the `NAV` door, then `SYSTEM`, then the row |
| Open or close the left panel | Click the tab on the left edge | Tap the `NAV` door in the header |
| Leave the team page | `‹ BACK`, `Esc`, `Backspace` or `✕` → the season, where it was left | Tap BACK or ✕ |
| Scroll a sheet | Wheel, trackpad pan, drag, `↑`/`↓`, `Page Up/Down`, `Home/End` | Drag a finger |
| Pan a wide table sideways | Drag, or a trackpad pan | Drag a finger |

## States

| State | Feedback |
|-------|----------|
| No saves | The load list says to start a New League |
| Followed club's game | The row's club name is gold and the chip reads `WATCH` by default; a tap on the row opens the match, and the chip opens the watch confirm. An opted-out followed tie reads `AUTO` and is auto-simmed |
| Follow card open | The card sits under the held name (above it when there is no room), naming the club and stating `FOLLOWED · ITS GAMES DEFAULT TO WATCH` or `NOT FOLLOWED · FOLLOW TO DEFAULT ITS GAMES TO WATCH`; every press belongs to it — the door writes, anything else dismisses, `Esc` puts it away |
| Player star card open | The card wears `PLAYERS OF INTEREST`, the player and his `POS · OVR`, and `STARRED · PINNED AT THE TOP OF TRANSFERS` or `NOT STARRED · STAR TO PIN IN TRANSFERS`; its one door writes the star and every other press dismisses. A starred name is gold wherever the season lists the player |
| Season update brief | After `NEW SEASON` with one or more starred retirements, the brief lists each `RETIRED · REMOVED FROM SHORTLIST` until `CONTINUE` or `PLAYERS OF INTEREST`; reloading before dismissing reopens it, and with none it never appears |
| Watched fixture pending | The hub keeps its date; the chip reads `WATCH`; the hint line under the title reads `CONTINUE OPENS THE NEXT WATCH` |
| Watched match at full time | The broadcast keeps its `FULL TIME` card, its line reading `PRESS SPACE` / `TAP TO RETURN TO THE SEASON`; no match control acts on the ended game |
| Watched match left early | The hub comes back at once, its caption reads `FINISHING THE WATCHED MATCH`, and CONTINUE waits until the result lands by itself |
| Busy door | `CREATE SEASON` / `CONTINUE` flips to `◌ CREATING` / `◌ CONTINUING` with live **phase and progress** — `◌ MATCHES 18 / 64`, `◌ DRAWS 3 / 8`, `◌ ROLLING OVER 12 / 30` — dimmed, and the screen takes no other door, key or scroll until the work lands; the counter updates as the work steps, at most every 250 ms, so a heavy Europe + South America day never looks frozen; the label and input come back on every exit, error included |
| Advance to date running | The header door stays live and reads `STOP · <N>` (days remaining, counting down), the calendar line reads `<CURRENT_DATE> · <N> LEFT`, and `BACK` stays dimmed; on stop the door flips to dimmed `… STOPPING` and the line reads `STOPPING AFTER <CURRENT_DATE>` until the settling day finishes, then the Calendar lands on `STOPPED AT <date>` with that day selected and unplayed ([DR-20261206-01](dr-20261206-01)) |
| Day played | Every row reads `FT` with its score, and each side's goals, cards and injuries sit in a column under its name; no `AUTO`/`WATCH` chip is left to press; CONTINUE moves the clock on |
| Season root | The hub of an open season (or a reopened podium) is the first page: BACK is dimmed and takes no press, and the keys do nothing |
| Broken save | The load screen reports that the save could not be opened |
| Save written | The System sheet paints `SAVED <time>` or `SAVED AS <name>`, without a modal |
| Save refused | The System sheet says the save could not be written, or asks for a name |
| Delete asked | `DELETE SAVE?` draws over the list and names the save; `DELETE` removes it (unloading the open season first), `CANCEL` / `Esc` / `BACK` leaves the list exactly as it was. A press, scroll or key behind the dialog does nothing |
| **QUIT** raised | The confirmation draws over the sheet that raised it and answers `Esc`, `CANCEL` and `QUIT`; cancelling returns to that sheet with the season still in memory |
| Season complete | Reopening the save lands on the podium; the Stats sheet carries its `PODIUM` door |
| Report with no events | The report keeps its score line and prints nothing under it — no filler text, no empty `▶` |
| Goal clip playing | The pitch returns with a `◀ REPLAY` banner and the clip's own commentary in the ticker; the scoreboard moves exactly when the clip's ball crosses the line |

## Platform notes

- Every door, chip and row is a tap target of at least 24 design units; the
  overlay scales so a phone tap is about 44 real units. On a touch build the
  hub's fixture rows, their `AUTO`/`WATCH` doors and `SUGGEST WATCHES`, the
  table's club rows and column headers, the panel's `NAV` door, every sheet's
  `BACK` / header primary, the Stats chips and month stepper, the calendar's day
  cells and month doors, the Teams of Interest and Players of Interest rows and
  their `REMOVE`/`WATCH ALL`/pager doors, the Player Wiki's compact 44×44 star
  toggle, the Watch-confirm choice rows and `CONFIRM` / `CANCEL` doors (44 design
  units on both desktop and phone), and
  the New League toggles and the table's three reading doors are laid at **44**
  design units or more; a desktop keeps its
  dense pitch ([DR-20261126-05](dr-20261126-05),
  [DR-20261128-02](dr-20261128-02), [DR-20261128-03](dr-20261128-03),
  [DR-20261224-05](dr-20261224-05), [UX](ux#tap-targets)).
- The hub drops the table column on a short viewport, so the fixture list gets
  the width; the drawer door stays in the header, clear of the rows.
- A result block splits its row into two equal event columns at every width,
  captioned by the clubs above them; a long name or an assist bracket is
  shortened inside its own column, never painted across the gutter.
- The table's compact, full and form readings all aim to show every column on a phone
  in landscape: the club column takes what the record leaves, and a longer name is
  shortened with an ellipsis. Portrait phones and narrow windows pan sideways
  instead.
- Any sheet taller than the viewport scrolls inside the band between the header
  and whatever bottom doors it owns (the table keeps its reading doors; the hub
  has none, so its body reaches the window's edge); the header, `BACK` and those
  doors stay fixed. Drag, wheel, trackpad pan and the scroll keys all move it
  ([ux](ux) scroll contract). An overflowing sheet ends 24 design units past its
  last real item (the podium extent starts after its 6-unit top padding; the
  desktop cup bracket ends at the last column's right edge and last tie's bottom
  edge); a fitting sheet adds nothing and does not scroll
  ([DR-20261224-07](dr-20261224-07)).
- On a narrow sheet the zone legend moves up beside the title, because the bottom
  bar belongs to the three reading doors.
- The `▶ PLAY` chip is 44×26 design units beside its goal, and the number keys
  do the same job, so neither touch nor keyboard depends on hover.
- A date's weekday bubble answers a hover with a mouse and a held press on a
  touch screen, so a phone reaches the same information ([ux](ux) date display).
- Nothing on the critical path needs hover.
- On a phone the system Back key takes the `BACK` door's step — one page inside the
  season, a dialog answered first, and nothing at the season root — and never ends
  the session ([UX](ux#the-phones-back-key), [DR-20261128-01](dr-20261128-01)).

## Teams of Interest Auto advance

Auto advance turns Continue into "advance to my clubs". It is effective only
when `save_meta.auto_advance == "on"` **and** the shortlist is non-empty; with
an empty shortlist (or the preference off) Continue is exactly the single-day
walk above.

| # | State when `CONTINUE` is pressed | Outcome |
|---|---|---|
| S1 | Auto advance on, a non-interest day | A chunked busy job with a live `STOP · <DATE>` door silently settles non-interest days until a stop |
| S2 | The day holds a followed fixture still on Watch | The day's other games settle, then the pre-match briefing opens |
| S2b | The last watched match on a match day finishes | `RESULTS` for that day; the next `CONTINUE` re-enters the priority list (ToI News first) |
| S2c | The day holds an opted-out followed fixture | The tie auto-sims with the day; no briefing opens |
| S3 | A manual `WATCH` on a non-followed fixture | Stops on that day's Today's Fixtures; the reason band names the manual watch |
| S4 | `STOP` mid-jump (or desktop `Esc`) | The current day settles cleanly, the clock lands on the next day, and Today's Fixtures reads `STOPPED AT <DATE>`; the phone's Back key stays quiet |
| S4b | A watched-matchday `fixtures` pause that opens no briefing | Today's Fixtures for the landed date, with stale report/roundup state and history cleared |
| S5 | Both ToI News and a followed fixture on the day | ToI News first; `CONTINUE` marks it viewed and lands on Today's Fixtures |
| S6 | Auto advance stored on, shortlist empty | Identical to today's Continue (one day, no reason band) |
| S7 | Auto advance off with a watched fixture | Identical to today's Continue |
| S8 | Auto advance off with no watch | Identical to today's Continue; the roundup opens when the day played |
| S9 | Season complete | Always stops on `PODIUM`; the next-season rollover keeps the preference, the shortlist, the watch preferences and per-club alerts |

**Stop catalog (strict priority):** complete season → unviewed qualifying ToI
News → an unplayed Watch fixture (followed default or manual) → `RESULTS` for a
watched matchday. An opted-out followed tie is auto-simmed, so it is not a
stop. There is no Results screen for skipped days.

**Landing from a resume sheet:** a `fixtures` pause on a watched matchday that
opens no briefing, and a cooperative `STOP`, always land on Today's Fixtures for
the landed date, whichever resume sheet started Continue — the league hub,
Results roundup, ToI News, Cups hub, Cup hub, Cup bracket, Europe hub, CONMEBOL
hub or AFC hub. The landing clears stale report/roundup state, report filters
and page history (so `BACK` is disabled at the hub root) and follows the
Today's Fixtures filter rule; `STOP` keeps `STOPPED AT <date>`
([DR-20261225-16](dr-20261225-16)).

**`STOP`:** the top-right `CONTINUE` morphs through `STOP · <DATE>` to
`◌ STOPPING`; `BACK`, the nav and the page are inert until the day settles.
Desktop `Esc` stops; the phone's system Back key does nothing.

**"You are seeing this"**: whenever Auto advance is effective, Today's
Fixtures, Results, ToI News and Transfers carry a right-aligned
`YOU ARE SEEING THIS ▾` pill below the header. It opens a reason tray grouped
by club — country flag + clickable Team Wiki name — and falls back truthfully:
after a stop it names the date and the way on; after a manual visit it says so
and lists the followed clubs.

**Persistence:** the preference lives in `save_meta.auto_advance` (never an
`advance_mode` key). New saves start on; an existing save defaults from its
shortlist. The setup screen and the mid-save Interest sheet hide the toggle at
zero clubs but always keep the stored value. Per-club transfer alerts live in
`league_interest_alerts`; the durable inbox lives in `interest_event`, with
`viewed` driving the anti-loop. The club watch preference lives in
`league_watch_pref` beside the shortlist, and the per-fixture marker on
`league_fixture.watch_choice`. The rules page is
[Season §Auto advance](season#auto-advance-and-the-toi-news-inbox); the
invariants are C-INT-04..11 in
[Interest constraints](interest-constraints).

The one-time setup is guarded by `save_meta.setup_done`: it is written `0` when
the wizard creates the season and `1` on `START SEASON` or `SKIP`. A force-quit
during setup re-opens the step once on the next load; once done it never
returns, including after rollover.


## ToI News flat cards

Injury, suspension, job and club-level transfer cards use a fixed-height flat
card: `CARD_H = 96.0` on desktop and `CARD_TOUCH_H = 104.0` on touch, with the
3 px left stripe from `y = 8.0` to `h - 16.0` (gold when unread, `panel_light`
when read) and four vertically spaced bands that clear each other by at least 8
design units:

- **Badge and date (baseline `y = 17.0`):** the badge starts at the left inset
  `14.0`; the date is right-aligned to end at `w - 12.0`; the badge width stops
  at least 8 units before the date's left edge.
- **Club line (baseline `y = 38.0`):** when the club has a mapped country flag,
  the 11-unit flag sits at top-left `(14.0, 27.0)` and the club name starts at
  `14.0 + flag_box(11).x + 6.0`. When there is no flag, no flag is drawn and the
  club name starts flush at `14.0`. `NEW` is right-aligned to end at `w - 12.0`,
  and the club-name width stops at least 8 units before `NEW` (or at `w - 12.0`
  when the card is read).
- **Headline (baseline `y = 58.0`):** left-aligned at `14.0`, width
  `w - 12.0 - 14.0`.
- **Detail (baseline `y = 78.0`):** left-aligned at `14.0`, width
  `w - 12.0 - 14.0`.

The ToI News sheet uses two card columns on desktop (width at least 930) and one
on phone. The record is [DR-20261219-02](dr-20261219-02).

## ToI News saga cards

Interest News groups transfer events into one card per saga key: `war|war_id`
when the deal carries a war id, otherwise `deal|deal_id`. War bids and resolve
live on the war card; a deal's signing, registration failure and clearance
completion live on that same card. A second failing deal for the same player
and club is its own saga, not a swallowed duplicate. Pre-existing club-only
`UNREGISTERED` rows stay orphan one-stage cards with no backfill. Loan event
kinds stay out of saga scope in v1; FFP, shed, relisted and released rows keep
flat `TRANSFER` cards.

The card shows the true move, never one row's club perspective: seller → buyer
is read from the war/deal record (`war.from → winning bidder`, `deal.from → to`).
Registration reasons are plain English (`squad list full`, `homegrown quota`,
`Italian club-trained quota`, `non-EU quota`, `work permit`, `FFP embargo`, and
so on); an unknown code reads `registration rules blocked the move`, never the
raw code. A war deal awaiting clearance reads `Deal agreed — waiting on
international clearance`; its signing later emits `Cleared and signed — move
completed`. A sealed signing that cannot register reads `Signed but not listed
— cannot register (<reason>)` and its tile shows the same reason as the latest
outcome. Missing counterparties never render `<null>`, an empty arrow or a lone
`→`; club-only events keep club-only prose.

The card shows the five newest stages oldest-first with `+N earlier stages` when
the saga has more, and the count stays correct when the 300-row feed window
cuts a saga. There is no scroll inside a card; the sheet scrolls. `Live
Interest`, the transfer hub band, is unchanged. The write path and invariants
are `C-NEWS-01..05` in [Market constraints](Market-constraints); the record is
[DR-20261215-01](dr-20261215-01).
