# UX — Main menu

| Field | Value |
|-------|-------|
| **Purpose** | Cold-start entry: start a match, run or load a league season, open settings, or quit |
| **Entry** | App launch (no fixture arguments), or `M` / the bar's `MENU` door during a match |
| **Exits** | **Resume match** → the paused match; **Start Sim** → fixture picker; **New League** → setup wizard; **Load League** → save list; **Settings** → settings; **Quit** → quit confirm |
| **Rules** | None — presentation and navigation only |

## Regions

| Region | Contents |
|--------|----------|
| Backdrop | Five generic football stills (stadium, duel, keeper, trophy, celebration) cycling with a slow Ken Burns drift and a crossfade; no real likenesses or licensed marks |
| Left scrim | Soft gradient so the wordmark and doors always sit on dark pixels |
| Wordmark | **FOOTBALL SIM** (SIM in broadcast gold) with the tagline `PREMIER LEAGUE MATCH SIMULATOR`; the tagline is dropped only when the band above the doors cannot hold it |
| Doors | One gold door: `RESUME MATCH` while a match waits, `START SIM` on a cold start. The column reads `RESUME MATCH` (only while a match waits), `START SIM`, `NEW LEAGUE`, `LOAD LEAGUE`, `SETTINGS`, `QUIT` ([DR-20261126-19](dr-20261126-19)) |
| Footer | Desktop: the key the gold door answers — `ENTER  RESUME MATCH` or `ENTER  START SIM` — with `ESC  QUIT`, and the current menu-music level. Touch: `TAP A DOOR TO BEGIN` |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Resume match (match waiting) | Click, or `Enter` — the gold door and its advertised key | Tap |
| Start Sim | Click, or `T` while a match waits, `Enter` on a cold start | Tap |
| New League | Click, or `N` | Tap |
| Load League | Click, or `L` | Tap |
| Settings | Click, or `S` | Tap |
| Quit | Click, or `Esc` (raises the confirm) | Tap |

The confirm key always presses the gold door, so the key the footer advertises
is the key that continues what the player was doing; no door is pointer-only
([DR-20261126-19](dr-20261126-19)). On a phone the system Back key raises the same
`QUIT FOOTBALL SIM?` confirm the `QUIT` door raises
([UX](ux#the-phones-back-key), [DR-20261128-01](dr-20261128-01)).

## States

| State | Feedback |
|-------|----------|
| Cold start | Menu over the still track: five doors, `START SIM` gold and `ENTER  START SIM` in the footer; any match behind is paused and its HUD hidden |
| Match waiting | A paused match adds `RESUME MATCH` as the leading gold door with `ENTER`; `START SIM` follows it with `T`, and the footer reads `ENTER  RESUME MATCH` |
| Six doors | The column tightens its gaps so every door stays on a phone screen |
| Phone (compact) | The title block sits in the band above the column, lifted where six doors need the room; the tagline reads on a landscape handset of either door count ([DR-20261126-04](dr-20261126-04)) |
| Window too short for both | The doors keep their tap size and the wordmark leaves; a five-door column keeps a smaller wordmark first |
| Quit confirm | Modal over the menu: `QUIT FOOTBALL SIM?` with a red **QUIT** and a **CANCEL** |

## Platform notes

- Every door is at least 44 design units tall; on a phone the overlay is scaled
  so one design unit is about one density point, keeping the same tap size.
- The wordmark block and the door column are placed by one layout and never
  overlap ([DR-20261126-04](dr-20261126-04)). As the window shrinks the title
  gives way in order: it is lifted above the column, the tagline is dropped, the
  wordmark falls down a size ladder, and only a window shorter than any handset
  keeps its doors and drops the wordmark. The wordmark never paints past the
  sheet's right edge, so a portrait window reads a smaller one.
- The still motion is decorative: it never covers a door and never takes input.
- Menu music plays here and on settings only; it stops at kick-off, and Resume
  stops it the same way.
