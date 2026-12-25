# UX

Screens, flows, and control behavior source of truth (P1/P5 presentation & agency).

UX describes **how the player reaches and perceives** change. Outcomes live in [Simulation rules](simulation-rules). Cite rules; do not invent sim results here.

Established by [DR-20261122-01](dr-20261122-01). How chrome is built — Controls, one Theme,
the state bus, and the canvas allowlist — is [DR-20261128-37](dr-20261128-37).

## Visual QA

- **Static VLM grading:** CI grades desktop screenshots against [UX — Visual rubrics](ux-visual-rubrics). Keep that page and `tools/ux_vlm/` YAML in sync.
- **Reserved bottom band:** every screen keeps a full-width 56-design-unit bottom band clear directly above the bottom safe-area inset in all builds ([DR-20261225-15](dr-20261225-15)). Fixed text, labels, footers, buttons, doors, HUD controls, bottom action bars, pinned strips, scrollbar tracks and `MORE BELOW` cues never enter it; backgrounds, dim scrims, the live match pitch and scrolling content passing underneath may. Debug-only occupants are `DebugBadge` (bottom-right, 8 units inside the safe area) and the capture banner (bottom-centre, 8 units above the safe area).
- **Non-match band clearance:** every stacked panel or form sheet on non-match chrome clears the adjacent chrome band (header, step rail, tab or chip bar, preview strip, footer door row) by at least 8 design units outer edge to outer edge, with panel content inset inside its own frame; the custom club and custom competition editors keep a 12-unit band rhythm on wide and narrow screens ([DR-20261225-02](dr-20261225-02)).
- **Inline colour picker and away kits:** colour rows on the custom club editor and custom competition Accent field expand a Controls-only inline picker with a 2D SV pad, a 44-unit hue grab zone, 44-unit quick swatches (8×2 wide, 4×4 under 440 units), hex input using the soft keyboard, and drag that never scrolls the form; custom club Step 2 adds, edits, reorders and removes up to three away kits, the preview shows configured away kits (portrait strip 104 units tall when present), and the form stays scroll-safe on every viewport ([DR-20261225-13](dr-20261225-13)).
- **Vertical centering:** on non-match chrome every single-line label, text input value, placeholder, caret, chip, search dropdown result row, empty-state note, and row or cell label sits vertically centered inside its own band at desktop, touch, and scaled display sizes. Touch bands stay at least 44 design units tall and re-center their text without enlarging it ([DR-20261225-12](dr-20261225-12)).
- **Interactive UI playtesting robot (`ui-playtest-e2e`, Tier 2):** `tools/e2e/ui_playtest.gd` drives `scenes/main.tscn` via real `scene._input(event)` events across desktop (`1600x900`, seed `1400`), phone landscape (`913x411`, `1401`), and phone portrait (`411x914`, `1402`), checking occluded/dead doors, scroll surfaces, clipped controls/text, overlaps, phone 44-unit tap targets, and flow stalls. Fails closed on unmapped or stale `tools/ux_vlm/screens.yaml` ids (`tools/e2e/ui_robot/coverage.yaml`) and new/stale `known_findings.json` rows ([DR-20261222-01](dr-20261222-01)). Local replay: `godot --headless --path . --script res://tools/e2e/ui_playtest.gd`.

## Screen map

| Screen | Page | Purpose |
|--------|------|---------|
| Main menu | [ux/main-menu](ux/main-menu) | Cold-start entry: Start Sim, Resume, Settings, Quit |
| Custom clubs | [custom-clubs](custom-clubs#custom-clubs-screen) | List, create, edit, duplicate and delete custom clubs; nine-step editor |
| Settings | [ux/settings](ux/settings) | Menu music volume, the match HUD show/hide switch, the match view (Highlights / Goals only / Full Match) and the display currency (GBP / EUR / USD / AUD), persisted in `user://` |
| Fixture picker | (documented on the match page) | Choose the two clubs and kick off; doors to the encyclopedia |
| Match viewer | [ux/match-screen](ux/match-screen) | Watch the simulated match as a broadcast |
| League dashboard | [ux/league-dashboard](ux/league-dashboard) | Table, leaders, clubs, results |
| Team dashboard | [ux/team-dashboard](ux/team-dashboard) | One club: season, tactics, squad, results, sim record |
| Player dashboard | [ux/player-dashboard](ux/player-dashboard) | One player: attributes, season, career, sim line |
| Manager dashboard | [ux/manager-dashboard](ux/manager-dashboard) | One manager by the person: his club or none, the board, the temperament that runs the dugout, career totals and spells |
| League season | [ux/league-season](ux/league-season) | New/Load League, the left panel (tables, calendar, Teams of Interest, Transfers, Jobs, Stats, System), hub planner, reports, podium |
| Europe | [UX — Europe](europe) | The three UEFA club competitions beside the season: hub, league-phase tables, qualifying with drop badges, knockout bracket, skippable draw ceremony, continental podium. Reached from the season's left panel `EUROPE` row; Europe keeps its own page history |
| CONMEBOL | [UX — CONMEBOL](ux/conmebol) | The three CONMEBOL competitions beside the season: hub, 8-group stage board, qualifying and bracket with drop badges, skippable draw ceremony, `CONMEBOL HONOURS` podium. Reached from the season's left panel `CONMEBOL` row; CONMEBOL keeps its own page history |
| Cups | [ux/cups](ux/cups) | The domestic cups beside the season: cups hub, cup hub, knockout bracket, skippable draw ceremony, cup nights on the calendar, domestic honours on the podium. Reached from the season's left panel `CUPS`; cups keep their own page history |
| Transfer market | [UX — Transfer hub](transfer-hub) | The market beside the season: window bands per association, news and rumours, free agents, top movers, the deal inspector with its god doors, club finances and squad, a player's contract and history; plus the war addition's `LIVE INTEREST` band and its `TRANSFER NEGOTIATIONS` sheet. Reached from the season's left panel `TRANSFERS`; the market keeps its own page history |
| Jobs hub | [UX — Jobs hub](ux/jobs-hub) | The managerial market beside the season: vacancies, shortlists, rumours, moves, contracts, unemployed, the episode inspector with `SACK` / `APPOINT` / `BLOCK`. Reached from the season's left panel `JOBS`; the hub keeps its own page history |
| Pre-match | [UX — Pre-match](ux/pre-match) | The briefing before a watched league match or a single-match kick-off: elevens, absences, quotes, news, CONTINUE / KICK OFF, and SKIP on a season Watch |

_(add `ux/<screen>` and link here)_

## Primary flows

_(none yet — add `ux/flows/<name>` and link here)_

| Flow | Page | Screens |
|------|------|---------|
| Cold start → match | this page | menu → Start Sim → fixture picker → KICK OFF → match |
| Back out | this page | match → `M`/`MENU` → menu; `Esc` → quit confirm; the phone's Back key takes the same steps, one per press |
| Prefs: music level, match HUD, match view, display currency | [ux/settings](ux/settings) | menu → settings → back |
| Browse the encyclopedia | this page | picker or match → league / club / player → back stack |
| Play a league season | [ux/league-season](ux/league-season) | menu → New League → wizard → hub → Continue/report → podium |
| Follow a domestic cup | [ux/cups](ux/cups) | hub → left panel `CUPS` → cup hub → draw / bracket → watch / report → podium |
| Follow the market | [transfer-hub](transfer-hub) | hub → left panel `TRANSFERS` → window band / feed / free agents → deal inspector → force / block / rewrite; a live war row → war sheet → force winner / block window |
| Follow the dugouts | [ux/jobs-hub](ux/jobs-hub) | hub → left panel `JOBS` → vacancies / shortlists / feed → job inspector → sack / appoint / block → manager page |
| Watch a match | [ux/pre-match](ux/pre-match) | hub → Continue → **briefing** → match → FULL TIME card → hub |
| Single match | [ux/pre-match](ux/pre-match) | menu → Start Sim → picker → KICK OFF → **briefing** → match |

**Cold-start flow.** Launch opens the [main menu](ux/main-menu), not the fixture
picker. **Start Sim** opens the picker; its **Back** returns to the menu, and
**KICK OFF** closes the menu shell and stops the menu music. **Settings** is the
only prefs surface — the menu music level, the match HUD switch, the match view
and the display currency; **Quit** and
`Esc` always raise a confirm first. From the match, the bar's `MENU` door (or
`M`) returns to the menu with the match paused and `RESUME MATCH` waiting as the
gold door under `Enter` ([DR-20261126-19](dr-20261126-19)); `Esc`
on the match raises the same quit confirm.

**Match flow.** Nothing that is watched starts on the press that asks for it
any more: a league **Continue** that reaches a **Watch**, and the picker's
**KICK OFF**, both raise the [pre-match briefing](ux/pre-match) first. Its
`CONTINUE` / `KICK OFF` starts the sim. On a season Watch, `SKIP` settles that
fixture through the AUTO path and `BACK` / `Esc` leaves without starting; both
land on **Today's Fixtures** for the current date whichever league sheet opened
the briefing, clearing stale report/roundup state, report filters and page
history while same-day hub filters stay. A picker briefing returns to the picker
without starting and a friendly briefing has no `SKIP`. Auto-advance `fixtures`
and `STOP` pauses from any resume sheet (including the AFC hub) also land on
Today's Fixtures for the landed date, with `STOPPED AT <date>` after `STOP`
([DR-20261225-16](dr-20261225-16)). A Continue day with nothing to watch still
settles on the same press.

**Browse flow.** The sheet is a modal surface: opening it pauses the match (or
keeps the fixture picker underneath) and closing restores exactly what was
showing. Forward navigation is a stack with a clickable crumb trail; `BACK`,
`Esc`, `Backspace` and `←` walk it back one page, and closing from the first
page returns to the caller. Every row and chip is a tap target — nothing on the
critical path needs hover.

## Reading size

Every screen **outside the match** is one reading surface: the main menu,
settings, quit confirm, league hub, table, fixtures/calendar, match report,
full-time summary, encyclopedia and fixture picker.

- Type and chrome stay comfortable to read at a normal desktop distance. No
  caption, key hint or secondary line is a hairline: ten design units is the
  floor, and the shared paint primitives lift anything smaller to it
  ([DR-20261125-05](dr-20261125-05)).
- They grow with the window. A larger window enlarges them; a window with fewer
  density points than the reference never shrinks them below the reading base.
- **Chrome never crowds out the reading.** A non-match header is measured from
  the doors and the band it draws, not fixed to a desktop number, so on a phone
  the body starts where the chrome ends: a strip of territory doors belongs
  in that band rather than at the top of the scroll
  ([DR-20261128-06](dr-20261128-06)).
- They are drawn at device pixels. Every surface here, and the broadcast HUD
  with it, is laid out in the design space and then scaled up by the window
  stretch and a layer transform; glyph atlases follow the scale of the surface
  on screen, so type is rasterized at the density it is really drawn at rather
  than magnified from a smaller one. Sharpness is a raster rule: it never moves a
  glyph, so no caption re-flows ([DR-20261127-05](dr-20261127-05)).
- The broadcast HUD keeps its own sizing and is **not** part of this principle.
  Match-overlay type never takes the floor above: the live match's bands paint
  through `HudPaint` / `HudChrome`, which draw at the size they are handed, so
  every row of a panel reads at its design size
  ([DR-20261125-05](dr-20261125-05)).

Evaluation bar: `RUB-P1-07` in the repository rubric. Established by
[DR-20261124-03](dr-20261124-03).

## Sheet chrome

Every non-match sheet keeps its exits in the same corners
([issue #163](https://github.com/waigore/footballsim/issues/163)):

- **`BACK` is top-left** on every sheet that shows one: the league hub, table,
  calendar, report and roundup, System, Stats, Teams of Interest, the podium,
  the pre-match briefing, settings and the fixture picker.
- **A primary door is top-right** on the same header band: `CONTINUE` on the
  league hub and on a settled day's `RESULTS` (where it only leaves the roundup
  for Today's Fixtures — [issue
  #326](https://github.com/waigore/footballsim/issues/326)), and `CONTINUE` /
  `KICK OFF` on the pre-match briefing. A title or caption never runs under it:
  the line stops short of the door, and a title too long for the band is
  shortened with an ellipsis rather than painted through ([issue
  #180](https://github.com/waigore/footballsim/issues/180)).
- **Secondary actions stay secondary.** The table's `COMPACT` / `FULL` and the
  podium's `TABLE` / `MAIN MENU` keep their own bar; only the primary door takes
  the top-right corner. A season Watch's pre-match `SKIP` shares the header
  cluster, set one 12-unit gutter to the left of the primary
  ([DR-20261215-05](dr-20261215-05)).
- The fixture picker's `LEAGUE` encyclopedia door takes the corner opposite
  `BACK`, and the settings sheet keeps its centred title below the same corner.
- The main menu's door stack and the quit confirm are unchanged: they carry no
  `BACK` / `CONTINUE` chrome.

## Tap targets

A phone's finger is the size it is, so on a **touch** build every non-match
control is at least **44 design units high** — the box the press lands in, not
the label inside it ([DR-20261128-02](dr-20261128-02)). One helper computes the
floor (`UiChrome.tap_h`), and every sheet asks its own touch flag, so a desktop
window keeps the pitch it always had: a mouse has a cursor and does not need a
thumb's room.

| Surface | Control | Desktop | Touch |
|---------|---------|--------:|------:|
| Fixture picker | league chip, `ALLOW DRAW`, `EXTRA TIME & PENS` | 24 | 44 |
| Fixture picker | `KICK OFF`, `RANDOM`, `MENU`, `LEAGUE` | 44–50 | 44–50 |
| League hub | fixture row, its `AUTO` / `WATCH` door | 26, 22 | 48, 44 |
| League hub | `SUGGEST WATCHES` | 20 | 44 |
| Watch confirm | choice rows, `CONFIRM` / `CANCEL` doors | 44 | 44 |
| League sheets | `BACK`, the header primary | 32 | 44 |
| League table | its reading doors (`COMPACT`, `FULL`, `FORM`) | 38 | 44 |
| Pre-match briefing | `BACK`, `SKIP`, `KICK OFF` / `CONTINUE` | 32 | 44 |
| Encyclopedia | `‹ BACK`, `✕` | 30 / 34 | 44 |
| Load league | a save row, its `✕` delete | 40 / 32 | 48 / 44 |
| Stats | league chip, `GOALS` / `ASSISTS`, month `<` / `>` | 30, 28 | 44 |
| Calendar | a day cell (height), `<` / `>` month doors | 30 / 34, 24 | 44, 44 |
| Teams of Interest | a result or shortlist row, its `REMOVE` and `WATCH ALL` | 34, 26 | 48, 44 |
| New League | a league or fixtures toggle | 40 | 44 |

- Watch confirm (`STOP WATCHING?`): the choice rows (`THIS MATCH ONLY`,
  `ALL FOR <ABBR>`) and the `CONFIRM` (danger) / `CANCEL` (plain) doors are 44
  design units tall on desktop and phone. Desktop reads
  `↑/↓ MOVE · ENTER SELECT · ESC CANCEL` and lets pointer hover highlight a row
  or door without moving keyboard focus; touch reads
  `TAP A CHOICE, THEN CONFIRM` and stays tap-only. `←`/`→`/`A`/`D` move between
  `CONFIRM` and `CANCEL` while focus is on the door row ([DR-20261224-05](dr-20261224-05)).
- Raising a row **re-centres its ink**; it never grows the type. A caption keeps
  its size and its lane, and the row's own band carries the extra air.
- The picker **re-flows** its header on touch: the wordmark, the clubs ledger,
  the chip band and the rule stack from the top of the sheet, below the two
  header doors, and the club cards start under the rule. The keyboard line
  (`TAP THE ARROWS…`) is desktop-only; the clubs ledger takes its place in the
  header lane.
- The hub's `SUGGEST WATCHES` takes its own band under the hint line on touch, so
  a raised door never covers the first fixture.
- Room is made by **showing fewer rows and scrolling**, never by shrinking a
  reading or clipping a column. A row with no width to spare **wraps**: the Stats
  stat chips drop under the month stepper. A box whose width belongs to a grid —
  a calendar day — carries the floor in its **height**.
- Below **340 design units** of height a touch window keeps the dense picker
  pose; it cannot hold the phone one.
- Every non-match control is now at the floor on a touch pose; the list
  [DR-20261128-02](dr-20261128-02) left open closed in
  [DR-20261128-03](dr-20261128-03).

## Modals

A confirmation draws **over** the sheet that raised it and answers first
([DR-20261125-06](dr-20261125-06)). The sheet behind it stays readable under a
dim; the dialog's own `CANCEL` and `Esc` put the player back on that sheet
exactly as it was left, and the season it was showing stays in memory.

This holds for every surface that can raise the quit confirm — the menu, the
broadcast, a season sheet — so the way out of the game is never behind
something else. No sheet may take the dialog's click or its `Esc`.

## The phone's back key

The system Back key — the button or the back swipe — is the phone's own **Back
door**, not an exit from the game: it takes exactly the step the sheet's `BACK`
door takes, one press per step, and it never closes the process on a player who did
not ask to leave ([DR-20261128-01](dr-20261128-01)).

- **On a sheet** — the fixture picker, the pre-match briefing, the encyclopedia,
  the league season, settings — back closes what is in front: the hold card or the
  delete confirm first, then one page, then the sheet. It arrives as the same
  `Esc` / `Backspace` step the `BACK` door answers, so the phone can never reach a
  step the sheet has no door for.
- **In a match** it is the match's own step out: the menu opens, the match pauses
  and `RESUME MATCH` waits. It does not ask to quit — `Esc` does that on a desktop
  keyboard, and the menu's own back asks it next.
- **On the main menu** it raises the `QUIT FOOTBALL SIM?` confirm the `QUIT` door
  raises; cancelling leaves the menu where it was.
- **In a goal clip** it skips the clip, exactly as `S` does, and lands back on the
  report or the broadcast the clip started from.
- **During an Advance to date** it stays quiet: the run is stopped only from the
  Calendar's own `STOP · <N>` door, so an accidental back swipe cannot abort a long
  jump ([DR-20261206-01](dr-20261206-01)). On desktop the same advance stops from
  the door or `Esc`.
- **One press is one step.** A second delivery inside 300 ms is swallowed, so the
  platform's press-then-swipe can never close a sheet and then quit.
- The engine's `Quit On Go Back` is off (`application/config/quit_on_go_back`), so
  the OS hands the press to the game instead of ending the process.

## Date display

Every calendar date the player reads uses **one** form: `D/MMM/YYYY`, day with
no leading zero — `5/AUG/2026`, never `05/08/2026`, `15 AUG` or `2026-08-05`.

- The weekday is **not** in the date. Hovering the date shows it (`SAT`); on
  touch, press and hold the date for the same bubble.
- Storage stays ISO (`YYYY-MM-DD`); only the label changes. A single formatter
  draws every one, so Real and Generated seasons read alike.
- Applies to the league hub caption, the table header, load rows, match reports,
  roundup headers, and the encyclopedia results and snapshot lines.

Not calendar dates, so unchanged: calendar month titles (`AUGUST 2026`),
day-of-month numbers inside a labelled month grid, kickoff times (`15:00`) and
player ages.

Rule from [issue #99](https://github.com/waigore/footballsim/issues/99)
(PR #101).

## Holding a club or player name

A club's name is a door to its shortlist, not only to its page. Holding one —
press and hold on touch, click and hold with a mouse — raises the Teams of
Interest card for that club: its name, the rule in one line, and one door
(`FOLLOW <ABBR>` / `STOP FOLLOWING <ABBR>`), with a ✕ and a press anywhere else
to dismiss.

A player's name is the same door to the **Players of Interest** shortlist. The
card wears the `PLAYERS OF INTEREST` eyebrow, the player and his `POS · OVR`,
the state line (`STARRED · PINNED AT THE TOP OF TRANSFERS` /
`NOT STARRED · STAR TO PIN IN TRANSFERS`) and one door (`STAR PLAYER` /
`REMOVE STAR`). It is live on the roster, scorer tables, the ledger, the Player
Wiki title and body rows, the in-match focused player card
(`hud_player_card.gd`) and player `NEWS` rows (keyed by the structured
`market_news.player_id`, never prose). Match pitch tokens and the scoreboard
abbreviations (`hud_top_band.gd`) stay excluded. A club-only FFP row keeps the
club hold.

- **Short taps are unchanged.** A tap still opens the club, the fixture or the
  card it always opened; a press only waits when a name is under it.
- **A drag scrolls.** Travel past 8 design units turns the press into the sheet's
  drag, so a list never opens a card because a finger slipped.
- **One clock on every surface** — the league hub, its tables, the calendar,
  reports and roundups, the encyclopedia, the fixture picker and the match
  scoreboard all hold for the same 0.45 s, so the gesture reads the same wherever
  a club is printed.
- **Season only.** Without a league save there is no shortlist to edit: the hold
  is an ordinary press and no card appears.
- **The mark travels.** A followed club's name is gold on every surface that
  prints it, and the card states the default (`FOLLOWED · ITS GAMES DEFAULT TO
  WATCH`); the per-fixture and whole-club Auto choices live on the fixture chip
  and the Teams of Interest `WATCH ALL` control.

Rule from [issue #107](https://github.com/waigore/footballsim/issues/107)
([DR-20261125-12](dr-20261125-12)).

## A club name carries its flag, and every name is a door

Every listing surface paints a club identity as **country flag + name + a door
to the club page**, and every player identity as **a door to the player page**.
The rule is one shared helper (`EntityLabel`) over one shipped icon set
(`assets/icons/flags`, SVG, never emoji — REQ-P1-08); a surface that paints a
raw name is a defect, not a style choice.

- **The flag is the country, not the competition.** A Spanish club in a European
  tie wears `ESP`; a Welsh club in the English pyramid wears `WAL`.
- **Tapping the name opens the page**, and a sheet's own `BACK` returns where the
  reader was. Holding the name still raises the Teams of Interest card
  ([Holding a club or player name](#holding-a-club-or-player-name)); the tap never overrides the hold.
- **A row that already opens the club's story may stand in for the club door** —
  a live-interest row opens its negotiation sheet rather than the seller page —
  but it still carries the flag, and every club named *inside* that sheet is its
  own door.
- **Two exceptions, both locked.** Match-HUD abbreviations are shirt tokens, not
  listings; market-news headlines are prose, not structured fields, so they are
  never entity-parsed.
- **CI enforces it.** `tools/lint/lint_entity_doors.py` runs inside `static-lints`
  and fails a registered surface that paints a name with no door or flag; new
  surfaces join `data/entity_surfaces.json`, and the exceptions budget and the
  pending budget may only shrink. The pending list reached zero, so a surface
  that still paints a bare name fails outright
  ([DR-20261208-01](dr-20261208-01), [DR-20261208-02](dr-20261208-02),
  issues #1312, #1313).

Rule from [issue #1312](https://github.com/waigore/footballsim/issues/1312)
([DR-20261208-01](dr-20261208-01), [DR-20261208-02](dr-20261208-02)).

## Global search

One search box finds every entity the encyclopedia can open, on the season's own
sheets and in the encyclopedia itself.

| Question | Answer |
|----------|--------|
| What is searched | The seed with no save open, the live save while a season is open. Five types: **Club** (`club:` / `team:`), **Player**, **Manager**, **League**, **Cup** |
| What is not | Fixtures, matches, other saves, search history. A row exists only when that entity's page can be built, so a choice always lands |
| Query | Ends trimmed, space runs collapsed. One optional prefix (`club:`, `team:`, `player:`, `manager:`, `league:`, `cup:`, case-insensitive, one space after the colon allowed) picks the type and is stripped. A bare prefix lists that type; an unknown prefix is plain text |
| Matching | Case- **and accent**-insensitive substring (`osnabruck` finds `VfL Osnabrück`) on: club full name, short name, abbreviation and nickname; a player's or manager's one stored name; a league's or cup's full and short name. No fuzzy or typo matching |
| Order | Whole query equals a name, then a name starts with it, then a short name or abbreviation starts with it, then anywhere. Inside a band: name A–Z (accent-folded), then Club, Player, Manager, League, Cup, then id. At most **8** rows and no "show more" |
| Row | A type tag, the display name, and one caption that tells two rows apart: a player's club and position or `FREE AGENT`, a manager's club or `UNEMPLOYED` / `RETIRED`, a club's competition, a league's or cup's country. A followed club's name is gold |
| List | Type chips (`ALL` plus the five types) above the rows, so a phone filters without typing. Scrolls inside itself, never paints under a pinned door bar, and closes on a press outside |
| Freshness | The list follows the world: a transfer, release, appointment, sacking, retirement, youth intake, rollover, promotion, relegation or save load rebuilds it. A query never writes |

**Vertical centering.** The placeholder (`Search the world`, or the shortcut hint), the typed query and the caret sit on the bar's vertical midpoint at desktop (`30` units), touch (`44` units) and scaled display densities. Both labels use full-bar vertical centering rather than fixed boxes, and the caret height follows the active query font size while staying inside the bar inset. The magnifier, active left accent stripe, clear `×` button and touch collapse button share that midpoint. Result-row names and right-aligned captions span the full row height (`34` units desktop / `44` units touch), use the active readable font size, and center vertically like the type tag and filter chips. The `No matches` note spans its full `34`-unit empty-state band using the dropdown panel's own coordinates (not the panel's screen position), and the top divider is panel-local too, so both stay inside the panel on every screen ([DR-20261225-12](dr-20261225-12)).

**Where it sits.** Desktop: the field is centred in the header band, and the page
name shortens with an ellipsis before the field shrinks (its caption drops before
the name does). Phone and touch: a 44-unit magnifier door sits in the header
cluster beside `BACK`, and the field opens in its own band under the header only
while it is in use; a window too narrow for the cluster keeps the door only. On
every other surface — main menu, settings, the fixture picker, New League, Load
League, the pre-match briefing, the match broadcast and every dialog, follow card
or open list — there is no search.

**The keys the field owns.** `/` and `Ctrl`/`Cmd`+`K` focus it when no other text
field has focus and nothing else owns input; inside another field `/` types a
slash and `Ctrl`/`Cmd`+`K` does nothing. While it has focus: typing edits; `↑`/`↓`
move the highlight (the first row from none, wrapping) and never scroll the body;
`Enter` opens the highlighted row, or the first row when none is highlighted, and
with no rows or an empty query does nothing; `Backspace`, `←`, `→`, `Home` and
`End` edit and never walk back or scroll; digits and `W`/`S` type. Changing the
query clears the highlight, so `Enter` always means the first row unless the player
moved.

**The Esc and Back ladder.** One press is one step, top to bottom:

1. Close the list — the query is kept.
2. Blur the field — the query is cleared.
3. The sheet's own step back.

The phone's Back key is the same `Esc` step and the 300 ms double-press guard is
unchanged.

**Which page a row opens.** That entity's encyclopedia page, never a season sheet.
From a season sheet the encyclopedia opens over the season with the chosen page as
its first page, so `‹ BACK` returns to that sheet with its scroll, filters and day
untouched. From inside the encyclopedia the page is pushed on the encyclopedia's
own stack, so the crumb trail grows and `‹ BACK` returns to the page being read;
`✕` still closes the encyclopedia to its caller. Search never touches the season's
history or another hub's. Exactly one push per choice; choosing the page already on
top closes the list and stays put.

**Hold.** A held **club** row raises the Teams of Interest card on the same 0.45 s
clock ([Holding a club or player name](#holding-a-club-or-player-name)) and the
list closes when the card opens. A player row opens the star card; a manager row
does nothing on hold.

**Collapse preference.** One boolean in `user://prefs.cfg` under the UI section:
expanded on desktop and collapsed on touch by default, overridden only once the
player sets it, and never per save.

Rule from [issue #1097](https://github.com/waigore/footballsim/issues/1097)
([DR-20261204-02](dr-20261204-02)). Named checks proved in `test_entity_search.gd`
and `test_league_search.gd`: every row opens a page; nothing with a page is
unfindable; the list is fresh after a transfer, an appointment, a youth intake and
a rollover; a query leaves the world byte-identical; at most 8 rows; a typed query
returns one type; the prefix is stripped; an empty query returns nothing; the same
world and query return identical rows in identical order; an accent-folded query
finds an accented name.

## Scroll contract

A screen whose laid-out content is taller than the viewport **must** scroll. The
rule is product-wide and platform-blind: touch and desktop reach the same rows,
and a list never squeezes, clips or silently drops content to fit one window.

- The scroll body is the band between the fixed header and the fixed bottom bar.
  Headings, `BACK` and the bottom doors stay put; the content moves.
- Touch scrolls with a finger drag. Desktop scrolls with the wheel, a trackpad
  pan, a held-button drag, `↑`/`↓`, `Page Up`/`Page Down` and `Home`/`End`.
- A press commits as a click only when it never travels past the drag slop, so
  starting a scroll on a row cannot open it.
- Hit tests move with the content: a tap after a scroll hits the row drawn under
  the pointer, and a row scrolled under the header or past the bar hits nothing.
- Reaching the end of an overflowing body shows the last real item with exactly
  24 design units of clear air below it (or right of it on a sideways axis),
  measured from that item's outer edge and above any fixed bottom bar or footer.
  Content that fits on an axis, including an exact fit, adds no trailing air and
  does not scroll on that axis. Resize recomputes the scroll extent and clamps
  the scroll position at once. A scrollbar thumb and any `MORE BELOW` cue track
  that padded end. Fixed headers, chip/tab/step strips, popup dropdown lists and
  the live match HUD are outside this rule; phone and desktop share it
  ([DR-20261224-07](dr-20261224-07)).

The encyclopedia ([ux/league-dashboard](ux/league-dashboard),
[ux/team-dashboard](ux/team-dashboard)) follows this through its body; the
league season sheets use the same contract. Evaluation bar:
`RUB-P5-08` in the repository rubric.

## Per-screen skeleton

```markdown
# UX — <Screen>

| Field | Value |
|-------|-------|
| **Purpose** | … |
| **Entry** | from … via … |
| **Exits** | … |
| **Rules** | [cite sim page](…) |

## Regions
## Actions (incl. god-actions)
## States (default / empty / busy / error)

- **Pre-match, preferred versus today.** The gold strip over each pitch names
  the manager's system: `PREFERRED 4-3-3 · 7TH · W D L W W`, and
  `PREFERRED 4-3-3 · TODAY 4-1-4-1 · 7TH · …` only when the side has adapted
  away from it. Preferred is always named; `TODAY` appears only when it differs.
  On a narrow window the word `PREFERRED` drops and both shapes stay
  ([DR-20261202-01](dr-20261202-01)).
- **Pre-match, a short side.** When a side cannot field seven, the briefing carries the floor notice in its news line (`<CLUB> cannot field seven — the fixture is a forfeit.`, or `BOTH SIDES SHORT — this fixture will be void, no points.`) and its gold door reads `FORFEIT` in place of `KICK OFF`. Confirming it opens the report instead of a match ([DR-20261201-11](dr-20261201-11)).
- **Match screen, an abandon.** A side knocked below seven ends the match at once: the break card and the top band read `ABANDONED`, the score is the awarded 3–0 (or the live lead kept above 3–0), and no extra time or shootout follows ([Match](match), [DR-20261201-11](dr-20261201-11)).
- **A report, a forfeit or void.** The report header and the result card read `FORFEIT · TOO FEW PLAYERS` or `VOID · BOTH SIDES SHORT` in place of the day label, and the card's kick label reads `FORFEIT` ([DR-20261201-11](dr-20261201-11)).

## Platform notes
```

## Debug mode (debug builds only)

Debug builds show a small `DEBUG :8765` badge at the bottom-right that never
takes taps. F1 on desktop, or the draggable DBG pill on touch, freezes the
screen for an incident capture: drag a box, tag it Bug or Enhancement, add a
comment, and copy the `DBG-XXXXX` key. Esc, Cancel or the phone's back key
leaves without saving. This chrome is not a catalogue screen and release builds
never show it ([DR-20261221-03](dr-20261221-03); `docs/debug-mode.md` in the
game repo).

## Same-change rule

Player-facing screen or flow changes update the matching UX page with the code. Ambiguity → Design Record, then clarify this tree.
