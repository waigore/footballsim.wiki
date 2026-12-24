# Evidence — issue #2418

- Issue: https://github.com/waigore/footballsim/issues/2418 — Main Menu door and Custom Competitions list screen (container #2414).
- PR (merged, squash `7a9f6162`): [#2451](https://github.com/waigore/footballsim/pull/2451) — `CUSTOM COMPETITIONS` menu door (`K`), list screen, save-aware delete and the `custom_competitions` save-meta read.
- Rules: [Custom competitions](Custom-Competitions).
- Platform(s) exercised: Godot 4.7 desktop capture at 1600×900 and phone portrait capture at 411×914 (touch, real phone density), plus headless tests at 1600×900, 913×411, 411×914 and 400×820.

## Expected

The Main Menu shows `CUSTOM COMPETITIONS` directly below `CUSTOM CLUBS`, and
`K` opens it. Saved competitions appear as cards with an accent badge, name,
code and a short summary of kind, nation and pyramid link. Broken files sit in
their own `UNREADABLE FILES` block and can be deleted. Deleting a competition
asks first and names up to three saves that use it. Every door is at least
44 px tall and stays inside phone screens.

## Screenshots

| View | Desktop 1600×900 | Phone 411×914 |
|------|------------------|---------------|
| Main Menu | ![desktop menu](images/issue-2418-desktop-main-menu.png) | ![phone menu](images/issue-2418-phone-main-menu.png) |
| Custom Competitions | ![desktop list](images/issue-2418-desktop-custom-competitions.png) | ![phone list](images/issue-2418-phone-custom-competitions.png) |
| Delete confirm | — | ![phone delete](images/issue-2418-phone-delete-confirm.png) |

The league card reads `LEAGUE · ENG Tier 6 → NL · 6 clubs · 10 MD` (the shipped
example, attached below the National League). The cup card reads
`CUP · ENG · 8 clubs · 3 rounds`.

## Proof

| Check | Result |
|-------|--------|
| `tests/test_ui_custom_competitions.gd` | menu door and `K`/Esc, empty state, builder hook, card summaries (attach below, replace tier, cup, supercup, dangling link), duplicate, delete naming 3 saves "and 2 more" from planted `custom_competitions` save meta, unreadable files, 44 px phone doors, wheel/drag/key scroll |
| Local run, 4 suites (`test_ui_custom_competitions`, `test_ui_custom_clubs`, `test_menu_nav`, `test_ui_menu_screen`) | **96 tests passed**; patch coverage **95%** (gate 80%) |
| Static lints, `select_impacted_tests --check-complete`, `lint_pr_size --estimate` | green |
| CI on PR #2451 | `static-lints`, `constraints-lint`, `tests` (both shards), `build`, `e2e-smoke`, `ai-bench-report`, `ux-vlm` all green |

## Notes

- The competition builder is #2419. Until it lands, `NEW` explains that and
  offers to add a blank 8-club league; `EDIT` is hidden. The builder plugs in by
  setting `CustomCompetitionsFlow.editor` (`open_new()`, `open_edit(id)`).
- Saves only start writing the `custom_competitions` key in #2417; the reader
  and delete warning are ready for it.
