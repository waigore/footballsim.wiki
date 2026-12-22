# UX — Main menu

| Field | Value |
|-------|-------|
| **Purpose** | Cold-start and between-session entry: start a match, resume a waited match or season, run or load a league season, open settings, or quit |
| **Entry** | App launch (no fixture arguments), `M` / the bar's `MENU` door during a match, or `MAIN MENU` from a live season |
| **Exits** | **Resume match** → the paused match; **Resume season** → the loaded season's hub (or podium); **Start Sim** → fixture picker; **New League** → setup wizard (one confirm while a season waits); **Load League** → save list; **Custom Clubs** → [custom clubs](custom-clubs#custom-clubs-screen); **Settings** → settings; **Quit** → quit confirm |
| **Rules** | None — presentation and navigation only |

## Regions

| Region | Contents |
|--------|----------|
| Backdrop | Five generic football stills (stadium, duel, keeper, trophy, celebration) cycling with a slow Ken Burns drift and a crossfade; no real likenesses or licensed marks |
| Left scrim | Soft gradient so the wordmark and doors always sit on dark pixels |
| Wordmark | **FOOTBALL SIM** (SIM in broadcast gold) with the tagline `PREMIER LEAGUE MATCH SIMULATOR`; the tagline is dropped only when the band above the doors cannot hold it |
| Doors | One gold door: `RESUME MATCH` while a match waits, otherwise `RESUME SEASON` while a loaded season waits, otherwise `START SIM`. The column reads `RESUME MATCH` (only while a match waits), `RESUME SEASON` (only while a season is loaded), `START SIM`, `NEW LEAGUE`, `LOAD LEAGUE`, `CUSTOM CLUBS`, `SETTINGS`, `QUIT` ([DR-20261126-19](dr-20261126-19), [DR-20261201-01](dr-20261201-01)) |
| Footer | Desktop: the key the gold door answers — `ENTER  RESUME MATCH`, `ENTER  RESUME SEASON` or `ENTER  START SIM` — with `ESC  QUIT`, and the current menu-music level. Touch: `TAP A DOOR TO BEGIN` |

## Actions

| Action | Desktop | Touch |
|--------|---------|-------|
| Resume match (match waiting) | Click, or `Enter` — the gold door and its advertised key | Tap |
| Resume season (season loaded) | Click, or `Enter` when no match waits, `R` while a match also waits | Tap |
| Start Sim | Click, or `T` while a match or season waits, `Enter` on a cold start | Tap |
| New League | Click, or `N`; with a season loaded both raise `START A NEW SEASON?` first | Tap |
| Load League | Click, or `L` | Tap |
| Custom Clubs | Click, or `C` | Tap |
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
| Cold start | Menu over the still track: six doors, `START SIM` gold and `ENTER  START SIM` in the footer; any match behind is paused and its HUD hidden |
| Match waiting | A paused match adds `RESUME MATCH` as the leading gold door with `ENTER`; `START SIM` follows it with `T`, and the footer reads `ENTER  RESUME MATCH` |
| Season waiting | A loaded season adds `RESUME SEASON` — the leading gold door with `ENTER` when no match waits, one row under `RESUME MATCH` with `R` when one does — and the footer names the gold door; it reopens the hub, or the podium once the season is complete ([DR-20261201-01](dr-20261201-01)) |
| New League over a season | `START A NEW SEASON?` with the body `Your current season stays on disk.`, `START` and `CANCEL`; confirming opens the wizard, cancelling returns with the season still waiting. A cold start asks nothing |
| Six to eight doors | The column tightens its gaps so every door stays on a phone screen; a landscape window too short for one column lays the doors out in two |
| Phone (compact) | The title block sits in the band above the column, lifted where six doors need the room; the tagline reads on a landscape handset of either door count ([DR-20261126-04](dr-20261126-04)) |
| Window too short for both | The doors keep their tap size and the wordmark leaves; a five-door column keeps a smaller wordmark first |
| Quit confirm | Modal over the menu: `QUIT FOOTBALL SIM?` with a red **QUIT** and a **CANCEL** |

## Platform notes

- Every door is at least 44 design units tall; on a phone the overlay is scaled
  so one design unit is about one density point, keeping the same tap size. A
  window shorter than any handset trades the last eight units off each door
  (36) rather than clipping one, so all seven stay on the sheet
  ([DR-20261201-01](dr-20261201-01)).
- The wordmark block and the door column are placed by one layout and never
  overlap ([DR-20261126-04](dr-20261126-04)). As the window shrinks the title
  gives way in order: it is lifted above the column, the tagline is dropped, the
  wordmark falls down a size ladder, and only a window shorter than any handset
  keeps its doors and drops the wordmark. The wordmark never paints past the
  sheet's right edge, so a portrait window reads a smaller one.
- The still motion is decorative: it never covers a door and never takes input.
- Menu music plays here and on settings only; it stops at kick-off, and Resume
  stops it the same way.
