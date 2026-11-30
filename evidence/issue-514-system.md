# Evidence — issue #514 (system sheet slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: league-sheet slice; the System sheet on Controls
- PRs: https://github.com/waigore/footballsim/pull/796
- Platform(s) exercised: 1600x900 window and a 913x411 phone window

## Expected

From #514 and the owner's landing order (… → league hub sheets → encyclopedia,
the league-sheet family last): the SYSTEM sheet leaves the paint path. The six
action rows with their hint lines, the SAVE AS field with its caption and caret,
and the SAVE / CANCEL doors become Controls laid out from the same geometry
`LeagueSystemSheet.layout` already computes, so hit-testing, the ADVANCE row and
the field-focus path keep their rects. Desktop and phone both stay readable.

## Proof

### New widget

`scripts/ui/system_board.gd` — `SystemBoard` pools one Control per kind and
settles them onto the layout items:

- action rows (the label in readable gold-free white and its hint in dim ink on
  a panel ground),
- the SAVE NAME field (gold edge, typed value, the caption above it and the
  caret that only shows while the field holds focus),
- doors (gold primary SAVE, panel-light secondary CANCEL).

It hides what the board no longer carries and skips pinned items, so the BACK
door stays with the pinned bar and a naming-free sheet leaves no stale field.

### Wiring

`LeagueSystemSheet` exposes the board as its pose's content layer through a new
`system_layer` hook, settles it inside `layout`, keeps its header chrome and its
status/error line, and loses `draw_body`. `LeagueView.sheets()` carries the new
layer name for the System pose, so `LeagueScreenPages` attaches the board to the
body's content layer the way the stats, table, calendar and Europe sheets do.

A narrow `system_ui` impact domain (the board suite plus the four suites that
mount or click through the sheet) keeps a system edit inside the tier-1 budget
instead of the league catch-all.

Canvas points stay at **191 total (20 outside the allowlist)**: the sheet already
scored 0 because it painted through the shared `UiChrome` helpers, so this slice
moves pixels onto Controls rather than points.

### Screenshots

The hub the System sheet opens from (its CONTINUE door is the screen's primary
action, as the UX rubric asks):

![the league hub, 1600x900](images/issue-514-system-hub-desktop.png)

![the System sheet on Controls at 1600x900](images/issue-514-system-desktop.png)

![the SAVE AS field with its suggested name, 1600x900](images/issue-514-system-save-as-desktop.png)

![the same sheet at a 913x411 phone window](images/issue-514-system-phone.png)

### Logs

```text
system doors=sys:quick, sys:save, sys:load, sys:menu, sys:quit, sys:advance, back
SAVE AS name=System Evidence copy
QUICK status=SAVED 00:49:09
SHOT issue109_hub_system_door (1600, 900)
SHOT issue109_system (1600, 900)
SHOT issue109_save_as (1600, 900)
SHOT issue109_system_phone (1600, 900)
SHOT issue109_save_as_phone (1600, 900)
SHOT issue109_quick_saved (1600, 900)
SHOT issue109_load_from_season (1600, 900)
EXIT season=system-evidence-3
```

```text
All 589 in-scope .gd files are comment-free.
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
canvas points: 191 (outside allowlist: 20; fixed ceiling 180)
test_ui_system_board 8/8, test_league_system, test_league_text_fields,
test_league_nav_stack, test_league_ui, test_impact_map, test_league_sheets green
impacted selection: 23 suites, 347 tests, 83 s
```

## Notes

Shot with `tools/league_system_shots.gd` after three generated matchdays, at the
desktop size, the SAVE AS field with its suggested name, and the same sheet
forced to the 913x411 phone overlay. Hit-testing still reads the layout rects, so
the System rows, the ADVANCE door and BACK answer exactly as before; the board
suite pins every pool's node geometry against its layout rect at both window
sizes and checks the caret's focus rule.

Remaining on #514 after this slice: the report, start/wizard and load sheets, the
Europe stage/draw sheets, the shared marks/blocks/chrome helpers, and the pinned
bar.
