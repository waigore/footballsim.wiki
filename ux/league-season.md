# UX — League season

| Field | Value |
|-------|-------|
| **Purpose** | Run a god-mode Premier League season: set it up, plan each matchday, watch what you choose, browse the season, finish on the podium |
| **Entry** | Main menu → **NEW LEAGUE** or **LOAD LEAGUE** |
| **Exits** | `MENU` / `Esc` → main menu; BACK from the first page → main menu |
| **Rules** | [Season](season) |

## Screens

| Screen | Contents |
|--------|----------|
| New league | Save name (typed on the keyboard), `REAL FIXTURES` / `GENERATED`, `FIXTURE DAYS` / `EVERY DAY`, `CREATE SEASON`, `BACK` |
| Load league | One row per named save with its date and status; tap to open, `X` deletes; `BACK` |
| Hub | Save name, date and gameweek, played/total; today's fixtures with an `AUTO`/`WATCH` chip each (the list scrolls when the day has more games than the phone shows); `SUGGEST WATCHES` after five rounds; the table with zone bands on wide screens, where each club row opens that club's team page; `CONTINUE`, `TABLE`, `CALENDAR`, `MENU` |
| Table | All 20 rows with a coloured band per place (UCL, UEL, UECL, relegation) and a legend; every club row opens that club's team page |
| Calendar | Month grid with a played/total count on fixture days, `<`/`>` month doors, the selected day's fixtures below; `BACK` |
| Roundup | Every result from the matchday just played, with scorers; tap a row for the report |
| Report | Big score line, then goals, assists and cards by minute |
| Podium | Champion, runner-up, European places, relegated clubs, top scorer, `TABLE`, `MAIN MENU` |

## Flow

1. **New league** → name it, pick the calendar and the advance policy → the hub
   opens on gameweek one.
2. **Plan** the matchday: tap a fixture's chip to switch `AUTO`↔`WATCH`; tap a
   watched fixture to open the match viewer. `SUGGEST WATCHES` flags the games
   between clubs in the current top six.
3. **Continue** settles every `AUTO` fixture, shows the roundup, and moves the
   clock to the next fixture day. A watched fixture stops the clock until the
   match is played.
4. **Browse**: table, calendar, any played fixture as a historical report — and
   any club row (on the hub's table column or the full table) opens that club's
   team page, whose `‹ BACK` / `Esc` / `✕` returns to the season exactly where it
   was left.
5. **Finish**: the last result opens the podium. `MAIN MENU` ends the session;
   **Load league** reopens the save.

## Actions

| Action | Mouse / keyboard | Touch |
|--------|------------------|-------|
| Choose a door or chip | Click, or `Enter` on the hub | Tap |
| Type the save name | Keyboard while the wizard is open | On-screen keyboard |
| Back / exit | `Esc`, `Backspace`, or the BACK door | Tap BACK |
| Continue on the hub | `Enter` | Tap CONTINUE |
| Open a club's team page | Click a club row on the hub table or the full table | Tap the row |
| Leave the team page | `‹ BACK`, `Esc`, `Backspace` or `✕` → the season, where it was left | Tap BACK or ✕ |
| Scroll a sheet | Wheel, trackpad pan, drag, `↑`/`↓`, `Page Up/Down`, `Home/End` | Drag a finger |

## States

| State | Feedback |
|-------|----------|
| No saves | The load list says to start a New League |
| Watched fixture pending | The hub keeps its date; the chip reads `WATCH` |
| Broken save | The load screen reports that the save could not be opened |
| Season complete | The hub offers `PODIUM`; reopening the save lands there |

## Platform notes

- Every door, chip and row is a tap target of at least 24 design units; the
  overlay scales so a phone tap is about 44 real units.
- The hub drops the table column on a short viewport, so the fixture list gets
  the width; the bottom bar stays on screen.
- Any sheet taller than the viewport scrolls inside the band between the header
  and the bottom bar; the header, `BACK` and the bottom doors stay fixed. Drag,
  wheel, trackpad pan and the scroll keys all move it ([ux](ux) scroll contract).
- Nothing on the critical path needs hover.
