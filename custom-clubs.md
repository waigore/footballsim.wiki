# Custom clubs

Players can build their own clubs and swap them into a new save in place of an
existing league club. Each custom club lives in its own file in the player's
profile, separate from league saves, so the same club can be used in many saves
and edited by hand. Decision: [DR-20261222-04](dr-20261222-04).

## Where clubs are stored

- One file per club: `user://custom_clubs/<club id>.json`. The club id is a
  random lowercase UUID v4 that never changes and must match the file name.
- Saving is atomic: the game writes a hidden temp file in the same folder,
  flushes it, then renames it over the real file. A crash mid-save never leaves
  half a file.
- Keys the game does not know are kept when the club is saved again, at the top
  level and inside sections, so hand-made additions survive.
- A broken file never hides good ones. The club list shows valid clubs normally
  and lists each broken file separately, with its name and the exact problem.
- **Duplicate** copies a club with a new club id, new player ids and
  "(copy)" added to the name.

## File format (version 2)

| Field | Rule |
|-------|------|
| `format` | always `footballsim.custom_club` |
| `version` | `2`. A file with a higher version, or another `format`, is refused with a clear message. Version 1 files stay readable: their legacy `finance_overrides` are ignored and stripped in memory, the raw file fingerprint is kept for save checks, and the next save writes version 2 |
| `id` | lowercase UUID v4 matching the file name |
| `identity` | `name`, `short` (both required), `abbr` (2–4 capital letters), `nickname`, `city`, `nation` (a known 3-letter country code) |
| `colours` | `primary`, `shorts`, `gk` (hex colours), `pattern` (`solid`, `halves`, `stripes`, `hoops`, `sash`); optional `dark`, `light`, `text`, worked out from `primary` when left out; optional `away_kits` list of 0–3 kit objects (`shirt`, `shorts` hex colours; optional `pattern`, defaulting to `solid`) |
| `stadium` | `name` (required), `capacity` 400–120,000 |
| `stature` | `minnow`, `modest`, `established`, `contender` or `giant` |
| `tactics` | `formation` and optional `second_formation` from the formation list, plus 8 style values from 0.0 to 1.0: possession, tempo, press, line, width, directness, crossing, aggression |
| `manager` | `name`, `nation`, `date_of_birth` (`YYYY-MM-DD`), `mentality` (`cautious`, `balanced`, `positive`), `levers`, `trait`, five personality values 0.0–1.0 (`reactive`, `stubborn`, `risk`, `patience`, `sub_style`), optional `press_trigger` (`standard`, `high`) and `marking` (`zonal`, `man`) |
| `academy` | `facilities`, `coaching`, `mentoring`, each 1–5 |
| `squad_seed` | whole number used for the last generated squad |
| `players` | 18–35 senior players, using the same fields as seeded players |

### Squad rules

- 18 to 35 players, with at least **2 goalkeepers**.
- Shirt numbers are unique and run 1–99. Player ids are unique.
- Every role is one of the standard roles (GK, RB, RCB, CB, LCB, LB, RDM, LDM,
  RW, CAM, LW, ST). Ages are 16–42, heights 160–210 cm, and nationality must be
  a known nationality.
- **Sub-stats come first.** The six face bars, the keeper stats and the overall
  are always worked out from the 34 sub-stats with the same formula as seeded
  players ([Player attributes](player-attributes)). If a hand-made file gives a
  role and overall but no sub-stats, the game builds sub-stats that land on that
  overall.
- Every error names the field, for example `players[3].age: must be 16 to 42`.

### Away kits and match use

`colours.away_kits` is optional. Omitting it or writing `[]` means no custom
away kits and keeps existing file fingerprints unchanged. Each entry is an
object with valid hex `shirt` and `shorts` and an optional `pattern` from the
five badge patterns (default `solid`). Validation rejects a non-list, more than
three entries, a non-object entry, invalid hex colours or an unknown pattern
with field-named errors such as `colours.away_kits[1].shirt: must be a hex
colour like #c8102e`. League saves store the configured list in the
`club.away_kits` column (migrated to default `'[]'`), and installing or placing
a custom club writes its list and reads it back as typed colours and patterns.

In matches the home side always wears its primary home kit. An away side with
configured away kits tries them in priority order **Away 1 → Away 2 → Away 3 →
Home**, wearing the first shirt that does not clash with the home shirt, then
falls back to the automatic change-kit ladder. With no configured away kits,
behaviour is unchanged. Decision: [DR-20261225-13](dr-20261225-13).

### Edit fingerprint

Each club has a fingerprint: a SHA-256 of its contents written with sorted keys.
Changing spacing or key order does not change it; changing any value does.
Saves use it to notice when a club file was edited after the save started.

## Stature

Stature gives sensible defaults so a club can be finished quickly. Every default
can be changed.

| Stature | Stadium | Suggested squad strength | Academy (facilities / coaching / mentoring) | Revenue scale |
|---------|--------:|-------------------------:|----------------------------------------------|--------------:|
| Minnow | 6,000 | 62 | 1 / 1 / 1 | 0.65× |
| Modest | 15,000 | 68 | 2 / 2 / 2 | 0.85× |
| Established | 28,000 | 74 | 3 / 3 / 3 | 1.00× |
| Contender | 45,000 | 80 | 4 / 4 / 4 | 1.15× |
| Giant | 65,000 | 85 | 5 / 5 / 5 | 1.35× |

The table is data (`data/custom_club_statures.json`).

### Finances

Starting finances use the same formulas as seeded clubs ([Finances](finances)),
worked out for the league the club is placed in:

1. Revenue base = the league's normal revenue for the club's stadium size ×
   the stature's revenue scale.
2. Wage budget = revenue base × the league's wage share.
3. Opening cash = the normal opening cash for that revenue and league size.
4. Reputation = the normal starting reputation for that revenue and league size.

Finance overrides belong to the placement, not the club file: optional
`cash`, `revenue_base`, `wage_budget` (whole pounds 0–1,000,000,000,000) and
`reputation` (1–99) values live on a league placement or a custom competition's
`custom_club` / `inline_club` slot. A filled override replaces its figure
exactly; an empty field uses that league's computed default. Version 2 club
files reject `finance_overrides`; legacy version 1 values are cleared on read
with a one-line notice in Step 4, and saving upgrades the file to version 2.
Before placement, Step 4 shows league-independent descriptors only (revenue
scale, wage share, opening-cash share, target squad strength and academy
defaults) plus the stadium-size scaling note and the stadium capacity. From the
first rollover onward, the club's finances move by the normal season rules.
Decision: [DR-20261225-04](dr-20261225-04).

### Academy

Stature fills in the three academy grades; any grade the player sets wins.
Those grades drive the club's first youth intake and development like any other
club ([Youth intake](youth-intake)). Each grade has a word (`1 Poor`, `2 Basic`,
`3 Average`, `4 Good`, `5 Elite`) and a live effect: Facilities and Coaching
set growth speed and decline speed, and Mentoring sets the boost for developing players with a senior mentor. Step 8 (Academy) shows the grade words, each grade's meaning, the live effect block, the mentor rule and what these grades do not change ([DR-20261225-08](dr-20261225-08)).

## Squad generator

The generator builds a full squad from four inputs: strength (45–92), nation,
formation and seed. The same inputs always give the same squad, and it takes
well under 100 ms.

- **24 players:** 3 goalkeepers, 8 defenders, 8 midfielders and 5 attackers.
  This meets the squad-need minimums and covers every starting position of the
  formation, with backups.
- **Nationality:** about 70% share the club's nation, using its youth name pool
  (or the default pool). The rest come from other nations' pools.
- **Ages** run 18–34: 11 starters, mostly in their prime with a few veterans;
  9 bench players aged 21–34; 4 youngsters aged 18–21 with extra potential.
- **Overall:** starters strength −2 to +4, bench −8 to −1, youngsters −12 to −4,
  always within 40–94. Sub-stats are built to land on each target overall.
- Every generated squad passes the file rules above.

## Manager presets

Steady Hand uses the default manager profile. The other presets are High Press,
Possession Control, Low Block, Wing Overloads and Set-Piece Specialist. The six
named presets power the **Style preset** row on the Style step and the
**Personality preset** row on the Manager step independently:

- A **Style preset** fills the eight style values and formation on the Style
  step and never changes the manager.
- A **Personality preset** fills the manager's mentality, levers, trait, five
  personality values and any kickoff defending instructions (`press_trigger`,
  `marking`) on the Manager step and never changes the Style step. Choosing a
  Personality preset therefore keeps your Style edits.

Every field can still be edited after either preset. The Manager step compares
the manager block against all six presets and highlights the one that matches.
Editing any value it sets clears the highlight.

## Custom clubs screen

- **Entry:** the main menu's `CUSTOM CLUBS` door (key `C`), between `LOAD LEAGUE`
  and `SETTINGS`.
- **Top bar:** `BACK` (or `Esc`) returns to the menu; `+ NEW CLUB` (or `N`) opens
  the editor on a complete, valid new club.
- **Saved banner:** after a club saves, the list opens with the saved card
  refreshed and a green `✓ Saved "<Name>"` banner directly below the top bar, with
  a 44-unit `×` dismiss door. The non-modal banner never blocks list doors and
  clears on dismiss or any list action or navigation
  ([DR-20261225-18](dr-20261225-18)).
- **Cards:** each valid club shows its crest, name, stature, average overall and
  squad size, with `EDIT`, `DUPLICATE` and `DELETE`.
- **Empty state:** "No custom clubs yet." with `+ CREATE YOUR FIRST CLUB`.
- **Unreadable files:** listed in their own block under the cards with the file
  name, the first error and a `DELETE`; they never hide valid clubs.
- **Delete:** always asks once. When league saves use the club, the confirm names
  up to three of them (and how many more) and warns they will no longer load.
- The list scrolls by wheel, drag or arrow keys. Every door is at least 44 units
  tall on every screen size.
- An overflowing list ends 24 design units past its last card (or unreadable-file row), and an overflowing editor form ends 24 design units past its last row; a fitting list or form adds nothing and does not scroll ([DR-20261224-07](dr-20261224-07)).

## Creator and editor

A nine-step editor. A new club starts complete and valid (including a generated
24-player squad), so `SAVE CLUB` works straight away.

| Step | What the player sets |
|------|----------------------|
| 1 Identity | Name, short name, abbreviation, nickname, city, nation |
| 2 Colours | Primary, shorts and keeper colours through the shared inline colour picker; badge pattern; an auto switch for dark/light/text colours (off shows three more pickers); `AWAY KITS (n/3)` with add, edit, reorder and remove |
| 3 Stadium | Name and capacity (400–120,000) |
| 4 Stature | Five levels with league-neutral descriptors only: revenue scale, wage budget share, opening cash share, target squad strength and academy defaults, plus the stadium-size scaling note and any legacy-cleared notice. Changing stature keeps an untouched squad in step with the new target strength ([DR-20261225-03](dr-20261225-03), [DR-20261225-04](dr-20261225-04)) |
| 5 Squad | Compact toolbar with squad summary, `REGENERATE` and `+ ADD PLAYER` (hidden at 35 players); one row of filter chips (`ALL`, `GK`, `DEF`, `MID`, `FWD`); clickable sort headers (`#`, `PLAYER`, `POS`, `OVR`, `AGE`); a scrollable roster table; and on desktop a right-hand **Squad Overview** (idle) or **Player Inspector** (selected) with `Name`, `Shirt`, `Role`, `Age`, `Nation`, `Height (cm)`, `Target OVR`, `Edit sub-stats`, and `REMOVE PLAYER`; phones swap the sheet to the Player Inspector sub-view with `‹ BACK TO SQUAD` ([DR-20261225-11](dr-20261225-11)) |
| 6 Style | Formation, second formation, style presets and eight style sliders |
| 7 Manager | Name, nation, date of birth, personality preset, mentality, levers, five personality sliders, trait — every control has an always-visible plain-English explanation and slider end labels (Calm ↔ Reactive, Flexible ↔ Stubborn, Safe ↔ Bold, 7 min ↔ Patient, Late ↔ Early) |
| 8 Academy | Facilities, Coaching and Mentoring (1–5), each shown as `n · Word` with its one-line meaning, a live `EFFECT AT THESE GRADES` block (growth speed, decline after peak, new youth potential, mentor boost and players with a mentor now), the mentor rule and a `WHAT THESE DON'T CHANGE` note ([DR-20261225-08](dr-20261225-08)) |
| 9 Review | Summary and a per-step checklist; the footer becomes `SAVE CLUB` |

- **Manager step:** the `Personality preset` row is highlighted when the draft
  matches a preset; lever order and tiny slider differences (up to 0.005) still
  match. A steady status line below its explanation reads `Active preset:
  <Label> — <trait>.` (High Press adds that it starts matches with the high
  press trigger and man marking), or `Custom mix — edited from presets.` when
  edited away. The `Levers` buttons are followed by a ten-line guide in schema
  order: enabled levers show `✓` and normal text, disabled levers show `·` and
  dimmed text, so state never relies on colour alone. The Patience note shows
  the shortest wait between tactical changes, `7 min` at 0.52 or below rising
  to `17 min` at 1.00 with the live wait (now X min), all read from
  `MatchCadence`. Wrapped notes measure their real height and never clip or
  scroll sideways on narrow phones; slider end labels sit in an 18-unit strip
  under the full-width track.
- **Academy step (Step 8):** each stepper reads `n · Word` (`1 Poor`, `2 Basic`,
  `3 Average`, `4 Good`, `5 Elite`) while writing the raw `1..5` grade. Under
  each stepper is its one-line meaning. `EFFECT AT THESE GRADES` updates on every
  press and lists Growth speed, Decline after peak, New youth potential, Mentor
  boost and Players with a mentor now. The mentor count uses mean peak ages
  until a save starts and ends in `(est.)`. Long descriptions and effect values
  wrap and grow their row instead of clipping with an ellipsis on narrow phones.
- **Top bar:** `BACK`, the club title with `STEP n/9`, and `SAVE CLUB` (enabled
  only while the whole club passes the file rules). Saving writes the file and
  returns to the list with the confirmation banner.
- **Step rail and footer:** jumps to any step; a step with problems shows `!`.
  `PREV STEP` / `NEXT STEP` (or the arrow keys) move one step; on Step 9 Review
  the bottom-right footer button becomes `SAVE CLUB`, enabled while the draft is
  valid and dimmed/disabled when errors remain, with no duplicate save row in
  the form ([DR-20261225-18](dr-20261225-18)).
- **Errors:** each step lists its own problems at the top in red; on Step 5 they sit pinned directly below the toolbar. If writing fails, the editor stays open with edits intact and shows `Could not save: <reason>` in red at the top of the form, scrolled to the top, mirrored in the preview status when visible; on Step 5 with a player open, the Player Inspector shows the same pinned notice below its toolbar; editing any field or changing step clears it.
- **Preview:** wide windows (960 units and up) show the crest, home kit and keeper
  kit beside the form on Steps 1–4 and 6–9, with a centred row of configured
  away kits underneath and at least 12 units between bands; narrow windows show
  them above the form on Steps 1–2. A strip stays 88 units tall on landscape
  widths (`>= 540`) and on portrait widths with no away kits, and grows to 104
  units on portrait widths with 1–3 away kits, centring every kit above the
  centred status text. On Step 5 the pane hides the crest, kits and captions and
  holds the Squad Overview or Player Inspector instead.
- **Layout rhythm:** the step rail, preview strip or pane, form sheet and footer
  doors keep 12 design units of clear space between bands. On wide screens the
  form sheet aligns top and bottom with the preview pane and keeps its full
  680-unit inner form at 1600×900; on Step 5 the pane widens to
  `clamp((width − 64) × 0.38, 360, 460)`, the sheet is `min(available, 860)`
  beside a 16-unit gap and the pair is centred inside the 24-unit margins; on
  narrow screens the sheet stays inside the outer margin with the preview strip
  12 units below the rail and the sheet 12 units below the strip, and its form
  is inset 8 units inside the sheet ([DR-20261225-02](dr-20261225-02)).
- **Text:** tap a field and type (the soft keyboard opens on touch); `Enter`,
  `Esc` or a second tap finishes. Number fields only accept digits; in a
  placement or competition finance row an empty field uses that league's
  default.
- **Colour picker:** tapping a colour row expands one inline picker beneath it.
  It has a 2D saturation/value square, a hue bar with a 44-unit vertical grab
  zone, 16 quick swatches (8×2 on wide forms, 4×4 under 440 units wide, each
  44 units tall), a live swatch, a hex input that uses the soft keyboard on
  touch and applies valid 6-digit `#rrggbb` live in lowercase, and `DONE`.
  Incomplete hex never corrupts the last valid colour; `Esc` leaves hex editing
  then closes the picker. Dragging the square or hue bar stays inside the
  picker without scrolling the form, updates the markers and live preview
  continuously, commits on release, and preserves hue while passing through
  black or white.
- **Away kits:** `AWAY KITS (n/3)` sits under the colour rows. With none set, a
  note explains they are optional and played in order with automatic clash
  fallback. `+ ADD AWAY KIT` adds a smart non-clashing default and expands it;
  each kit row shows shirt/shorts swatches, slot label, pattern and `▸`/`▾`.
  An expanded kit offers Shirt, Shorts, Pattern, a non-blocking warning when its
  shirt clashes with Home, `MOVE UP` on Away 2 and 3, `REMOVE AWAY KIT` and
  `DONE`. Removing shifts later slots up, and `+ ADD AWAY KIT` hides at three
  kits. Step 9 Review shows `Away kits` as `None (automatic change kit)` or
  `N configured` ([DR-20261225-13](dr-20261225-13)).
- **Nation fields:** every Nation field (Identity, Manager, the Player Inspector
  and Review) shows `Full Name (CODE)` — for example
  `Bosnia and Herzegovina (BIH)` — and the pickers list countries alphabetically
  by full name. While focused the field shows the raw editable value and cursor;
  on blur (Enter, Esc, Tab, second tap, changing step or pressing `‹`/`›`) it
  returns to `Full Name (CODE)`. Blank or `Stateless` shows `Stateless`, and
  unknown or partial text shows the trimmed text without brackets. Saved files
  stay unchanged: `identity.nation` and `manager.nation` are 3-letter codes and
  `players[].nationality` is the known nationality name
  ([DR-20261225-07](dr-20261225-07)).
- **Manager Date of birth:** on Step 7 (Manager) the Date of birth row shows
  `12 Apr 1975 · Age 51` (or `Not set` / trimmed invalid text) and opens an
  inline Gregorian calendar picker beneath it. Year steps within `1900`–`2008`
  (`−10`, `‹`, `›`, `+10`, or direct 4-digit entry clamped on commit), month
  wraps January ↔ December within the selected year, and the Sunday-first grid
  shows only real days `1..days_in_month` with automatic month-length and
  leap-year day clamping; every change writes `manager.date_of_birth` live as
  `YYYY-MM-DD` and stays open until `DONE`, `Esc`/`Enter`, the trigger, another
  control or leaving the step. While open, `Left`/`Right` step a day within
  `1900-01-01..2008-12-31` and `Up`/`Down` scroll the form
  ([DR-20261225-10](dr-20261225-10)).
- **Squad follows stature:** a new club starts with an untouched 24-player
  squad. Picking a different stature on Step 4 immediately regenerates an
  untouched squad at the new target strength (`62`, `68`, `74`, `80`, `85`)
  using the club's current nation, formation and seed, and leaves Stadium and
  Academy alone. Any player edit, add or remove marks the squad customised; a
  reopened club counts as untouched only when its saved players match the
  deterministic generator output. A customised squad is never overwritten by a
  stature change: Step 4 shows `Custom squad kept — open Step 5 (Squad) to
  regenerate at <Stature> strength (<target>).` and Step 5 shows
  `Custom edits active — REGENERATE replaces all 24 players at <Stature>
  strength (<target>).` `REGENERATE` rebuilds all 24 players at the current
  stature strength, clears the custom flag and the notice, and rolls a fresh
  whole-number `squad_seed` in `0..99999` different from the previous seed;
  `squad_seed` stays in the saved JSON and reopened-club detection still uses
  it. Changing formation on Step 6 does not touch the squad
  ([DR-20261225-03](dr-20261225-03)).
- **Squad toolbar and table:** Step 5 has no `Seed` field or `SHUFFLE` button.
  The pinned toolbar shows `5 · SQUAD`, the summary
  `Target <strength> (<Stature>) · <N> players · <K> GK · Avg <OVR> OVR`, and
  `REGENERATE` and `+ ADD PLAYER` (hidden at 35 players). `+ ADD PLAYER` appends
  a player at the stature target strength, clears the active filter back to
  `ALL` when that filter would hide the new player, opens them in the Player
  Inspector, and scrolls their row into view under the active sort order. Five
  equal-width 44-unit filter chips read `ALL`, `GK`, `DEF`, `MID`, `FWD` and
  group roles through `MarketNeeds.group_of` (`ATT` shows as `FWD`); an empty
  group shows `No <GROUP> players in this squad.` Five clickable 44-unit column
  headers read `#`, `PLAYER`, `POS`, `OVR`, `AGE` and show `▲` / `▼` on the
  active sort: default order is saved squad order; first clicks sort `#`,
  `PLAYER`, `POS`, `AGE` ascending and `OVR` descending, and clicking the active
  column flips direction. `POS` sorts by position-group order (`GK`, `DEF`,
  `MID`, `FWD`) then `Formations.CANONICAL_ROLES` order, so `CAM` precedes
  `RW`. Ties keep original squad index order, and filtering or sorting never
  mutates `players` or marks the club dirty. Rows are 44 units tall and show
  `#`, name (ellipsis overrun), role, overall and age with a clear selection
  highlight.
- **Player Inspector:** on wide windows (960 units and up) Step 5 replaces the
  crest/kit pane with a scrollable **Squad Overview** when idle: save status,
  `24 players (18–35)`, strength `Avg <OVR> / Target <strength>`, position
  counts (`GK` with `(min 2)`), and `Select a player to inspect or edit.` When a
  player is selected the pane becomes a scrollable **Player Inspector** with a
  pinned header `#<shirt> <Name>` and `CLOSE`, then `Name`, `Shirt` (1–99),
  `Role`, `Age` (16–42), `Nation`, `Height (cm)` (160–210), `Target OVR` (1–99),
  an `Edit sub-stats` toggle (off by default; reveals all 34 sub-stat steppers
  1–99) and `REMOVE PLAYER` (disabled with a `Minimum 18 players` note at 18
  players). Clicking the selected row again also closes it, editing the role
  keeps the inspector open, selecting a player preserves the roster scroll and
  resets the inspector scroll to 0, and toggling sub-stats keeps the clamped
  inspector scroll. Wheel, trackpad pan, drag and keys scroll whichever pane
  holds the pointer; `button_at`, `all_doors`, hover, sliders and the soft
  keyboard target both forms.
- **Mobile Squad:** under 960 units the pane stays hidden. Idle shows the roster
  table; tapping a player or `+ ADD PLAYER` saves the roster scroll offset and
  swaps the sheet to the Player Inspector sub-view with a pinned 44-unit top bar
  holding `‹ BACK TO SQUAD` and `#<shirt> <Name>`, then the same scrollable
  fields from the top. `‹ BACK TO SQUAD`, the same row toggled off, or `Esc`
  (with no text field focused) clears selection, resets `Edit sub-stats` and
  restores the clamped roster scroll. Resizing across 960 keeps `draft.player`
  as the single source of truth; `CustomCompetitionWizard` keeps its own pane
  and rows via the `_is_squad_step()` hook
  ([DR-20261225-11](dr-20261225-11)).
- **Squad scrolling:** on a form at least 360 units tall the Step 5 heading,
  summary, `REGENERATE` + `+ ADD PLAYER`, errors, custom-edits notice, filter
  chips and column header stay pinned above the scrollable player rows; shorter
  views scroll the whole form. Forms scroll by wheel, two-finger trackpad pan,
  touch drag and arrow/Page keys, show a thin scrollbar thumb on overflow, and
  end 24 units past the last row.
- **Leaving:** with unsaved edits, `BACK` (or `Esc`) asks `DISCARD CHANGES?` once;
  cancel keeps the edits. An untouched draft returns to the list immediately.

## Placing clubs in a new league

New League counts valid saved custom clubs when it opens and when it returns from
**Place custom clubs**; broken files are not counted, and the layout never reads
the club folder while drawing.

- With at least one valid saved custom club, the top-right primary door reads
  `NEXT: PLACE CLUBS` on viewports 560 design units wide or more, and `NEXT` on
  compact viewports under 560 units. It is widened on wider layouts so the label
  fits without crowding the header, and pressing it opens **Place custom clubs**.
- A `CUSTOM CLUBS` cue row sits directly below `SAVE NAME` and above
  `COMPETITIONS`, so it is above the fold without scrolling past the nation
  list. Before any swaps it reads `CUSTOM CLUBS · N SAVED` with a `PLACE CLUBS`
  button; after returning with swaps it reads
  `CUSTOM CLUBS · N SAVED · M PLACED` with an `EDIT SWAPS` button. On compact
  viewports the `CUSTOM CLUBS` caption sits on the first line and the counts
  plus button sit on the second line. Both buttons open **Place custom clubs**.
- With zero competitions selected, both the primary door and the cue button keep
  their labels but are disabled, with `Pick at least one nation to include.`
- With zero valid saved custom clubs, including when only broken files exist,
  New League is unchanged: it shows `CREATE SEASON` and no cue row.
- **Place custom clubs** keeps its own `CREATE SEASON (n)` / `CREATE (n)`
  header door: it opens when either New League custom door is pressed and has
  at least one valid custom club and one active league. Otherwise the season is
  created straight away.

- **Slots:** a custom club takes over one club in the save's active domestic
  leagues (never a stub). The slot keeps its id, league, country and tier, so
  fixtures, tables, cups, continental places and history carry on under the new
  name. Each custom club and each slot is used at most once.
- **One-tap swap:** tap a custom club to select it, then `SWAP` on a league club.
  Each swap row shows the pair, its finance status (`Default finances` or
  `Custom finances`), a `FINANCES` button and `UNDO  ×`; tapping `UNDO  ×`
  removes it.
- **Placement finances:** `FINANCES` expands at most one swap to show that
  league's real computed defaults next to `Opening cash (£)`, `Revenue base (£)`,
  `Wage budget (£)` and `Reputation (1-99)`, with `RESET TO DEFAULTS` and `DONE`.
  Blank fields use the default; invalid whole-pound/1–99 values show an inline
  red error and keep `CREATE SEASON` disabled. Moving the same club to a
  different slot starts fresh blank overrides; undo and pruning drop them.
  `Esc` blurs a focused override before leaving the screen.
- **Right pane:** a club search plus one chip per active league. A swapped row
  shows the custom club with `WAS <old name>`.
- **Layout:** 960 units and wider shows both panes side by side; narrower shows
  `CUSTOM CLUBS (n)` / `LEAGUE CLUBS` tabs. Doors are at least 44 units tall on
  touch.
- **Doors:** `CREATE SEASON (n)` (`CREATE (n)` on narrow phones) creates with
  the swaps; `SKIP` clears them and creates; `BACK` returns to the wizard and
  keeps them. Swaps whose league or custom club is no longer included are dropped
  with a notice.
- **The rewrite:** before the season starts, the slot's identity, colours,
  stadium, formations, style and manager become the custom club's. The old
  club's players and their stats are removed and the custom squad joins. The
  custom manager takes the seat. Finances come from stature plus that placement
  slot's overrides (see [Stature](#stature)); academy comes from stature. The
  save records each slot, club id, name, fingerprint and version.

## Loading a save that uses custom clubs

Opening a save checks every custom club it uses, once, before anything loads.

- **Blocked:** if a file is missing, unreadable, invalid, has a different id or
  is from a newer version, Load League stays open with a red banner such as
  `! Cannot open "My League": custom club "Redwood Athletic" is missing
  (user://custom_clubs/<id>.json)`. The save is not touched.
- **Edited:** if the file changed since the save started, the save opens and the
  Hub shows `i  Custom club "NAME" was edited since this save started. This save
  keeps its copy.` with `DISMISS  ×`. The save keeps its own copy of the club.

## Invariants

[C-SETUP-06](League-setup-constraints) covers valid club files,
[C-SETUP-07](League-setup-constraints) stature defaults and overrides,
[C-SETUP-08](League-setup-constraints) placement,
[C-SETUP-09](League-setup-constraints) removing the replaced club's players and
manager, and [C-SETUP-10](League-setup-constraints) the load checks.

## For agents

- Code: `CustomClubSchema`, `CustomClubPlayers`, `CustomClubStore`
  (`scripts/data/`); `CustomClubStature`, `CustomClubSquad`, `CustomClubPresets`,
  `CustomClubDefaults` (`scripts/sim/custom_clubs/`); list screen
  `CustomClubsScreen` / `CustomClubsFlow`, editor `CustomClubWizard` /
  `CustomClubWizardFlow` / `CustomClubSteps` / `CustomClubSquadTable` /
  `CustomClubSquadRow` / `CustomClubPlayerInspector` (`scripts/ui/`).
- Placement: `CustomClubPlacement`, `CustomClubRewrite`, `CustomClubStaff`
  (`scripts/sim/custom_clubs/`), `CustomClubLoadCheck` (`scripts/data/`), the
  New League step `LeaguePlaceSheet` / `LeaguePlaceView` / `LeaguePlaceDoors`.
- E2E: `tools/e2e/custom_clubs_e2e.gd` (tier 2), `ui-playtest-e2e` screens
  `custom-clubs`, `custom-club-editor`, `league-placement`.
- Example file: `data/custom_club_example.json`.
- Issues: #2267 (container), #2268, #2269, #2270, #2271.
