# UX — Settings

| Field | Value |
|-------|-------|
| **Purpose** | Adjust the menu music level and the match HUD's chrome |
| **Entry** | Main menu → **Settings** |
| **Exits** | **Back** / `Esc` → main menu |
| **Rules** | None — audio and presentation preferences only |

## Regions

| Region | Contents |
|--------|----------|
| Header | Centred `SETTINGS` title; `BACK` sits in the top-left corner the wordmark used to hold |
| Card, first row | `MENU MUSIC` with the current percentage, a `−` / `+` step pair and a draggable track |
| Card, second row | `MATCH HUD` with an `ON` / `OFF` switch ([DR-20261125-13](dr-20261125-13)) |
| Footer hint | `0% MUTES THE MENU MUSIC · CROWD IS UNAFFECTED` under the volume track |
| Back | Top-left `‹ BACK` door (44 units tall) |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Set volume | Click or drag the track; `←`/`A` and `→`/`D` step by 10% | Drag the track, or tap `−` / `+` |
| Show/hide the match HUD | Click the `MATCH HUD` switch | Tap the switch |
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
  ([UX — Match screen](ux/match-screen)). It applies to the match behind the
  sheet at once — the overlay is hidden under the shell, so nothing animates —
  and is saved under `ui/hud_visible`, reloaded on the next launch.
- The two preferences share one file, and each save edits only its own key, so
  changing the volume never resets the HUD choice or the other way round.
- The launcher's `--clear-cache` wipes the userdata folder, including this file.

## Platform notes

- The card, both rows, the track and the switch are derived from the design
  viewport, so the phone overlay gets the same layout at 44-unit tap targets.
- No hover-only affordance: the track is draggable, and the step doors and the
  switch are tappable.
