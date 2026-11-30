# Evidence — issue #514 (cup rounds and bracket slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: league-sheet slice; the cup rounds list and the bracket on Controls
- PRs: https://github.com/waigore/footballsim/pull/754 (merged)
- Platform(s) exercised: 1600x900 window and a 913x411 phone window

## Expected

The cup rounds list and the cup bracket were the last cup screens painting their
own ties, heads and DRAW pills on the league canvas. Every tie becomes a Control
(the names, the score, the winner ink, PENS / AET, AGG), every round band and
bracket head a Control, and the gold DRAW / REVEAL DRAW door a shared pill —
laid out from the same rects the sheets already return, so the DRAW doors and
the played-tie report doors keep their hit areas.

## Proof

### New widgets

`scripts/ui/cup_tie_card.gd` — one tie: Theme panel whose border is gold when the
tie is played, home and away names (gold for the winner), the two scores, a
`TO PLAY` tag for an open tie, `PENS n–n` / `AET`, and `AGG` on a two-legged tie.

`scripts/ui/cup_tie_list.gd` — pools notes, round bands, bracket heads, tie cards
and chips, and settles them onto the items `cup_layout` / `bracket_layout` return.

`scripts/ui/chip_pill.gd` — the gold pill the cup screens use for DRAW and REVEAL
DRAW; the cups list (#750) now uses it instead of its own copy.

### Wiring

`LeagueCupSheet` loses `draw_cup_body` and `paint_tie`; `LeagueCupBracket` loses
`draw_body` and `_draw_head`. Both poses carry an empty painter and hand their
`strip` to `LeagueScreenPages`, which settles it into `LeagueBody`'s scrolled
layer. `caption`, `round_caption`, `fixture_door` and both layouts are unchanged.

Canvas points: the two cup screens go **2 → 0**; on top of the podium (#748) and
cups list (#750) slices the tree reads **205 total, 34 outside the allowlist in
15 files**. A narrow `cup_ui` impact domain (8 suites) now sits ahead of the
broad league rule, so a cup edit stays inside the tier-1 budget.

### Before / after (1600x900)

| screen | before (canvas paint) | after (Control tree) |
|--------|----------------------|----------------------|
| cup rounds | ![](images/issue514-cup-rounds-before-1600.png) | ![](images/issue514-cup-rounds-1600.png) |
| cup bracket | ![](images/issue514-cup-bracket-before-1600.png) | ![](images/issue514-cup-bracket-1600.png) |

### Logs

```text
$ gd-tools test --timeout 300 tests/test_ui_cups.gd tests/test_ui_cup_rounds.gd
[OK] All 12 test(s) passed.

$ python3 tools/lint_ui.py
canvas points: 205 (outside allowlist: 34; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

## Notes

- Text, heads, bands and ties sit on the same pixels as the painted screens: the
  before/after frames differ only in glyph rasterisation.
- Hit-testing still reads the layout rects, so a played tie's report door and a
  drawn round's DRAW chip are unchanged; nothing in the input path is a Control.
- The league-sheet family still paints in 15 files (34 points): marks, blocks,
  chrome, body, the table, calendar, report, start, system, stats, interest and
  Europe screens, and the pinned bar.
