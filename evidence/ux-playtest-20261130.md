# UX playtest — 2026-11-30 (macOS arm64, 1600x900 + 2560x1440)

- Platform: macOS 27.2 arm64, Godot 4.7.2, desktop build from `250c714`
  (`test(speed): pay once for market seasons and keep cup_settle thin (#707)`)
  on `main`.
- Method: the real `res://scenes/main.tscn` booted in-engine and driven through
  the game's own input router (`main._input` with genuine `InputEventKey`
  objects), so every press went through the same hit tables a player's key
  press does; frames were read from the live viewport at both sizes. The host
  session was screen-locked for the whole run, so no OS screenshot or synthetic
  input was possible (`computer_use` refused with `screen_locked`). Each run
  used its own Godot user dir.
- Session: main menu → `SETTINGS` (volume to 0% and back) → `QUIT` confirm
  (Esc, cancel) → `NEW LEAGUE` wizard (Esc and `BACK` both return to the menu)
  → `START SIM` picker (league chips, `TAB` random, `ENTER` kick-off) →
  pre-match briefing → **one single match to full time** (`MUN 1-1 MCI`,
  `MUN 1-2 MCI` and `MUN 1-4 MCI` on later passes) → **league season**: hub
  (`Today's Fixtures`) → armed a `PREMIER LEAGUE · GW 9` row (`WATCH`) →
  `CONTINUE` → briefing → **watched that league fixture to full time**
  (`AVL 1-0 MCI`, also `0-1`, `2-1`) → held full-time card → `SPACE` back to
  the hub with the result stored → `TABLES`, `CALENDAR`, `LEAGUE TABLE` →
  encyclopedia league page. One pass also left a watched match mid-play with
  `M` and let the hub finish it behind the drawer (`89 OF 380 PLAYED ·
  FINISHING THE WATCHED MATCH` → `90 OF 380 PLAYED`). The same non-match
  surfaces were then re-shot at 2560x1440.

## Clean passes worth recording

- **League loop end to end, both sizes**: arm a row → `WATCH` chip (bright
  gold) → `CONTINUE` → briefing → full time → `SPACE` → the hub shows
  `AVL 2-1 MCI` with both clubs' scorers and cards, and the header counter
  moves `80 OF 380 PLAYED` → `90 OF 380 PLAYED` (one gameweek of ten).
- **Leaving a watch mid-play** (`M` at 00:49) keeps the hub usable and paints
  `89 OF 380 PLAYED · FINISHING THE WATCHED MATCH`; when it settles the note
  disappears and the row reads `FT 1-0`. No dead end.
- **Full-time card**: at the whistle `PAUSE`, `SIM` and `SKIP` paint dead,
  `PLAY AGAIN` takes the gold underline, and `PRESS SPACE TO RETURN TO THE
  SEASON` really does return to the hub (`result_hold` clears, the league
  layer comes back, HUD hides). `R` at full time is ignored as designed.
- **Settings / quit confirm / wizard / picker**: no clipping or overlap at
  either size. Returning from `SETTINGS` restores the menu with `START SIM`
  as the primary door; `ESC` in the wizard and the wizard's own `BACK` both
  land on the main menu, not on a blank layer. Volume to 0% shows `0% MUTES
  THE MENU MUSIC · CROWD IS UNAFFECTED` and the slider stays usable.
- **League table and calendar**: twenty ranked rows with place bands, group
  headers `OVERALL / HOME / AWAY` aligned over their columns, nothing clipped
  at either window size. The calendar's `FIXTURES PLAYED / TOTAL` legend and
  its `10/10` / `0/10` day fractions agree with the season (October 2026 opens
  on Thursday 1st, so the leading blanks are correct).

## Legibility pass (`RUB-P1-07`, non-match chrome, two window sizes)

The chrome is laid out in a design space and upscaled, so both sizes were read
side by side rather than assumed:

- 1600x900 runs on a 1600x900 canvas with the chrome scale at **1.25** (design
  space 1280x720), `TypeDensity` 1.25.
- 2560x1440 keeps the scale at **1.25** on a 2048x1152 canvas (design space
  1638.4x921.6), `TypeDensity` 2.00, so captions land ~1.6x larger in pixels.

Menu, settings, quit confirm, wizard, picker, hub, table, calendar and the
encyclopedia league page were compared at both sizes: captions, hints and
secondary copy stay inside their panels, nothing is painted at a fixed pixel
size, and secondary copy (slider notes, sub-captions, footer hints) stays
comfortably readable when the window grows. The match overlay's own sizing is
not in scope and was not judged.

![Desktop main menu, 1600x900](images/ux-20261130-menu-1600.png)
![League hub at 2560x1440](images/ux-20261130-f2-hub-2560.png)
![Throughout a watched league fixture](images/ux-20261130-f2-hud-2560.png)
![Held full-time card](images/ux-20261130-f3-ft-card-2560.png)
![Hub after the whistle, result stored](images/ux-20261130-f3-hub-2560.png)
![League table](images/ux-20261130-table-2560.png)
![Calendar](images/ux-20261130-calendar-2560.png)
![Pre-match briefing](images/ux-20261130-f2-briefing-2560.png)
![Settings](images/ux-20261130-settings-2560.png)

## Findings

### F1 — The fixture picker advertises league keys 10, 11 and 12, and no key press can ever reach them

- Issue: https://github.com/waigore/footballsim/issues/717
- Kind: bug (dead control / copy) · Severity: major (keyboard-only players
  cannot pick Serie A, Serie B or La Liga 2)
- The picker's footer legend is built from the chip list, so it prints every
  chip's index:

  `1 ALL · 2 PREMIER LEAGUE · 3 CHAMPIONSHIP · 4 LEAGUE ONE · 5 LEAGUE TWO ·
  6 NATIONAL LEAGUE · 7 LA LIGA · 8 BUNDESLIGA · 9 2. BUNDESLIGA ·
  10 SERIE A · 11 SERIE B · 12 LA LIGA 2 · ESC MENU`

  but the handler only maps **one** key to a chip, through
  `LeagueChrome.league_key_row(code, …)` with `pick := code - KEY_1`. Godot has
  no `KEY_10`, so a key press can only produce indexes 0–8: measured
  `allowed keys = 9 (1–9)`, `advertised = 12`. Pressing `9` selects
  `2. BUNDESLIGA`; there is no keystroke that selects `SERIE A`, `SERIE B` or
  `LA LIGA 2`, even though the footer names them and numbers them.
- Probed directly on the live sheet: `league:SA` is a real clickable pill
  (`click("league:SA")` → filter `SA`, 20 clubs) and all twelve pills exist in
  the button table, so this is purely the keyboard route. `SERIE A reachable=
  false`, `SERIE B=false`, `LA LIGA 2=false`.
- Locus: `scripts/ui/league_chrome.gd:200-207` (`picker_league_keys` numbers
  every row) against `:210-214` (`league_key_row` only accepts `KEY_1`–`KEY_9`)
  and `scripts/ui/team_select.gd:176-180`.
- Wiki alignment: rules silent — pure chrome. #279 fixed the same legend's
  *under*-claim (`1/2/3 LEAGUE` over five working chips); this is the mirror
  case after two more competitions were added.

![The picker with its twelve chips, 2560x1440](images/ux-20261130-f1-picker-2560.png)
![The chip row: twelve pills, gold ALL selected](images/ux-20261130-f1-pills-2560.png)
![The footer legend numbering all twelve, 2560x1440](images/ux-20261130-f1-legend-2560.png)
![The same picker at 1600x900](images/ux-20261130-f1-picker-1600.png)

### F2 — One league fixture is captioned three ways: `GW 9` on the hub, `MATCHDAY 9` on the briefing, and no round at all in the match HUD

- Issue: https://github.com/waigore/footballsim/issues/718
- Kind: inconsistency · Severity: minor
- The same Premier League fixture (Aston Villa v Manchester City, 17/OCT/2026)
  is named three different ways on the way into the match:
  - hub section head `PREMIER LEAGUE  ·  GW 9`
    (`LeagueExtra.league_head_text`, painted by the plan strip and the
    calendar);
  - briefing metadata `PREMIER LEAGUE · MATCHDAY 9 · 17/OCT/2026 · 12:30`
    (`MatchBilling.caption`);
  - match HUD top-left `PREMIER LEAGUE · ATT. 42,857` — the round is dropped
    entirely, because `HudTopBand.billing_line` only appends
    `MatchBilling.round_label()`, which is `""` for a league matchday.
- Probed on one fixture in one pass: `HUB head = PREMIER LEAGUE · GW 9` /
  `PREMATCH = PREMIER LEAGUE · MATCHDAY 9` / `HUD line = PREMIER LEAGUE` with
  `round_label() = ''`.
- Two vocabulary words for one concept (`GW` vs `MATCHDAY`) plus a surface
  that names neither. #561 fixed the *cup* case (a Q1 first leg wrongly
  captioned `MATCHDAY 1`); the plain league case still disagrees with itself.
- Locus: `scripts/ui/league_extra.gd:119` (`"GW %d"`) against
  `scripts/data/match_billing.gd:107` (`"MATCHDAY %d"`) and
  `scripts/ui/hud_top_band.gd:143-149` (round omitted when empty).
- Wiki alignment: rules silent — this is chrome vocabulary, not a sim rule.

![Hub section head: PREMIER LEAGUE · GW 9](images/ux-20261130-f2-hub-section.png)
![The hub it sits in](images/ux-20261130-f2-hub-head.png)
![Briefing: PREMIER LEAGUE · MATCHDAY 9](images/ux-20261130-f2-brief-head.png)
![Match HUD: no round](images/ux-20261130-f2-hud-head.png)

### Smaller observations (not filed)

- `SUGGEST WATCHES` can legitimately return nothing (it needs a top-six v
  top-six pairing among the day's pending fixtures): on the 17/OCT/2026
  gameweek it found 0 of 10 rows on one seed and 1 on three others, and the
  sheet gives no feedback either way. Recorded, not filed — the silence is
  defensible and a seed sweep would be needed to call it a defect.
- The hub's `BACK` on the season root is painted as a live door but is
  intentionally inert (#169); recorded again, unchanged.
- `CLICK A GAME TO SWITCH AUTO / WATCH` correctly becomes `CONTINUE OPENS THE
  NEXT WATCH` the moment a row is armed — the two hints do not compete.
