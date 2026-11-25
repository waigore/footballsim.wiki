# Evidence — issue #167

- Issue: https://github.com/waigore/footballsim/issues/167 (container)
- Child issues: [#168](https://github.com/waigore/footballsim/issues/168) fixture names and under-team events · [#169](https://github.com/waigore/footballsim/issues/169) league BACK stack
- PR: [#179](https://github.com/waigore/footballsim/pull/179) (squash-merged as 1ae620f)
- Platform(s) exercised: macOS desktop at 1600×900 and the phone design space at 913×411 (landscape)

## Expected

- Full club names on hub fixtures, day roundup, match report and calendar day rows; abbreviations only on the league table.
- Each side's goals, cards and injuries under the correct club, minute-ordered, with icons; assists in brackets; own goals credited to the side that gained them and marked.
- No filler text for empty goal lists.
- BACK / Esc / Backspace walk a page history inside the season (cap 30, oldest dropped); at the root BACK is disabled; only System → MAIN MENU leaves.
- The stack is session state, never saved.

## Proof

### Screenshots

Desktop, generated season on a played day (`tools/league_fixture_shots.gd`):

| Pose | Shot |
|------|------|
| Hub — full names, `FT`, under-team events, disabled BACK at the root | ![hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-hub.png) |
| Calendar day — full names and the same event columns | ![calendar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-calendar.png) |
| Report — two club columns, icons, assists in brackets, `(OG)` on the gaining side, BACK top-left | ![report](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-report.png) |
| Roundup — every result as a block | ![roundup](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-roundup.png) |
| Table — the only pose that keeps abbreviations | ![table](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-table.png) |

Phone design space (913×411):

| Pose | Shot |
|------|------|
| Hub | ![hub phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-hub-phone.png) |
| Calendar day | ![calendar phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-calendar-phone.png) |
| Report | ![report phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-report-phone.png) |
| Roundup | ![roundup phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-roundup-phone.png) |
| Table | ![table phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-table-phone.png) |

The capture run prints the BACK door it laid out on each pose, which is the root/enabled
evidence beside the shots:

```text
SHOT issue-167-hub (1600, 900)
POSE mode=hub back=disabled nav=0
SHOT issue-167-calendar (1600, 900)
POSE mode=calendar back=enabled nav=1
SHOT issue-167-report (1600, 900)
POSE mode=report back=enabled nav=2
SHOT issue-167-roundup (1600, 900)
POSE mode=report back=enabled nav=3
SHOT issue-167-table (1600, 900)
POSE mode=table back=enabled nav=3
```

### Logs

Tier-1 impacted suites (`python tools/select_impacted_tests.py --base origin/main`):

```text
[OK] All 325 test(s) passed.
Patch coverage gate: PASS (95% vs 80% required)
SMOKE OK MUN 1-3 MCI seed=1000 ticks=338637 wall=30.0s
```

`tests/test_league_nav_stack.gd` pins the stack itself: cap 30 with the oldest dropped,
root BACK consumed but inert (and painted `disabled`), panel jumps popping one page at a
time, a report returning to the page that opened it, System returning to the sheet it
covered, MAIN MENU clearing the trail, and `open_season` landing at the root with nothing
written into the save.

## Notes

- The own goal in the screenshots is a hand-added row (the auto report never scores one);
  it is credited to Chelsea, the side that gained it, and reads `(OG)` in the Chelsea
  column. Cards, an injury and an assistant were already in the generated report.
- Wiki tasks done with this run: [UX — League season](ux/league-season) (names, under-team
  events, empty results, BACK stack), [DR-20261125-17](dr-20261125-17) (naming and event
  columns) and [DR-20261125-18](dr-20261125-18) (BACK as the season's page history).
- Chrome placement (BACK top-left) comes from #162/#163; this run only re-homes the
  report's event layout under that header.
