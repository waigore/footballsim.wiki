# Evidence — issue #514 · league table slice

- Issue: https://github.com/waigore/footballsim/issues/514
- PR: https://github.com/waigore/footballsim/pull/778
- Platform(s) exercised: linux x86_64 under Xvfb, desktop sheet 1600x900

## Expected

From #514 and the owner's landing order: the league table leaves the paint path.
Every place number, club name, numeric column, FORM pip, group caption and
sortable header becomes a pooled Control, the table pose mounts the board as its
content layer, and the layout/hit-test API the shot tools and geometry suites
read stays the same. Readability must not regress against the dense 22-unit
desktop pitch, and only the HUD and pitch keep custom paint.

## Proof

### Control tree

- `scripts/ui/table_row.gd` — one row: the zone band, place, fitted club name,
  every numeric column and the FORM pips (or the empty dash).
- `scripts/ui/table_board.gd` — pools rows, header cells, group captions and the
  league chips behind the unchanged layout items, and republishes the club name
  zones the long-press menu reads.
- `LeagueTableView` owns a `TableBoard` and settles it inside `layout`;
  `LeagueBook.table_layer()` mounts it as the pose layer and republishes the name
  zones. `LeagueTablePaint` is deleted, `LeagueTableHead.draw` loses its rule
  path, and the dead side-table and plan-row painters go with it.

Canvas points 195 → 192 outside-allowlist 24 → 21 (`python3 tools/lint_ui.py`).

### Desktop frames (1600x900)

| screen | image |
|--------|-------|
| league-hub | ![](images/ui514-table-hub-1600.png) |
| league-table (full) | ![](images/ui514-table-full-1600.png) |
| league-table (compact) | ![](images/ui514-table-compact-1600.png) |
| league-calendar | ![](images/ui514-table-calendar-1600.png) |
| encyclopedia | ![](images/ui514-table-encyclopedia-1600.png) |

The full table keeps its dense reading: the 22-unit rows, the zone bands, the
gold sorted header (GF in this frame) with its rule, and every overall, home and
away column. The compact reading shows `#`, club and the whole overall record.
The hub, calendar and encyclopedia frames are unchanged surfaces the table
widgets sit beside, captured because their shared modules moved.

### Logs

```text
$ gd-tools test tests/test_ui_table_board.gd
12 passed

$ gd-tools test tests/test_league_table_chrome.gd tests/test_league_table_order.gd \
    tests/test_league_touch_targets.gd tests/test_form_guide.gd \
    tests/test_league_interest.gd tests/test_league_sheets.gd
201 passed

$ gd-tools test (tier-1 selection: cups, drawers, plan rows, result lines,
    parity, europe, nav stack, text fields, doors, panel, league UI)
142 passed

$ gd-tools coverage diff --patch --base main --patch-fail-under 80
Patch coverage gate: PASS (84% vs 80% required)

$ python3 tools/lint_ui.py
canvas points: 192 (outside allowlist: 21; fixed ceiling 180)

$ python3 tools/lint_arch.py
arch-lint OK

$ python3 tools/lint_no_comments.py
All 577 in-scope .gd files are comment-free.
```

## Notes

- This is the last per-screen slice in the owner's sequence that the remaining
  painted family still holds open. #514 stays `todo` until the rest of the league
  sheets (calendar, report, start/system, interest, Europe stage/draw, pinned
  bar, shared marks/blocks/chrome) move and only the HUD and pitch paint.
- The table's Control tree rides a narrow `table_ui` impact domain so a table
  edit stays inside the tier-1 budget instead of the 43-suite league catch-all.
