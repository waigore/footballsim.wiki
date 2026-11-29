# Evidence — issue #514 (menu slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: third screen converted and merged; issue stays open for the remaining surfaces
- PRs: https://github.com/waigore/footballsim/pull/629 (merged)
- Platform(s) exercised: Linux x64 under Xvfb, 1600x900; phone overlay forced at
  `--ui-scale=2.22` (design space 913x411) and a compact pose at `--ui-scale=1.8`
  (design space ~889x500)

## Expected

From #514 and the owner's landing order (quit confirm → settings → menu →
fixture picker → pre-match chrome → league hub sheets → encyclopedia): the menu
leaves the paint path. The wordmark, tagline, gold rule, door stack and footer
become a Control tree built from Theme styles, sharing one reusable door widget.
Hit-testing reads node geometry instead of a painted layout array. Desktop and
phone both stay playable, and readability does not regress against the current
chrome density.

## Proof

### Reusable widget

`ui/components/menu_door.gd` is a `Button` that reads its style from the Theme
(plain / primary), carries the right-edge key hint and drops it on touch.
`MenuScreen` is now a `Control`: `show_menu`, `hide_menu`, `settle`,
`button_at`, `rect_for` and `set_mouse` replace the painted sheet. The static
layout helpers (`layout`, `title_pose`, `door_ids`, `door_hints`,
`footer_hint`, `door_label`, the still-track math) stay, so the league suites
and the shot tools that click painted rects keep working against the same
geometry without changing.

The shell forwards input the way it already does for the confirm and settings
sheets; the moving backdrop still paints behind the Control tree.

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| main-menu | ![](images/issue-514-menu-desktop-1600.png) |

The wordmark reads "FOOTBALL SIM" with the gold tail, the tagline sits under it
with the gold rule, the gold START SIM door leads the stack with its `ENTER`
hint, and the footer reads `ENTER  START SIM     ESC  QUIT` beside
`MENU MUSIC  70%`.

### Phone + compact poses

At design 913x411 the key hints drop from every door and the footer switches to
`TAP A DOOR TO BEGIN`; at design ~889x500 the footer band is given up so the six
doors keep the 44-unit tap floor above the bottom edge. Both were captured from
the same tree with a pose probe and checked by eye, then the probe was removed.

### Logs

```text
$ gd-tools test tests/test_ui_menu_screen.gd
12 passed

$ gd-tools test --parallel 4 \
    tests/test_chrome_density.gd tests/test_hud_layout.gd tests/test_hud_toggle.gd \
    tests/test_match_mode.gd tests/test_menu_nav.gd tests/test_prefs.gd \
    tests/test_touch_flow.gd tests/test_ui_chrome_doors.gd \
    tests/test_ui_confirm_sheet.gd tests/test_ui_menu_screen.gd \
    tests/test_ui_settings_screen.gd tests/test_ui_theme.gd tests/test_ux_parity.gd
186 passed, 41.17s

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (93% vs 80% required)

$ python tools/lint_ui.py
canvas points: 284 (outside allowlist: 117; fixed ceiling 180)

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

$ python tools/lint_no_comments.py
All 429 in-scope .gd files are comment-free.
```

## Notes

- Canvas points drop from 285 to 284; `scripts/ui/menu_screen.gd` is 0 canvas
  points. The DR-20261128-37 budget keeps moving down.
- A menu edit no longer drags the heavy league suites into tier 1:
  `test_league_ui`, `test_league_cup_ui` and `test_league_panel_ui` are left
  untouched and still pass (60/60) through the shared static geometry. The
  impacted tier-1 set is 13 suites.
- Tests moved from painted rects to node geometry: `test_menu_nav` and
  `test_chrome_density` now read `MenuScreen.rect_for(id)`.
- `tests/test_ui_menu_screen.gd` is the new suite: tap floor, viewport
  containment, door non-overlap, the title clearing the door column, the primary
  door, the touch pose dropping hints, hover, empty space, the footer caption,
  the volume caption and hide clearing hover.
- Still open on #514: fixture picker, pre-match chrome, league hub sheets and
  encyclopedia.
