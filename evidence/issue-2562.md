# Evidence — issue #2562

- Issue: https://github.com/waigore/footballsim/issues/2562
- PRs: https://github.com/waigore/footballsim/pull/2591
- Platform(s) exercised: headless Godot UI suite across desktop (1600×900), touch (913×411), high-DPI density 2.0, and touch + high-DPI; live Godot 1600×900 desktop catalogue captures with the geometry audit.

## Expected

Every single-line label, text input value, placeholder, caret, chip, row label, and empty-state note on non-match chrome is vertically centered inside its own band across desktop, touch, and scaled display sizes, with no top-bias and no vertical clipping. Specifically:

1. **Global search bar:** the placeholder, typed query, and caret are centered on the bar midpoint at desktop (`30` units), touch (`44` units), and scaled densities; the caret height follows the active query font size and stays inside the bar inset; the magnifier, accent stripe, clear `×`, and touch collapse button share that midpoint.
2. **Global search dropdown rows:** result names and right-aligned captions span the full row height (`34` desktop / `44` touch), use the active readable font size, and match the type tag and filter chips.
3. **Global search empty state:** the `No matches` note spans its `34`-unit band in panel-local coordinates, is vertically centered, and the top divider is panel-local too.
4. **Other text inputs:** the Transfer market input field and New League save-name field center their text via the shared rhythm helper and display-density font sizing.
5. **Remaining non-match rows, chips, and cells:** Cup draw pot chips and tie rows, Europe draw rows, Europe league-phase table rows and header, Teams of Interest result/shortlist rows and `ADD +` / `REMOVE` doors, Transfer market fallback outcome body, calendar day numbers and day headings, and hub plan-row suggest chips use `ChromeRhythm.row_baseline` or full-height vertical centering.

The issue also requires Design Record pages, Design Records index and Design Changelog updates, and the two wiki follow-up pages.

## Proof

### New regression suite

`tests/test_non_match_chrome_centering.gd` has 11 tests and runs every surface under four profiles: desktop (`1600×900`, density 1.0), touch (`913×411`, 44-unit bands), high-DPI (density 2.0), and touch + high-DPI. It checks the real controls for:

- Search placeholder, query, caret height, caret midpoint, accent stripe, magnifier, clear door, and collapse button.
- Search row name/caption full-row alignment and font sizing.
- Search empty-state note and divider panel-local geometry.
- Market field, market fallback outcome body, and New League save-name field baselines and font sizes.
- Cup draw pot chips, pot placeholder, pair rows, notes, Europe draw rows and notes.
- Europe league-phase table rows, header, and every column font.
- Teams of Interest result rows, player result rows, shortlist rows, player status, `ADD +`, and `REMOVE` doors.
- Calendar day numbers, calendar marks, and calendar day headings.
- Hub plan-row suggest chips with and without an explicit text size.

```text
$ gd-tools test --parallel 4 --timeout 240 tests/test_friendlies_ui.gd tests/test_league_sheets.gd tests/test_league_surface.gd tests/test_league_surface_search.gd tests/test_matchday_storylines_ui.gd tests/test_non_match_chrome_centering.gd tests/test_ui_calendar_board.gd tests/test_ui_plan_rows.gd tests/test_ui_start_board.gd tests/test_wiki_screen.gd
┌─────────┬────────┬────────┬─────────┬──────────┐
│ Total   │ Passed │ Failed │ Skipped │ Duration │
├─────────┼────────┼────────┼─────────┼──────────┤
│   385   │    385 │      0 │       0 │  49.81s  │
└─────────┴────────┴────────┴─────────┴──────────┘
[OK] All 385 test(s) passed.
```

Patch coverage from the same change set:

```text
Patch coverage gate: PASS (100% vs 80% required)
TOTAL  Changed 87 | Covered 87 | Uncovered 0 | Coverage 87/87 (100%)
```

Geometry audit on the affected desktop catalogue screens:

```text
$ godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=league-calendar,league-hub,new-league,league-transfers,league-interest,league-europe,league-cups,league-player-interest --audit-geometry
GEOMETRY_AUDIT OK screens=8 findings=0
```

Rubric and lint checks:

```text
$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK
$ python3 tools/lint/lint_no_comments.py
All 1368 in-scope .gd files are comment-free.
$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 15 files (max 64), 782 churn (max 2880), 10 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

### Live screenshots

Global search bar and hub plan rows:

![Global search bar on League hub](images/issue2562-league-hub.png)

Global search in the encyclopedia:

![Global search in the encyclopedia](images/issue2562-encyclopedia.png)

New League save-name field:

![New League save-name field](images/issue2562-new-league.png)

Load League reference field:

![Load League field](images/issue2562-load-league.png)

Transfer market field and outcome chrome:

![Transfer market chrome](images/issue2562-league-transfers.png)

Teams of Interest search and shortlist rows:

![Teams of Interest rows](images/issue2562-league-interest.png)

Europe table and draw board:

![Europe board](images/issue2562-league-europe.png)

Cup draw board:

![Cup draw board](images/issue2562-league-cups.png)

Calendar day numbers and day headings:

![League calendar](images/issue2562-league-calendar.png)

## Notes

- Wiki follow-up done: [UX](ux) (§Global search and Visual QA), [UX — Visual rubrics](ux-visual-rubrics) (`spacing`), [DR-20261225-12](dr-20261225-12), [Design Records](design-records), and [Design Changelog](design-changelog). The in-repo rubric mirror `tools/ux_vlm/rubrics.yaml` and `tools/ux_vlm/test_catalogue.py` pin the same wording.
- Formal verification: N/A — pure UI/chrome alignment with no simulation rule or invariant.
- Calendar day numbers stay in their top band above the mark line (centered with `ChromeRhythm.row_baseline` on that band), so they never overlap the cup/league marks in a day cell; day headings use the full heading band.

### PR #2591 live captures (all affected catalogue screens)

The shared search overlay sits under `ui/`, so the PR gate captures every catalogue screen. Each link below is the live CI capture for this PR:

- [main-menu](images/ux-pr2591-main-menu.png)
- [settings](images/ux-pr2591-settings.png)
- [custom-clubs](images/ux-pr2591-custom-clubs.png)
- [custom-competitions](images/ux-pr2591-custom-competitions.png)
- [custom-club-editor](images/ux-pr2591-custom-club-editor.png)
- [custom-competition-editor](images/ux-pr2591-custom-competition-editor.png)
- [fixture-picker](images/ux-pr2591-fixture-picker.png)
- [pre-match](images/ux-pr2591-pre-match.png)
- [match-hud](images/ux-pr2591-match-hud.png)
- [match-hud-hidden](images/ux-pr2591-match-hud-hidden.png)
- [league-hub](images/ux-pr2591-league-hub.png)
- [new-league](images/ux-pr2591-new-league.png)
- [league-placement](images/ux-pr2591-league-placement.png)
- [league-setup](images/ux-pr2591-league-setup.png)
- [load-league](images/ux-pr2591-load-league.png)
- [match-report](images/ux-pr2591-match-report.png)
- [league-podium](images/ux-pr2591-league-podium.png)
- [league-system](images/ux-pr2591-league-system.png)
- [league-stats](images/ux-pr2591-league-stats.png)
- [league-interest](images/ux-pr2591-league-interest.png)
- [league-interest-news](images/ux-pr2591-league-interest-news.png)
- [league-player-interest](images/ux-pr2591-league-player-interest.png)
- [league-europe](images/ux-pr2591-league-europe.png)
- [league-conmebol](images/ux-pr2591-league-conmebol.png)
- [league-afc](images/ux-pr2591-league-afc.png)
- [league-afc-stage](images/ux-pr2591-league-afc-stage.png)
- [league-cups](images/ux-pr2591-league-cups.png)
- [league-transfers](images/ux-pr2591-league-transfers.png)
- [league-jobs](images/ux-pr2591-league-jobs.png)
- [league-jobs-pick](images/ux-pr2591-league-jobs-pick.png)
- [league-pulse](images/ux-pr2591-league-pulse.png)
- [league-news](images/ux-pr2591-league-news.png)
- [league-rules](images/ux-pr2591-league-rules.png)
- [league-table](images/ux-pr2591-league-table.png)
- [league-calendar](images/ux-pr2591-league-calendar.png)
- [encyclopedia](images/ux-pr2591-encyclopedia.png)
- [quit-confirm](images/ux-pr2591-quit-confirm.png)
