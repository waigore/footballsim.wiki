# UX — Pre-match

| Field | Value |
|-------|-------|
| **Purpose** | Give a watched match its broadcast context before the sim starts: the expected elevens, who is out, a manager line each and a desk blurb |
| **Entry** | League **CONTINUE** when the day's next fixture is on **Watch**, or the fixture picker's **KICK OFF** |
| **Exits** | **CONTINUE** / **KICK OFF** (or the ten-second auto-advance) → the match; **BACK** / `Esc` → the league hub or the picker, with the match **not** started |
| **Rules** | [Season](season), [Injuries](injuries), [Suspensions](suspensions) |

Established by [DR-20261125-14](dr-20261125-13).

## Regions

| Region | Contents |
|--------|----------|
| Header | Product wordmark, `PRE-MATCH`, and the match's own competition · round · `D/MMM/YYYY · HH:MM` (`PREMIER LEAGUE · GW 5`, the same round word the hub and the match HUD use, or `FRIENDLY`); `BACK` top-left and the gold `CONTINUE` / `KICK OFF` door top-right, with the caption stopping short of it |
| Club strip (per side) | Club colour bar, abbreviation, full name, and the shape on the pitch with the table place and the last five results (`4-2-3-1 · 7TH · W D L W W`, oldest first). A place is a real ordinal in caps ([DR-20261126-06](dr-20261126-06)) |
| Pitch (per side) | The expected XI in the club's own shape and kit, facing the other side; shirt number in each disc, the armband ringed in gold, surnames under the discs when the pitch is wide enough (numbers only on a narrow window) |
| `IN GOAL` (per side) | One gold line under the pitch when the club's own keeper does not start: `IN GOAL · <NAME> · STAND-IN`. Silent when a card keeper starts ([DR-20261201-06](dr-20261201-06)) |
| `OUT` (per side) | One line per absentee, `INJ`, `BAN` or `CUP` with the player's name and a public return: injuries in weeks or months, bans in matches, and a cup-tie reading `CUP-TIED · <competition>` or `CUP-TIED · UEFA`. No absence reads `NO ABSENCES`; a long list shows four (three on a phone) and counts the rest `+n MORE` |
| Quote (per side) | The manager's name and one line — derby, recent form, table pressure or the plain respect line |
| News strip | `◈` and a short desk blurb: derby day, title race, survival watch, the plain matchday briefing, or `FRIENDLY` for a single match |
| Doors | `KICK OFF` (single match) or `CONTINUE` (league Watch) as the gold primary in the top-right corner, `SKIP` as the secondary door in the bottom bar, `BACK` top-left, and the countdown line under the briefing |

## Actions

| Control | Does |
|---------|------|
| `KICK OFF` / `CONTINUE`, `Enter`, `Space` | Start the match |
| Auto-advance | Starts the match on its own after **ten seconds**, with the countdown in the caption |
| `SKIP`, `S` | **Cancels** the auto-advance: the briefing stays on screen until the player kicks off, and the caption reads `BRIEFING HELD · CONTINUE WHEN READY` |
| `BACK`, `Esc`, `Backspace` | Leave without starting: the league returns to its hub on the same day and the fixture keeps its `WATCH`; the picker returns with the same two clubs |

- The XI is **read-only**: the strongest available eleven, minus anyone the
  season has ruled out. There is no editing, no bench list and no swap.
- `SKIP` never starts a match. It is the "let me read this" door beside the
  clock, not a second kick-off.
- Nothing on this screen needs hover; every door is a tap target on a phone.

## States

| State | Reads |
|-------|-------|
| League watch | `PREMIER LEAGUE · GW n`, `CONTINUE`, absences and form from the save |
| Single match | `FRIENDLY · SINGLE MATCH`, `KICK OFF`, no date, no matchday, no season absences |
| Competition | The caption, the desk blurb, the broadcast's fixture panel and the opening team sheet print the same competition for the same match ([DR-20261126-06](dr-20261126-06)) |
| Nobody out | `OUT · 0` and `NO ABSENCES` on each side |
| Held | The countdown is gone; the briefing waits |
| Long absence list | Three rows on a phone, four on desktop, then `+n MORE` |

## Platform notes

- One reading surface at every size, like the rest of the non-match chrome: type
  is lifted by the shared density floor and scales with the window.
- Side by side on every size — the two pitches always face each other; the
  pitches shrink and the names drop out (numbers only) on a narrow window rather
  than stacking the sides.
- Touch has no keyboard, so `SKIP` and `BACK` are always visible doors; the
  `ENTER` / `ESC` key line in the bottom bar is desktop-only.
- On a phone `BACK` and the gold `KICK OFF` / `CONTINUE` are laid 44 design
  units high, in the same corners and clear of the caption
  ([UX](ux#tap-targets), [DR-20261128-02](dr-20261128-02)).
