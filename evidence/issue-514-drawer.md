# Evidence — issue #514 (league hub nav drawer slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: seventh slice; the hub nav drawer is a Control tree
- PRs: this slice's PR (see the issue comment)
- Platform(s) exercised: macOS arm64, 1600x900 window

## Expected

From #514 and the owner's landing order (… → pre-match chrome → **league hub
sheets** → encyclopedia): the hub's left navigation drawer leaves the paint
path. Its tab, scrim, gold edge, "LEAGUE / NAVIGATION" headings, nine nav rows,
their icons and the footer hint all become Controls laid out from the geometry
`LeaguePanel` already computes. `LeaguePanel` keeps its public contract — the
screen, pages, sheets and every geometry test read the same rects and hit
answers. Desktop and phone both keep their readable density and tap floor.

## Proof

### Control tree

`scripts/ui/league_panel_view.gd` is the drawer as a `Control`. It builds:

- a `Panel` tab with three gold rules and a `NAV` label for the phone pose;
- a full-viewport `ColorRect` scrim whose alpha follows the panel's own slide;
- a `Panel` sheet, a gold `ColorRect` running its full height, the two
  heading `Label`s and the rule `ColorRect`;
- one pooled row per nav item — a `Panel` background, a gold accent bar on the
  active reading, a `TextureRect` icon and a `Label`;
- the "LONG-PRESS A TEAM NAME TO MARK IT" footer.

Every style comes from `UiTheme` (colours, icons via `assets/ui/league/`), so the
new file is automatically clean under the canvas/palette/font lint.

`scripts/ui/league_panel.gd` loses `draw`, `_draw_item`, `_draw_icon`,
`_draw_tab` and its paint cache. `scripts/ui/league_overlay.gd` owns the view
and settles it from its own clock, above the body and under the delete confirm.
Canvas points fall **274 → 266** (outside the allowlist **107 → 99**).

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| league-hub (drawer open) | ![](images/issue-514-drawer-desktop-1600.png) |
| league-hub (mid-slide) | ![](images/issue-514-drawer-sliding-1600.png) |

The drawer settles at its computed 300-unit width, the gold edge runs the full
height, the active row (Today's Fixtures) is tinted and gold-barred, the other
rows read soft, and the hub dims behind the scrim. The mid-slide frame catches
the drawer part-way out with the gold edge tracking the panel rect.

### Logs

```text
$ gd-tools test tests/test_ui_league_drawer.gd
9 passed

$ gd-tools test --coverage --parallel 4 <22 impacted suites>
354 passed

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (99% vs 80% required)

$ python3 tools/lint_ui.py
canvas points: 266 (outside allowlist: 99; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views)

$ python3 tools/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

$ python3 tools/lint_no_comments.py
All 496 in-scope .gd files are comment-free.

$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (511 paths)
```

## Notes

- `tests/test_ui_league_drawer.gd` proves the tab and drawer rects, the gold
  edge, every row's item rect and label, the active tint vs plain rows, icon
  loading, the shrink when a nav item is hidden, and that none of the three
  scripts still owns a `_draw` or `draw_rect`.
- The suite is registered in `market_ui` (where `league_panel*.gd` maps) and
  `league_ui` (where `league_overlay.gd` maps), so a drawer edit re-runs it in
  tier 1 without pulling the 41-suite league catch-all.
- Still open on #514: the rest of the league hub sheets and the encyclopedia.
