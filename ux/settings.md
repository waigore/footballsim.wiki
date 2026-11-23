# UX — Settings

| Field | Value |
|-------|-------|
| **Purpose** | Adjust the menu music level |
| **Entry** | Main menu → **Settings** |
| **Exits** | **Back** / `Esc` → main menu |
| **Rules** | None — audio preference only |

## Regions

| Region | Contents |
|--------|----------|
| Header | `FOOTBALL SIM` wordmark, `AUDIO · PREFS` kicker, centred `SETTINGS` title |
| Card | `MENU MUSIC` with the current percentage, a `−` / `+` step pair and a draggable track |
| Footer | `0% MUTES THE MENU MUSIC · CROWD IS UNAFFECTED` |
| Back | Top-right `‹ BACK` door (44 units tall) |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Set volume | Click or drag the track; `←`/`A` and `→`/`D` step by 10% | Drag the track, or tap `−` / `+` |
| Back | Click `BACK`, or `Esc` | Tap `BACK` |

## Behaviour

- The only control is menu music volume. Crowd ambience and match stings are
  unaffected.
- The level applies immediately and is saved to `user://prefs.cfg` under
  `bgm_volume`; it is reloaded on the next launch.
- `0%` mutes the menu music (the player keeps its position, so raising the
  level resumes instantly).
- The launcher's `--clear-cache` wipes the userdata folder, including this file.
- The track is a ~2:40 looping techno cue; it plays on the menu and settings
  only and stops when a match starts.

## Platform notes

- The card, track and step doors are derived from the design viewport, so the
  phone overlay gets the same layout at 44-unit tap targets.
- No hover-only affordance: the track is draggable and the step doors are
  tappable.
