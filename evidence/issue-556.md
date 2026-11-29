# Evidence — issue #556

- Issue: https://github.com/waigore/footballsim/issues/556
- PRs: https://github.com/waigore/footballsim/pull/601
- Platform(s) exercised: macOS arm64 render at the 411x914 dp handset design space (1 design unit = 1 dp)

## Expected
The competition strip above `LEAGUE TABLE` should let a player tell the twenty competitions apart at 411x914 dp, or show a documented way to reveal the full name. Strip cells should be at least 44 dp tall on touch.

## Proof
### Screenshots
![The phone competition strip opens with full short names at 44 dp; PL is gold-selected](images/issue-556-strip-start.png)

![After a sideways swipe the remaining competitions are fully readable](images/issue-556-strip-end.png)

![Desktop encyclopedia at 1600x900 is unchanged: competition chips in the body, league table, and no strip hint](images/issue-556-encyclopedia-desktop-1600.png)

### Logs
```text
POSE issue556_league_411 band=[P: (140.0, 4.0), S: (694.0, 44.0)] cells=20 h=44 content=1505 view=694 scroll=0
gd-tools test (16 impacted suites): 226 passed
```

## Notes
- The strip now sits in the compact header door row between BACK and the close door. It is one row of full short names, 44 dp tall on touch, and it no longer takes a second header row, so the league table keeps five club rows at 411 dp and four at 360 dp.
- A horizontal drag that starts on the strip scrolls it sideways; vertical drags still scroll the page. The footer says `SWIPE THE STRIP`.
- The two screenshots show the start (`2.BL` … `SERIE A`) and the end (`CARABAO CUP` … `SUPERCOPPA`) of the same twenty-competition strip.
- Acceptance: every competition is readable as a unique short name (no truncated `C…` labels that repeat), and strip cells are 44 dp tall on touch.
