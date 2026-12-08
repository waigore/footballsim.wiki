# Evidence — issue #1312

- Issue: https://github.com/waigore/footballsim/issues/1312
- PRs: https://github.com/waigore/footballsim/pull/1355 (the full inventory),
  https://github.com/waigore/footballsim/pull/1330 (merged as `aafc8472`, the helper and the market boards)
- Parent: #1309 · Siblings: #1310 (the sheet), #1311 (overflow + confirms), #1313 (the CI lint)
- Platform(s) exercised: CI `ux-vlm` captures on the Linux renderer at 1600×900 for every
  catalogue screen, plus a phone pose of the league table at 913×411 with `ui_scale` 2.

## Expected

Every listing surface in `data/entity_surfaces.json` paints clubs through `EntityLabel`:
the country flag (SVG icon set, never emoji — REQ-P1-08) sits immediately left of the
name and the name itself is the club door (`club:<id>`), each player identity is the
player door (`player:<id>`, and a manager name the `manager:<id>` door). Tapping a name
opens that page over the surface; holding a club name still follows the club. The
`pending` list is empty and its budget is zero, so
`tools/lint/lint_entity_doors.py` fails any registered surface that regresses to a bare
name. The two locked exceptions stay: match-HUD abbreviations and market-news prose.

## Proof

### The league table and its side rail, desktop

Every row carries its flag before the club name, the zone tint and the form guide keep
their columns, and the rail repeats the flag on the compact list.

![League table with flags](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-table.png)

### The league table, phone pose

At 913×411 with `ui_scale` 2 the flag sits in the row's lead slot and the stats columns
are untouched; no row clips its name.

![League table on a phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1312-phone-table.png)

### The calendar, the report and the roundup

The calendar's fixture rows carry the door on both clubs, the report header wears the
competition mark and both clubs' flags, and the roundup's cards lead every line with the
club flag.

![Calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-calendar.png)

![Match report](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-match-report.png)

### The jobs hub, the stats sheet and the podium

The jobs hub rows open the job, with the club flag beside the club name; the stats sheet
leads its leaderboard's club line with the flag; the season podium paints the champion,
the European places, the relegated club and each honour with its flag.

![Jobs hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-jobs.png)

![Stats sheet](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-stats.png)

![Season podium](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-podium.png)

### Cups, Europe and CONMEBOL

The cup hub, the rounds and the painted bracket carry the flag and the door; the UEFA
draw pots, the pairs and the stage tables do too; CONMEBOL's hub cards repeat it.

![Cups](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-cups.png)

![Europe](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-europe.png)

![CONMEBOL](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-conmebol.png)

### Teams of interest and the fixture picker

The shortlist's result and club rows lead with the flag; the picker's cards do the same
and keep their own `LEAGUE` door.

![Teams of interest](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-league-interest.png)

![Fixture picker](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-fixture-picker.png)

### The pre-match briefing and the encyclopedia

The briefing's club heading and every starting player are doors (the pitch records each
player's circle so a tap on the shirt opens the player page). The team page's header
paints the club flag before the title, and the player page's header carries the club's
flag beside the subtitle.

![Pre-match briefing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-pre-match.png)

![Encyclopedia](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-encyclopedia.png)

### The exceptions, unchanged

The match HUD still prints shirt abbreviations (`MCI`, `ARS`) because they are tokens,
not listings, and market-news headlines stay prose.

![Match HUD](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1355-eb551cd5-match-hud.png)

## Checks

- `python tools/lint/lint_entity_doors.py` — `entity-doors: 45 surfaces clean`;
  `--self-test` — `self-test: bad=caught good=clean`.
- `data/entity_surfaces.json` — `pending: []`, `pending_budget: 0`, two locked exceptions.
- `python tools/lint/lint_ui.py` — `ui-lint OK (RUB-P3-06 ... )`.
- `python tools/select_impacted_tests.py --base origin/main` — 29 suites, inside the tier-1
  five-minute wall.
- The doors themselves are asserted by `tests/test_entity_doors.gd` (registry validity,
  budgets, the helper's door ids and the flag slots) and by the per-surface UI suites
  (`test_ui_table_board`, `test_ui_report_board`, `test_ui_cups`, `test_ui_europe_hub`,
  `test_ui_podium_body`, `test_ui_interest_board`, `test_ui_picker`, `test_ui_pre_match`,
  `test_pre_match`, `test_wiki_screen`, `test_jobs_ui`, `test_ui_calendar_board`).

## Note

The screenshots are the commit's own `ux-vlm-shots` artifact, so they are the same bytes
the `ux-vlm` job graded (`pr_gate.py` hash-checks each file named in the PR body).
