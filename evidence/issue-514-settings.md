# Evidence — issue #514 (slice 2: settings)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Platform(s) exercised: macOS arm64, 1600x900; phone pose forced at
  `--ui-scale=2.19` (design space 730x411)
- Slice 1 evidence: [issue-514](issue-514)

## Expected

Second screen in the owner's order (quit confirm → settings). The settings
sheet stops painting into the shell's canvas and becomes a Control tree built
from containers, anchors and Theme styles, with its repeated chrome added to
`ui/components/` so later screens can reuse it.

## Proof

### New widgets

| Widget | Role |
|--------|------|
| `ui/components/switch_button.gd` | the ON/OFF door, gold when on |
| `ui/components/segment_button.gd` | one view segment, gold when chosen |
| `ui/components/volume_slider.gd` | track, fill and knob from ColorRects and a Panel |

None of them override `_draw`: the slider is built from `ColorRect`s and a
`Panel`, so the canvas lint keeps its rule. Canvas points fall **294 → 285**.

`scripts/ui/settings_layout.gd` (the rect registry) is deleted.
`SettingsScreen` now owns `button_at`, `rect_for` and `value_at`.

### Why the body lays itself out

A `Container` does not re-sort its children while its `CanvasLayer` parent is
hidden, and the shell is hidden in most tests. Leaning on container sorting gave
stale child sizes there, so the sheet positions its rows by hand and looks the
same whether or not the shell is on screen.

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| settings | ![](images/ui514-controls2-settings-1600.png) |

Every catalogue screen is shown below because the widgets live under `ui/**`, a
shared path for the UX gate.

| screen | image |
|--------|-------|
| main-menu | ![](images/ui514-controls2-main-menu-1600.png) |
| quit-confirm | ![](images/ui514-controls2-quit-confirm-1600.png) |
| fixture-picker | ![](images/ui514-controls2-fixture-picker-1600.png) |
| pre-match | ![](images/ui514-controls2-pre-match-1600.png) |
| league-hub | ![](images/ui514-controls2-league-hub-1600.png) |
| league-table | ![](images/ui514-controls2-league-table-1600.png) |
| league-calendar | ![](images/ui514-controls2-league-calendar-1600.png) |
| encyclopedia | ![](images/ui514-controls2-encyclopedia-1600.png) |
| match-hud | ![](images/ui514-controls2-match-hud-1600.png) |
| match-hud-hidden | ![](images/ui514-controls2-match-hud-hidden-1600.png) |

### Phone pose

At `--ui-scale=2.19` the compact pose drops the dense captions (music caption,
audio hint, 0/100 scale) and keeps the doors at 44 units. The card fits the
730x411 design space.

### Logs

```text
$ gd-tools test tests/test_ui_settings_screen.gd
13 passed

$ gd-tools test --coverage tests/test_menu_nav.gd tests/test_ux_parity.gd \
    tests/test_hud_toggle.gd tests/test_league_sheets.gd ...
220 passed

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (97% vs 80% required)

$ python tools/lint_ui.py
canvas points: 285 (outside allowlist: 118; fixed ceiling 180)

$ python tools/lint_arch.py && python tools/lint_no_comments.py
arch-lint OK; all in-scope .gd files comment-free
```

## Notes

- Tests moved from painted rects to node geometry across five suites
  (`test_menu_nav`, `test_ux_parity`, `test_hud_toggle`, `test_match_mode`,
  `test_league_sheets`) and the two shot tools.
- `tests/test_ui_settings_screen.gd` is the new suite: hit-testing, the tap
  floor, card containment, door non-overlap, the slider's read/refuse rule, the
  switch and segment state, the compact pose and hover.
- Still open on #514: menu, fixture picker, pre-match chrome, league hub sheets
  and encyclopedia.
