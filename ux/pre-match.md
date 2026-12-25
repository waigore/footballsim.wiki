# UX — Pre-match

| Field | Value |
|-------|-------|
| **Purpose** | Give a watched match its broadcast context before the sim starts: the expected elevens, who is out, a manager line each and a desk blurb |
| **Entry** | League **CONTINUE** when the day's next fixture is on **Watch**, or the fixture picker's **KICK OFF** |
| **Exits** | **CONTINUE** / **KICK OFF** → the match; a season Watch's **SKIP** → **Today's Fixtures** for the current date with that fixture settled as AUTO; **BACK** / `Esc` → **Today's Fixtures** (season Watch) or the picker, with the match **not** started |
| **Rules** | [Season](season), [Injuries](injuries), [Suspensions](suspensions) |

Established by [DR-20261125-14](dr-20261125-14); controls and doors by [DR-20261215-05](dr-20261215-05); briefing exits and hub landing by [DR-20261225-16](dr-20261225-16).

## Regions

| Region | Contents |
|--------|----------|
| Header | Product wordmark, `PRE-MATCH`, and the match's own competition · round · `D/MMM/YYYY · HH:MM` (`PREMIER LEAGUE · GW 5`, the same round word the hub and the match HUD use, or `FRIENDLY`); `BACK` top-left; and on a season Watch, `SKIP` then a 12-unit gutter then the gold `CONTINUE` in the top-right cluster. A friendly shows the gold `KICK OFF` alone. The caption drops before the title shortens, and no title or caption paints under a door |
| Club strip (per side) | Club colour bar, abbreviation, full name, and the shape on the pitch with the table place and the last five results (`4-2-3-1 · 7TH · W D L W W`, oldest first). A place is a real ordinal in caps ([DR-20261126-06](dr-20261126-06)) |
| Pitch (per side) | The expected XI in the club's own shape and kit, facing the other side; shirt number in each disc, the armband ringed in gold, surnames under the discs when the pitch is wide enough (numbers only on a narrow window) |
| `IN GOAL` (per side) | One gold line under the pitch when the club's own keeper does not start: `IN GOAL · <NAME> · STAND-IN`. Silent when a card keeper starts ([DR-20261201-06](dr-20261201-06)) |
| `OUT` (per side) | One line per absentee, `INJ`, `BAN` or `CUP` with the player's name and a public return: injuries in weeks or months, bans in matches, and a cup-tie reading `CUP-TIED · <competition>` or `CUP-TIED · UEFA`. No absence reads `NO ABSENCES`; a long list shows four (three on a phone) and counts the rest `+n MORE`. When the side has seven to ten fit bodies the heading appends `SHORT · N/11` |
| Quote (per side) | The manager's name and one line inside the 46-unit quote box — richer pools cover knockout ties, derbies, title races, board pressure, good or poor form, unbeaten runs and the plain respect line |
| `ONES TO WATCH` | A Controls-first strip directly above the news strip, at the same width, with at least 8-unit gaps below the quotes and above the news. Up to two rows on desktop (`54` units for two, `30` for one) and one row on a compact or phone viewport (`30`, or `44` for an interactive entity row). Each row reads `[CATEGORY] · [flag if club] [Entity] — [fact]`, such as `GOLDEN BOOT · HAALAND — 22 goals, 1 clear at top`. Hidden completely when no competitive stake applies, including single-match and pre-season friendlies |
| News strip | `◈` and a short desk blurb chosen first by stake priority: knockout or 2nd-leg aggregate, derby day, title race, survival watch, pressure game, form watch, the plain matchday briefing, or `FRIENDLY` for a single match |
| Doors | `KICK OFF` (single match) or `CONTINUE` (season Watch) as the gold primary in the top-right corner, `BACK` top-left, and `SKIP` beside the primary only while the briefing belongs to a season Watch. There is no bottom bar |

## Actions

| Control | Does |
|---------|------|
| `KICK OFF` / `CONTINUE`, `Enter`, `Space` | Start the match |
| `SKIP`, `S` | On a season Watch only: settle this fixture through the AUTO path, record the result and return to **Today's Fixtures** for the current date, whichever league sheet opened the briefing. No confirmation, no match viewer and no report |
| `BACK`, `Esc`, `Backspace` | Leave without starting: a season Watch returns to **Today's Fixtures** for the current date and the fixture keeps its `WATCH`; the picker returns with the same two clubs |

- The XI is **read-only**: the strongest available eleven, minus anyone the
  season has ruled out. There is no editing, no bench list and no swap.
- `SKIP` never starts the broadcast. It is a second way out of the watch, not a
  kick-off, and it is offered only while `season.watching_fixture` is set and
  equals the briefed fixture.
- `SKIP` settles exactly once. A repeat press, an already-played fixture or a
  cleared watch records nothing again; other Watch fixtures on the same day stay
  pending for their own Continue. The clock never moves.
- A season Watch briefing's `SKIP` and `BACK` both land on Today's Fixtures for
  the current date whichever league sheet opened it (hub, Results roundup, match
  report, ToI News, Calendar, Cups, Europe, CONMEBOL or AFC). The landing clears
  stale report/roundup state, report filters and league page history so `BACK`
  is disabled at the hub root, updates the active calendar month, keeps same-day
  Today's Fixtures competition/`FOLLOWED` filters, and resets those filters to
  `ALL` with `FOLLOWED` off when the clock date moved ([DR-20261225-16](dr-20261225-16)).
- A friendly or single-match briefing offers no `SKIP` and `S` does nothing.
- Nothing on this screen needs hover; every door is a tap target on a phone.

## States

| State | Reads |
|-------|-------|
| League watch | `PREMIER LEAGUE · GW n`, `CONTINUE`, absences and form from the save |
| Single match | `FRIENDLY · SINGLE MATCH`, `KICK OFF`, no date, no matchday, no season absences |
| Competition | The caption, the desk blurb, the broadcast's fixture panel and the opening team sheet print the same competition for the same match ([DR-20261126-06](dr-20261126-06)) |
| Nobody out | `OUT · 0` and `NO ABSENCES` on each side |
| Settled | The fixture is played through the AUTO path, the hub shows its result and no briefing or broadcast opens |
| Short side | A watched fixture with fewer than seven fit bodies never opens the briefing: Continue settles straight to the forfeit or void report (`FORFEIT · TOO FEW PLAYERS` / `VOID · BOTH SIDES SHORT`). Seven to ten fit bodies opens the briefing with every ruled-out body under `OUT` and `SHORT · N/11` in the `OUT` panel |
| Long absence list | Three rows on a phone, four on desktop, then `+n MORE` |

## Platform notes

- One reading surface at every size, like the rest of the non-match chrome: type
  is lifted by the shared density floor and scales with the window.
- Side by side on every size — the two pitches always face each other; the
  pitches shrink and the names drop out (numbers only) on a narrow window rather
  than stacking the sides.
- Touch has no keyboard, so `SKIP`, `BACK` and the gold primary are always
  visible doors; a season Watch's `SKIP` sits beside the primary, and a friendly
  has no `SKIP` to show.
- On a phone `BACK`, `SKIP` and the gold `KICK OFF` / `CONTINUE` are laid 44
  design units high, in the same header band; the header may reduce to
  `BACK`, `SKIP`, `CONTINUE` with no title or caption
  ([UX](ux#tap-targets), [DR-20261128-02](dr-20261128-02)).
- The news strip anchors to the bottom 12-unit inset. The bottom bar, its
  countdown and its key line no longer exist.
- On a compact viewport the `ONES TO WATCH` strip yields before the pitches:
  if reserving it would take either pitch below its 76-unit floor the `OUT`
  panel drops from three rows to two (`+n MORE` counts the rest); if the strip
  still would not fit it hides cleanly and the three `OUT` rows return.

## Ones to watch

The strip lists up to two further stakes on desktop and at most one on a
compact or touch viewport. The news headline is chosen first; the strip then
fills from remaining distinct hooks in this order:

1. Knockout or 2nd-leg aggregate stakes not already named in the news.
2. Golden Boot or scoring-race clash.
3. Hot form or a starter one goal from a milestone.
4. Former-club reunion starter.
5. Starter one yellow card from a live suspension cut-off.
6. Manager seat pressure or a club streak not already named in the news.

The strip never repeats the news headline, never duplicates a player or
category, and only names players in today's starting eleven; anyone listed
under `OUT` or `IN GOAL · STAND-IN` is skipped. A row centred on a player is a
player door — tap opens the Player Wiki, hold opens the Players of Interest star
card. A single-club row carries the country flag and is a club door — tap opens
the Club Wiki, hold opens Teams of Interest. A fixture-wide aggregate row stays
plain text. On touch builds an interactive row is 44 design units high.
