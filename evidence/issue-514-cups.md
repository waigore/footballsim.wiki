# Evidence — issue #514 (domestic cups list slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: league-sheet slice; the domestic cups list on Controls (merged #750)
- PRs: https://github.com/waigore/footballsim/pull/750 (merged)
- Platform(s) exercised: 1600x900 window and a 913x411 phone window

## Expected

From #514 and the owner's landing order (… → overlay cards → **league sheets**,
screen by screen): the DOMESTIC CUPS list leaves the paint path. Every cup card
becomes a Control — name, long name, stage pill, the next-date / field-size
line, the hint and the gold REVEAL DRAW chip — laid out from the same geometry
`LeagueCupsSheet.cups_layout` already computes, so hit-testing and the reveal
chip keep their rects. A save with no cups keeps its note. Desktop and phone
both stay readable.

## Proof

### New widgets

`ui/components/cup_card.gd` — one cup card: Theme panel with a 7-unit corner,
a left accent stripe (gold when the draw is ready, panel-light when settled),
the cup name, its long name, the stage pill, the status line and the hint.

`ui/components/cup_list.gd` — pools the cards and the REVEAL DRAW chips,
settles them onto the layout items, hides what the save no longer carries and
shows the no-cups note when the list is empty.

### Wiring

`LeagueBody` already carried a scrolled content layer for the hub and the podium
(#748). `LeagueScreenPages` settles the cups list into it the same way it settles
`PlanRowStrip`, and leaves the painter empty when a sheet has no body paint left.
The cups sheet keeps `cups_layout`, `caption`, `card_lines` and its header chrome;
`draw_cups_body` and `_paint_card` are gone.

Canvas points: the cups sheet goes **1 → 0**. With the podium slice (#748) already
on `main`, the branch head reads **207 total, 36 outside the allowlist in 17 files**.

### Before / after (1600x900)

| state | before (canvas paint) | after (Control tree) |
|-------|----------------------|----------------------|
| draws pending | ![](images/issue514-cups-before-1600.png) | ![](images/issue514-cups-1600.png) |
| cups settled | ![](images/issue514-cups-settled-before-1600.png) | ![](images/issue514-cups-settled-1600.png) |

### Phone frame (913x411)

![](images/issue514-cups-phone-913.png)

### Logs

```text
$ gd-tools test --timeout 240 tests/test_ui_cups.gd
[OK] All 6 test(s) passed.

$ python3 tools/lint_ui.py
canvas points: 211 (outside allowlist: 40; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

## Notes

- The cards land on their layout rects, so `button_rects()` / `hit()` keep
  driving the REVEAL DRAW chip, BACK and CONTINUE without a Control in the
  input path.
- The wipe between the two "before" and "after" frames is a 1:1 comparison at
  the same viewport: text, stripes, pills and chips sit on the same pixels.
- The league-sheet family still paints in 17 files (36 points): marks, blocks,
  chrome, body, the table/calendar/report/podium screens, Europe, cups rounds,
  bracket, transfers, deal, war and news.
