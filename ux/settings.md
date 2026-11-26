# UX — Settings

| Field | Value |
|-------|-------|
| **Purpose** | Adjust the menu music level, the match HUD's chrome and the match view |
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
| Footer hint | `0% MUTES THE MENU MUSIC · CROWD IS UNAFFECTED` under the volume track |
| Back | Top-left `‹ BACK` door (44 units tall) |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Set volume | Click or drag the track; `←`/`A` and `→`/`D` step by 10% | Drag the track, or tap `−` / `+` |
| Show/hide the match HUD | Click the `MATCH HUD` switch | Tap the switch |
| Set the match view | Click a `MATCH VIEW` segment, or `1` / `2` / `3` | Tap a segment |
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
- **The rows fit the card.** A wide card keeps `MATCH VIEW` on the segments'
  line; a narrow (portrait) card stacks the title above them. On a short design
  space the card starts higher and the rows compress: the volume hint, the
  track's `0` / `100` end labels and the row dividers drop before any control
  falls below the 44-unit tap floor.
- The three preferences share one file, and each save edits only its own key, so
  changing the volume never resets the HUD choice or the match view, or the other
  way round.
- The launcher's `--clear-cache` wipes the userdata folder, including this file.

## Platform notes

- The card, its three rows, the track, the switch and the segments are derived
  from the design viewport, so the phone overlay gets the same layout at 44-unit
  tap targets.
- No hover-only affordance: the track is draggable, and the step doors, the
  switch and the view segments are tappable.
