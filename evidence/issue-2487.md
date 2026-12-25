# Evidence — issue #2487

- Issue: https://github.com/waigore/footballsim/issues/2487
- PRs: https://github.com/waigore/footballsim/pull/2518 (merged)
- Platform(s) exercised: desktop 1600×900 (live Godot/xvfb captures and `--audit-geometry` at 1x and 2x retina); headless UI playtest on desktop 1600×900 and phones 913×411 and 411×914; Godot 4.7.2; gd-tools headless suites.

## Expected

Every scrolling non-match page body adds exactly 24 design units of trailing air on an axis only when its true raw content extent overflows that axis. Fitting and exact-fit axes add nothing and do not scroll. The shared rule lives in `ChromeRhythm.SCROLL_END_PAD` / `ChromeRhythm.scroll_extent`; league sheets (vertical + sideways), the season podium, the desktop cup bracket extent, the encyclopedia (desktop + compact phone, recomputed on resize), Custom clubs / Custom competitions lists and the Custom club / Custom competition editor forms all apply it; `MORE BELOW` hides and the wiki scrollbar thumb reaches the padded end; local trailing gaps and forks are gone. CI enforces the closed world and live geometry within existing jobs. The Design Record, Design Changelog and wiki Scroll contract match.

## Proof

| Acceptance item | Proof |
|------------------|-------|
| Design Record page + Design Records index + Design Changelog | [DR-20261224-07](../dr-20261224-07), [Design Records](../design-records), [Design Changelog](../design-changelog) |
| Wiki follow-up updated | [UX](../ux) § Scroll contract, [UX — League dashboard](../ux/league-dashboard), [UX — League season](../ux/league-season), [Custom clubs](../custom-clubs), [UX — Visual rubrics](../ux-visual-rubrics) |
| Player-visible desktop/mobile check: overflowing bodies leave exactly 24 units; fitting and exact-fit bodies do not scroll | Live desktop captures below; `GEOMETRY_AUDIT OK screens=8 findings=0` at 1x and 2x retina; headless UI playtest across desktop, phone landscape and phone portrait (descendants body checks, max-scroll clearance 24 and `MORE BELOW` hidden); regression tests below |
| UI matches UX layouts on the issue | Eight live desktop captures below; phone viewports exercised by the headless UI playtest and by `tests/test_ui_wiki_body.gd`, `tests/test_ui_body_board.gd` and the custom list/form tests |
| Code / tests: shared constant + helper; LeagueBody vertical/horizontal; podium extent/top pad; cup bracket extent; wiki raw height + dynamic resize; custom lists; custom forms | `scripts/ui/chrome_rhythm.gd` (`SCROLL_END_PAD`, `scroll_extent`), `scripts/ui/league_body.gd`, `scripts/ui/league_podium_body.gd`, `scripts/ui/league_podium_sheet.gd`, `scripts/ui/league_cup_bracket.gd`, `scripts/ui/wiki_body_layout.gd`, `scripts/ui/wiki_body.gd`, `scripts/ui/wiki_screen_sync.gd`, `scripts/ui/custom_clubs_screen.gd`, `scripts/ui/custom_club_form.gd`; tests (a)–(e): `tests/test_ui_body_board.gd`, `tests/test_ui_podium_body.gd`, `tests/test_ui_cups.gd`, `tests/test_ui_wiki_body.gd`, `tests/test_ui_custom_clubs.gd`, `tests/test_ui_custom_competitions.gd`, `tests/test_ui_custom_club_wizard.gd` |
| CI enforcement: closed-world lint + self-test in `static-lints`; `UiRobotAudit.check_scroll_end_gap` wired into geometry audit and UI playtest | `data/scroll_surfaces.json`, `tools/lint/lint_scroll_pad.py`, `.github/workflows/ci.yml`; `tools/e2e/ui_robot/audit.gd`, `tools/e2e/ui_robot/route.gd`, `tools/shots/scenarios/match.gd`; `tests/test_ui_playtest_robot.gd` (11 tests) |

### Logs

```text
$ python3 tools/lint/lint_scroll_pad.py --self-test
self-test: registered=clean unregistered=caught exempt=clean local-pad=caught hardcoded=caught

$ python3 tools/lint/lint_scroll_pad.py
scroll-pad: 4 page bodies, 3 exemptions clean

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 24 files (max 64), 814 churn (max 2880), 34 suites (max 80)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/lint/lint_arch.py --base-ref origin/main --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views)

$ python3 tools/lint/lint_no_comments.py
All 1355 in-scope .gd files are comment-free.

$ gd-tools test --timeout 450 tests/test_league_sheets.gd
128 passed, 0 failed.

$ gd-tools test --timeout 300 tests/test_wiki_screen.gd
34 passed, 0 failed.

$ gd-tools test --timeout 450 tests/test_league_ui_table.gd
14 passed, 0 failed.

$ gd-tools test --timeout 450 tests/test_league_cup_ui.gd
12 passed, 0 failed.

$ gd-tools test --timeout 420 tests/test_league_europe_ui.gd tests/test_market_ui.gd
52 passed, 0 failed.

$ gd-tools test --timeout 420 tests/test_ui_wiki_row.gd tests/test_wiki_development.gd
23 passed, 0 failed.

$ gd-tools test --timeout 240 tests/test_ui_playtest_robot.gd
11 passed, 0 failed.

$ gd-tools test --timeout 300 tests/test_ui_custom_clubs.gd
11 passed, 0 failed.

$ gd-tools test --timeout 300 tests/test_ui_custom_competitions.gd
12 passed, 0 failed.

$ xvfb-run -a --server-args="-screen 0 1920x1080x24" godot --path . --resolution 1600x900     --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots     --screens=custom-club-editor,custom-competition-editor,custom-clubs,custom-competitions,league-hub,league-cups,league-podium,encyclopedia --audit-geometry
GEOMETRY_AUDIT OK screens=8 findings=0

$ godot --headless --path . --script res://tools/e2e/ui_playtest.gd
UI_ROBOT viewport=phone_landscape seed=1401 visited=31 findings=0 wall=499.7s
exit 0 (desktop 1600x900 seed 1400, phone landscape 913x411 seed 1401, phone portrait 411x914 seed 1402; the new scroll-end-gap checks reported no findings)
```

### Screenshots

Desktop 1600×900 live captures (the Eight affected catalogue screens; each also SHA-256 matches the CI live capture):

![Custom club editor](images/issue-2487-custom-club-editor.png)

![Custom competition editor](images/issue-2487-custom-competition-editor.png)

![Custom clubs](images/issue-2487-custom-clubs.png)

![Custom competitions](images/issue-2487-custom-competitions.png)

![League hub](images/issue-2487-league-hub.png)

![League cups](images/issue-2487-league-cups.png)

![League podium](images/issue-2487-league-podium.png)

![Encyclopedia](images/issue-2487-encyclopedia.png)

## Notes

Formal verification is N/A per the issue (pure UI layout and scroll-extent geometry; no simulation state, rules or invariant changed). The accepted design was implemented from issue #2487. The eight desktop captures come from the real `scenes/main.tscn` via the UX catalogue pose with `--audit-geometry`; the same capture pass checked every real scrolling body on those screens at 1x and 2x retina with no findings. Phone behavior is exercised by the headless UI playtest and the regression suites. The evidence images are stored under `evidence/images/issue-2487-<screen-id>.png`.
