# UX — Settings

| Field | Value |
|-------|-------|
| **Purpose** | Adjust the menu music level, the match HUD's chrome, the match view and the display currency |
| **Entry** | Main menu → **Settings** |
| **Exits** | **Back** / `Esc` → main menu |
| **Rules** | None — audio and presentation preferences only |

## Regions

| Region | Contents |
|--------|----------|
| Header | Centred `SETTINGS` title; `BACK` sits in the top-left corner the wordmark used to hold |
| Card, first row | `MENU MUSIC` with the current percentage, a `−` / `+` step pair and a draggable track |
| Card, second row | `MATCH HUD` with an `ON` / `OFF` switch and the line `ON SHOWS THE BARS · SCORE AND MATCH CARDS STAY`, so the caption and the switch agree on what `ON` means ([DR-20261125-13](dr-20261125-13), [DR-20261126-11](dr-20261126-11)) |
| Card, third row | `MATCH VIEW` and three segments — `HIGHLIGHTS`, `GOALS ONLY`, `FULL MATCH` — the chosen one in gold with a rule under it ([DR-20261125-20](dr-20261125-20)) |
| Card, fourth row | `CURRENCY` below `MATCH VIEW`, separated by the same hairline divider, with one segment per configured code in default-first order — `£ GBP`, `€ EUR`, `$ USD`, `A$ AUD` — generated from `data/market_rules.json`; the saved code is gold ([DR-20261224-06](dr-20261224-06)) |
| Footer hint | `0% MUTES THE MENU MUSIC · CROWD IS UNAFFECTED` under the volume track |
| Back | Top-left `‹ BACK` door (44 units tall) |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Set volume | Click or drag the track; `←`/`A` and `→`/`D` step by 10% | Drag the track, or tap `−` / `+` |
| Show/hide the match HUD | Click the `MATCH HUD` switch | Tap the switch |
| Set the match view | Click a `MATCH VIEW` segment, or `1` / `2` / `3` | Tap a segment |
| Set the display currency | Click a `CURRENCY` segment | Tap a segment |
| Back | Click `BACK`, or `Esc` | Tap `BACK` |

## Behaviour

- **Menu music.** Crowd ambience and match stings are unaffected. The level
  applies immediately and is saved to `user://prefs.cfg` under `bgm_volume`; it
  is reloaded on the next launch. `0%` mutes the menu music (the player keeps
  its position, so raising the level resumes instantly). The track is a ~2:40
  looping techno cue; it plays on the menu and settings only and stops when a
  match starts.
- **Match HUD.** The switch reads and writes the same preference as the match's
  `HIDE HUD` pill and the `U` key: chrome on shows every broadcast band, chrome
  off leaves the scoreboard, the match cards and the pill
  ([UX — Match screen](ux/match-screen)). The row's own line says what `ON` does
  rather than what hiding does ([DR-20261126-11](dr-20261126-11)), and a hidden
  chrome's full-time card and paused banner carry their own `RESTART` / `RESUME`
  presses on a phone. It applies to the match behind the
  sheet at once — the overlay is hidden under the shell, so nothing animates —
  and is saved under `ui/hud_visible`, reloaded on the next launch.
- **Match view.** The three segments are the same choice as the match bar's mode
  door and `H` ([UX — Match screen](ux/match-screen)): Highlights (every chance
  replays), Goals only (only scored goals rewind) and Full Match. The row opens
  on the saved view and writes `ui/match_mode` as soon as a segment is picked; a
  match behind the sheet follows at once, the same way the `MATCH HUD` switch
  does. `1` / `2` / `3` pick the same three views while the sheet is open. The key
  line is printed under each caption on desktop metrics and left out on touch.
- **Display currency.** The four segments are the global display preference:
  `£ GBP` (default), `€ EUR`, `$ USD` and `A$ AUD`, in the order
  `MarketCurrency.ordered_codes()` returns (default first, then the
  `data/market_rules.json` declaration order). The row opens on the saved code
  and writes only `ui/currency` as soon as a segment is picked; the highlight
  moves at once and every money figure across club, player, transfer, podium and
  custom-club screens re-renders in the chosen currency. Stored amounts, deal
  conversion and every rules check stay in integer pounds; A-League salary-cap
  lines stay in `AUD`. An unknown code is ignored; a missing, corrupt or unknown
  stored value falls back to `GBP`. There is no keyboard shortcut — currency is
  chosen by clicking or tapping its segment.
- **The rows fit the card.** A wide card keeps `MATCH VIEW` and `CURRENCY` on
  their segments' lines; a narrow (portrait) card stacks each title above its
  buttons. On a short design space the card starts higher and the rows compress:
  the volume hint, the track's `0` / `100` end labels and the row captions drop,
  and card padding and row gaps tighten, before any control falls below the
  44-unit tap floor. The card always sits at least 8 units below the `SETTINGS`
  title and ends at least 12 units above the bottom edge.
- The four preferences share one file, and each save edits only its own key, so
  changing the volume, HUD choice, match view or currency never resets the
  others.
- The launcher's `--clear-cache` wipes the userdata folder, including this file.

## Platform notes

- The card, its four rows, the track, the switch and the segments are derived
  from the design viewport, so the phone overlay gets the same layout at 44-unit
  tap targets.
- No hover-only affordance: the track is draggable, and the step doors, the
  switch, the view segments and the currency segments are tappable.
