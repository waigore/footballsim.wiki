# Evidence — issue #163

- Issue: https://github.com/waigore/footballsim/issues/163
- PR: [#176](https://github.com/waigore/footballsim/pull/176) — BACK top-left
  and CONTINUE top-right on every sheet
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900
  (`chrome_scale = 1.250`, design space 1280×720) plus the handheld design
  space on the same window (730×411); suites and the season headless.
- Related: #162's report work (AUTO clips and the report's BACK corner) landed
  first in #170; this fix keeps that corner and carries the same rule to every
  other sheet.

## Expected

- Every sheet that shows `BACK` has it top-left: league hub, table, calendar,
  report and roundup, System, Stats, Teams of Interest, podium, pre-match,
  settings and the fixture picker.
- Hub `CONTINUE` and the pre-match `CONTINUE` / `KICK OFF` are top-right;
  `SKIP` stays a secondary door.
- The table keeps only `COMPACT` / `FULL` in its bottom bar; `BACK` is not in
  that bar.
- The podium carries `BACK` top-left beside `TABLE` / `MAIN MENU`.
- Main menu and the quit confirm are unchanged.
- Wiki pages match the shipped chrome.

## Proof

### BACK top-left, every sheet

Hub — `BACK` top-left, `CONTINUE` top-right, the date/gameweek caption stops
short of the door, and nothing sits in a bottom bar:

![Hub, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-hub-desktop.png)

The same hub at handheld scale (`CONTINUE` at x 566.7 of a 730.7-wide design
space, 24 units from the edge):

![Hub, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-hub-phone.png)

Table — `BACK` in the header, only the two reading doors in the bottom bar:

![Table, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-table-desktop.png)

![Table, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-table-phone.png)

Calendar, report, roundup, System and podium — one header rail, `BACK` in the
same corner:

![Calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-calendar-desktop.png)

![Match report](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-report-desktop.png)

![Roundup with the date on the right](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-roundup-desktop.png)

![System](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-system-desktop.png)

![Podium with BACK beside TABLE and MAIN MENU](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-podium-desktop.png)

Stats and Teams of Interest already shipped this corner (`LeagueExtra.header`);
they are covered by the same layout case.

### Primary doors top-right

Pre-match — `BACK` top-left, `CONTINUE` / `KICK OFF` gold in the top-right
corner (desktop 1046+210 = 1256 = 1280−24; handheld 502.1+204.6 = 706.7 =
730.7−24), `SKIP` secondary in the bottom bar:

![Pre-match, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-prematch-desktop.png)

![Pre-match, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-prematch-phone.png)

Settings — `BACK` in the corner the wordmark used to hold; the centred title
stays:

![Settings, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-settings-desktop.png)

![Settings, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-settings-phone.png)

Fixture picker — `BACK` (or `‹ MENU`) top-left, the `LEAGUE` encyclopedia door
in the opposite corner:

![Fixture picker, desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-picker-desktop.png)

![Fixture picker, handheld](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-163-picker-phone.png)

### Geometry the poses laid out

`tools/sheet_chrome_shots.gd`, desktop design space (1280×720) then handheld
(730.7×411). Rect = position + size, design units.

```text
hub          back=(24,12,96,32)      continue=(1116,12,140,32)
table        back=(24,12,96,32)      compact=(24,674,104,38) full=(134,674,78,38)
calendar     back=(24,12,96,32)
system       back=(24,12,96,32)
report       back=(24,12,96,32)
roundup      back=(24,12,96,32)
podium       back=(24,12,96,32)
prematch     back=(24,12,96,32)      kick=(1046,12,210,32)      skip=(1138,656,118,52)
hub phone    back=(24,12,96,32)      continue=(566.7,12,140,32)
table phone  back=(24,12,96,32)      compact=(24,365,104,38) full=(134,365,78,38)
prem. phone  back=(24,12,96,32)      kick=(502.1,12,204.6,32)   skip=(588.7,347,118,52)
```

### Tests

`tests/test_league_sheets.gd` gained
`test_the_sheet_chrome_keeps_back_top_left_and_the_primary_top_right`: it walks
every sheet that lays out without a renderer (hub, table, calendar, report,
podium, System, Stats, Teams of Interest), plus static settings/picker geometry
and the pre-match screen, at 1600×900 and 913×411. It asserts `BACK` equals the
shared top-left rect, `CONTINUE` and the kick end 24 units from the right edge
inside the header, the table's reading doors sit in the bottom bar, and the
podium keeps three doors.

```text
$ gd-tools test --coverage --timeout 240 --parallel 4 <23 impacted suites>
330 passed, 0 failed                                   (20.9 s)
Patch coverage: 11/11 changed lines (100%, gate 80%)
tools/e2e_smoke.gd: SMOKE OK MUN 1-3 MCI seed=1000 ticks=338637 wall=31.1s
tools/lint_arch.py: OK
tools/lint_docs_words.py: all 12 docs ≤ 500 words
```

Main menu and the quit confirm were not touched; their doors and the desktop
`Esc` hint are unchanged.
