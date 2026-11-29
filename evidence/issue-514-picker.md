# Evidence — issue #514 (fixture picker slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: fourth screen converted and merged; issue stays open for the remaining surfaces
- PRs: https://github.com/waigore/footballsim/pull/652 (merged)
- Platform(s) exercised: Linux x64 under Xvfb, 1600x900; phone pose forced at
  `--ui-scale=2.0` (design space 800x450) and checked by eye

## Expected

From #514 and the owner's landing order (quit confirm → settings → menu →
**fixture picker** → pre-match chrome → league hub sheets → encyclopedia): the
fixture picker leaves the paint path. The wordmark, league chips, club cards,
arrows, winner segments and doors become a Control tree built from Theme
styles, sharing reusable door and card widgets. Hit-testing reads node geometry
instead of a painted button array. Desktop and phone both stay playable, and
readability does not regress.

## Proof

### Reusable widgets

`ui/components/picker_door.gd` is a door that reads its style from the Theme
(plain / primary / selected) and raises its key hint over the label.
`ui/components/picker_card.gd` is a club card: accent stripe, abbr / name /
nickname / formation band, "VIEW CLUB" cue and the gold follow ink.
`scripts/ui/picker_view.gd` lays out the whole surface; `scripts/ui/team_select.gd`
stays the thin controller and keeps its public contract — `buttons`, `mouse`,
`button_at`, `click(id)`, `winner_mode`, `setup`, `set_league`, `cycle`,
`randomize_fixture`, `confirm`, `key`, `back_rect`, static `clubs_line` — so
every suite and shot tool that drives the picker works unchanged.
`scripts/ui/team_select_paint.gd` is deleted.

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| fixture-picker | ![](images/issue-514-picker-desktop-1600.png) |

The wordmark sits top-centre with the gold rule, the competition chips run
across the header with ALL selected, the two club cards show MUN / MCI with
their formation and manager, the arrows flank each card, the ALLOW DRAW /
EXTRA TIME & PENS segments sit under the cards, and KICK OFF (gold, ENTER hint)
beside RANDOM (TAB hint) close the column. MENU and LEAGUE sit in the corners.

### Phone pose

At design ~800x450 the cards narrow; each line of the card is placed by
baseline (the paint path did the same), so the abbr stays clear of the club
name. Key hints drop from the doors and the footer switches to the touch hints.

### Logs

```text
$ gd-tools test tests/test_ui_picker.gd
11 passed

$ gd-tools test --coverage --parallel 4 \
    tests/test_interest_long_press.gd tests/test_league_sheets.gd \
    tests/test_multi_ui.gd tests/test_pre_match.gd tests/test_touch_flow.gd \
    tests/test_ui_chrome_doors.gd tests/test_ui_picker.gd tests/test_ui_theme.gd \
    tests/test_wiki_entry.gd tests/test_wiki_render.gd
219 passed, 203.10s

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (96% vs 80% required)

$ python tools/lint_ui.py
canvas points: 277 (outside allowlist: 110; fixed ceiling 180)

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

$ python tools/lint_no_comments.py
All 436 in-scope .gd files are comment-free.
```

## Notes

- Canvas points drop from 284 to 277: the picker paint module (170 lines of
  `draw_*`) is gone.
- The picker moves to its own narrow `picker` impact domain (nine suites that
  mount or drive it, plus the new widget suite) instead of the 15-suite
  `league_ui` domain. A picker edit now runs in ~2m10s rather than 7m26s, which
  is what let this slice stay inside the tier-1 5-min budget.
- Tests moved from painted rects to node geometry: `test_ui_chrome_doors`,
  `test_touch_flow`, `test_wiki_render`, `test_wiki_entry` read
  `view.hit`/`view.rect_for` through the same `buttons` array.
- `tests/test_ui_picker.gd` is the new widget suite: every door present and
  hittable on four viewports, the tap floor for phone chips and winner
  segments, chrome-door containment, the arrow cycle, the winner choice, the
  league chip filter, empty space and hover.
- Still open on #514: pre-match chrome, league hub sheets and encyclopedia.
