# Evidence — issue #717

- Issue: https://github.com/waigore/footballsim/issues/717
- Merged PR: #741 (fixture picker shift keys; squash 395e367)
- Platform(s) exercised: Linux desktop, real windowed runs on a display
  (xvfb) at **2560×1440**, **1600×900** and **1280×720**, driving real
  `InputEventKey` objects through `main._input`. Phone metrics unchanged: the
  touch pose draws no key line and leaves the chips as tap targets.

## Expected

Every chip on the fixture picker's league row is reachable by keyboard: digits
`1`–`9` keep chips one to nine and `Shift+1`–`Shift+9` reach chips ten to
eighteen. The footer names exactly the keys that work, nothing a player already
knows moves, and the touch pose does not change.

## Proof

### Keys through the real input path

Printed by the capture run at both desktop sizes (`FINAL` is a second `⇧1`):

```text
LEGEND 1  ALL · 2  PREMIER LEAGUE · 3  CHAMPIONSHIP · 4  LEAGUE ONE ·
       5  LEAGUE TWO · 6  NATIONAL LEAGUE · 7  LA LIGA · 8  BUNDESLIGA ·
       9  2. BUNDESLIGA · ⇧1  SERIE A · ⇧2  SERIE B · ⇧3  LA LIGA 2
KEY shift=false code=57 -> filter=BL2  clubs=18
KEY shift=true  code=49 -> filter=SA   clubs=20
KEY shift=true  code=50 -> filter=SB   clubs=20
KEY shift=true  code=51 -> filter=LL2  clubs=22
KEY shift=false code=49 -> filter=     clubs=234
FINAL filter=SA clubs=20
```

The three chips that were mouse-only before — `SERIE A`, `SERIE B`, `LA LIGA 2`
— now answer `⇧1`, `⇧2`, `⇧3`, and a bare `1` still selects `ALL`.

### One line at both desktop sizes

The footer is measured on the font it paints with (Barlow Condensed SemiBold,
10 pt):

| Window | Design row | Footer text | Fits |
|--------|-----------|-------------|------|
| 2560×1440 | 1000 px | 809 px | yes |
| 1600×900 | 1280 px | 809 px | yes |
| 1280×720 | 1280 px | 809 px | yes |

The line grew by 68 px over the old numbered form (741 px) because `⇧` is a
wider glyph than a digit — the issue's "same character count" note holds for
characters but not for width. `⇧` resolves through the same font fallback the
footer's `← →` already use.

### Screenshots

![the picker at 1600x900, footer naming every key](images/issue-717-picker-1600.png)

![the footer at 2560x1440, cropped](images/issue-717-footer-2560.png)

![SERIE A selected with Shift+1 on the 2560x1440 sheet](images/issue-717-picker-serie-a-2560.png)

![the league hub at 1600x900, unchanged by this fix](images/issue-717-hub-1600.png)

## Notes

- `LeagueChrome.picker_league_specs` is the one list of keyed chips; the footer
  text and `league_key_row` both read it, which is what stops the legend and
  the handler drifting apart again (the defect #279 closed for five chips).
- A row past eighteen chips keeps the extra chips click-only and unnamed, which
  `test_chips_past_the_last_key_are_click_only` pins.
- `SheetPointer.key_press` hands `shift_pressed` only to sheets whose `key`
  takes the modifier, so the encyclopedia and league sheets are untouched.
- Wiki follow-up done: [UX — Match screen](ux/match-screen), section **The
  fixture picker**. No Design Record (the issue rules it out); formal
  verification N/A — footer chrome, no simulation rule or invariant.
