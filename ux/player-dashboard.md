# UX — Player dashboard

| Field | Value |
|-------|-------|
| **Purpose** | One player: rating shape, simulated season and career while a save is open, or the real-world snapshot when unbound |
| **Entry** | Squad row on a club page; **PROFILE ›** on the in-match player card |
| **Exits** | `‹ BACK`/`Esc` → club page (or match); club chip → club page; `✕` |
| **Top bar** | `‹ BACK`, the star toggle, `✕` and the global search field, centred and clear of the doors ([UX §Global search](ux#global-search)) |
| **Rules** | [Season § Players of Interest](season#players-of-interest). Data: [DR-20261123-01](dr-20261123-01) |

## Regions

| Region | Contents |
|--------|----------|
| Header | Club abbreviation, player name, `CLUB · POSITION · #NUMBER · AGE · NATIONALITY` |
| Star | The header's custom PNG star toggle, left of `✕`, while a season is open: desktop reads `STAR` / `STARRED` with the star in gold when starred; a compact phone is a 44×44 icon-only toggle so the title keeps its width. It writes the save's `player_interest` only and hides with no save open ([Season § Players of Interest](season#players-of-interest), [DR-20261209-01](dr-20261209-01)) |
| Summary | Overall, position, role, height, starting XI or bench; while the season has him out, one more cell reads `STATUS` — `INJ`, `BAN` (naming the competition that serves it, e.g. `BAN · CHAMPIONSHIP`) or `CUP` (a `CUP-TIED · <competition>` reading), then the day he is back (`BACK 5/SEP/2026`, the league's date form — [UX](ux#date-display)), `BACK AFTER SEASON` when a later season serves it, or `LAPSES AT SEASON END` |
| Attributes | One shared `SIMPLIFIED` / `FULL` preference ([DR-20261128-20](dr-20261128-20)). **Simplified** (the default): six bars (Pace…Physical) or five keeper bars (Diving…Speed). **Full**: the whole sub-stat sheet as a compact multi-column grid — `ATTACKING`, `SKILL`, `MOVEMENT`, `POWER`, `MENTALITY`, `DEFENDING` (three columns on a desktop body, two on a phone), then a `CARD` block naming the source (`SOFIFA` or `SYNTHESIZED`) with potential, weak foot, skill moves and international reputation. The `SIMPLIFIED` / `FULL` door sits under the section head |
| Development | Current and potential overall, phase (`GROWING` / `PEAK` / `DECLINING`), peak age, and a `ROSTER` cell reading `ACADEMY` for a youth. An `OVERVIEW | BY FAMILY` door under the head: **Overview** draws a `curve` of OVR by age — a solid historical line meeting the gold `NOW` dot, one continuous dashed projection anchored at that dot from `DevelopmentCurve.project`, a `PEAK` tick, an always-visible `HISTORY / PROJECTION / NOW / PEAK` legend, `OVR` and `AGE` axis captions, and any curve notice in a note row below the plot — then `EXAMPLE CURVES` with `HOW FOUR TYPICAL PLAYERS DEVELOP UNDER THE SAME MODEL` and four compact sim-generated cards (`WONDERKID · EARLY RISE`, `AVERAGE STARTER · PRIME`, `LATE BLOOMER · LATE PEAK`, `DECLINING VETERAN · PAST PEAK`) in a 2×2 desktop grid or 1×4 phone stack sharing the legend. An academy youth keeps `PROMOTE` directly below his own curve, ahead of the examples. Every chart caption, tick and legend label is at least 10 units; a narrow phone wraps the legend to two rows. **By Family** is a compact table of the four outfield (or five keeper) stat families with average, peak, phase and a trend arrow ([Player development](player-development), [DR-20261224-03](dr-20261224-03), [DR-20261208-07](dr-20261208-07)) |
| Season | With a save bound: `SEASON · <season_label>` with simulated apps, goals, assists and cards, or `NO APPEARANCES YET · HE HAS NOT PLAYED IN THIS SAVE`. Unbound: the snapshot's apps, starts, goals, assists, minutes and cards |
| Form | While a save is open, the `FORM` block: the rolling average and the last up to five ratings from `player_form` (`[4.0, 10.0]`), coloured green at `≥7.5`, neutral at `6.0–7.4` and red below `6.0`, or `—` with no appearances. A watched and an auto appearance both write it; transfer survives, retirement and rollover clear it ([Player development](player-development) §Player form) |
| Career | With a save bound: cumulative simulated apps, goals, assists and cards from the live season and archive, or `NO CAREER TOTALS YET · HE HAS NOT PLAYED IN THIS SAVE`. Unbound: the snapshot's apps, goals and assists (a dash where the source has none) |
| In Footballsim | Shown only with no save open: apps, goals, assists, shots, passes and average rating once recorded from the single-match ledger. While a save is bound the duplicate `IN FOOTBALLSIM · SEASON` block is dropped; year-round per-match ratings live in the `FORM` block |
| Match by match | While a league season is open, his own goals, assists, cards and injuries fixture by fixture under `MATCH BY MATCH` (the `IN FOOTBALLSIM` prefix is dropped in save context): the day, the gameweek, the opponent as `ARS (H)` / `ARS (A)`, the score and what he did (`2 GOALS (1 PEN)`, `1 OWN GOAL`, `1 ASSIST`, `BOOKED`, `SENT OFF`, `INJURED` — the minutes stay in the report). Newest first, ten matches; each row opens the club he played ([DR-20261127-10](dr-20261127-10)). A game he watched and one the save auto-settled show the same kinds: a watched goal stores the helper the engine validated, so its `1 ASSIST` appears like an auto goal's ([DR-20261128-19](dr-20261128-19)), and an auto fixture marks its own goals at the watched rate, so its `1 OWN GOAL` appears like a watched night's ([DR-20261203-04](dr-20261203-04)) |
| Club chip | Tap to walk to the club page |
| Competition chip | The competition the player's club plays in, under the club chip; tap to walk to that hub ([DR-20261126-01](dr-20261126-01)) |

## Actions

- An academy player's **Development** section carries a `PROMOTE` door when
  `AcademyPromotion.can_promote(id, "god")` allows it, behind the shared
  `ConfirmSheet`; a blocked promotion reads `TOO YOUNG` / `LIST FULL` / `NO CLUB`
  instead ([DR-20261208-07](dr-20261208-07)).

- The `SIMPLIFIED` / `FULL` door flips the attribute reading; the choice is one
  preference shared with the squad table and the in-match card
  ([DR-20261128-20](dr-20261128-20)).
- The star toggle writes the player shortlist; holding the player's name on any listing surface raises the same card ([UX §Holding a club or player name](ux#holding-a-club-or-player-name)).
- The club chip and the competition chip are the links out of the page besides back.
- A log row opens the opponent's club page, the same door a result row carries on the
  club page ([DR-20261127-10](dr-20261127-10)).
- Scroll: wheel, trackpad pan, drag, `W`/`S`, arrows, `PgUp`/`PgDn`, `Home`/`End`.

## States

| State | Feedback |
|-------|----------|
| No real-world season line | Unbound only: “No real-world season line in the snapshot — ratings are the game's dataset” |
| No career totals | Unbound only: “No career totals in the snapshot” |
| No sim matches | “No matches recorded yet — play a match to start this ledger” |
| No appearances in this save | `NO APPEARANCES YET · HE HAS NOT PLAYED IN THIS SAVE`; career reads `NO CAREER TOTALS YET · HE HAS NOT PLAYED IN THIS SAVE` |
| Out of the squad | The summary carries a `STATUS` cell with the kind, the serving competition for a ban, and his return day (or `LAPSES AT SEASON END`). A fit player shows no status at all, and a page opened outside a season never shows one |
| Nothing in the log yet | The block says `NO GOALS OR CARDS YET  ·  HE HAS NOT SCORED, ASSISTED OR BEEN BOOKED IN THIS SAVE` |
| More than ten logged matches | The block lists the ten most recent and adds `EARLIER MATCHES NOT LISTED  ·  ONLY THE MOST RECENT ARE SHOWN` |
| No league season open | The match-by-match block is not drawn at all: a snapshot page keeps its own sections, and the header star is hidden |
| No appearances this season | The `FORM` block reads `—` instead of an average or pips |
| Player starred | The header star reads `STARRED` with a gold star, and the player's name is gold wherever the season lists him |

## Platform notes

- Attribute bars use the club colour on the fill, so the page still reads as
  that club's dossier.
- Unbound pages carry the snapshot's real-world figures; while a save is bound
  every number is the save's own simulated record or an explicit empty/inactive
  note ([DR-20261224-04](dr-20261224-04)).
