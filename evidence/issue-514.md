# Evidence — issue #514

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: confirm + settings + menu converted; issue stays open for the remaining surfaces
- PRs: https://github.com/waigore/footballsim/pull/600 (merged); settings #610 (merged); menu #629 (open)
- Menu slice: [issue-514-menu](issue-514-menu)
- Platform(s) exercised: macOS arm64, 1600x900; phone overlay forced at
  `--ui-scale=2.19` (headless, design space 730x411)

## Expected

From #514 and the owner's landing order: the quit confirm is the first screen
off the paint path. It becomes a Control tree built from containers, anchors and
Theme styles, shared as a reusable widget, and the same widget also carries the
load list's delete question. Hit-testing reads node geometry instead of a manual
rect registry. Desktop and phone both stay playable, and readability does not
regress against the current chrome density.

## Proof

### Reusable widget

`ui/components/confirm_sheet.gd` is the sheet (scrim, centered Theme-styled
panel, gold accent, title/body/hint roles, two 44-unit doors) and
`ui/components/door_button.gd` is the door style adapter. Two screens mount it:
the quit confirm (`scripts/ui/app_shell.gd`) and the load list's delete question
(`scripts/ui/league_delete.gd` via `scripts/ui/league_overlay.gd`).

`scripts/ui/confirm_prompt.gd` (the painted sheet and its `confirm_rect` /
`cancel_rect` registry) is deleted. Canvas points drop from 294 to 292
(`python tools/lint_ui.py`), so the DR-20261128-37 budget keeps moving down.

### Desktop frames (1600x900)

Every catalogue screen is shown because the widget lives under `ui/**`, a shared
path for the UX gate.

| screen | image |
|--------|-------|
| main-menu | ![](images/ui514-controls-main-menu-1600.png) |
| settings | ![](images/ui514-controls-settings-1600.png) |
| quit-confirm | ![](images/ui514-controls-quit-confirm-1600.png) |
| fixture-picker | ![](images/ui514-controls-fixture-picker-1600.png) |
| pre-match | ![](images/ui514-controls-pre-match-1600.png) |
| league-hub | ![](images/ui514-controls-league-hub-1600.png) |
| league-table | ![](images/ui514-controls-league-table-1600.png) |
| league-calendar | ![](images/ui514-controls-league-calendar-1600.png) |
| encyclopedia | ![](images/ui514-controls-encyclopedia-1600.png) |
| match-hud | ![](images/ui514-controls-match-hud-1600.png) |
| match-hud-hidden | ![](images/ui514-controls-match-hud-hidden-1600.png) |

The quit confirm keeps the shipped look: 480x188 sheet centred, gold accent on
the top edge, `QUIT` on the left in danger red, `CANCEL` on the right, and the
`ESC` hint under the doors. The delete question reuses the same sheet with
`DELETE` / `CANCEL`.

### Phone pose

At `--ui-scale=2.19` the design space is 730x411, the doors stay 44 units tall,
the sheet centres, and the hint becomes `TAP CANCEL TO STAY` because a finger
cannot press Escape.

### Logs

```text
$ gd-tools test tests/test_ui_confirm_sheet.gd
13 passed

$ gd-tools test --coverage tests/test_menu_nav.gd tests/test_ux_parity.gd \
    tests/test_league_doors.gd tests/test_league_system.gd tests/test_league_ui.gd ...
838 passed

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (92% vs 80% required)

$ python tools/lint_ui.py
canvas points: 292 (outside allowlist: 125; fixed ceiling 180)

$ python tools/lint_arch.py
arch-lint OK

$ python tools/lint_no_comments.py
All 416 in-scope .gd files are comment-free.
```

## Notes

- This is the first of the per-screen slices the owner sequenced on #514
  (quit confirm → settings → menu → fixture picker → pre-match chrome → league
  hub sheets → encyclopedia). #514 stays open until the remaining surfaces move
  and the HUD/pitch is the only paint.
- Tests moved from painted rects to node geometry: `test_ux_parity` asserts real
  door rects across four viewports, `test_menu_nav` drives a real mouse press
  through hover → click, and the league suites read
  `screen.delete.rect_for("yes"|"no")`.
- `tests/test_ui_confirm_sheet.gd` is the new widget suite (11 → 13 checks:
  hit-testing, tap floor, containment, overlap, scaling, hover, signals, roles).
