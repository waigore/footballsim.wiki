# Evidence — issue #558

- Issue: https://github.com/waigore/footballsim/issues/558
- PRs: (opening)
- Platform(s) exercised: macOS arm64 render at the 411x914 dp and 640x360 dp handset design spaces, and the desktop 1600x900 sheet

## Expected
On a phone, a full-time card with more goals than rows names the club for every
goal, or omits the count instead of leaving it unattributed.

## Proof
### Screenshots
![411 dp held card: the fourth row ends +2 MCI, so both hidden goals are City's](images/ux20261129-issue558-ft-411.png)

![640x360 dp: the card has no row for goals, so it marks +3 MUN +3 MCI](images/ux20261129-issue558-ft-360.png)

![1600x900: the wide card still splits the sides into their own columns](images/ux20261129-issue558-ft-1600.png)

### Logs
```text
411 dp compact rows=2 marker=+2 MCI
360 dp compact rows=0 marker=+3 MUN  +3 MCI
1600   wide    rows=3 marker=+1 MUN  +2 MCI
gd-tools test tests/test_hud_chrome.gd: 29 passed
gd-tools test (10 impacted suites, --coverage): 137 passed
patch coverage 100% (21/21)
```

## Notes
- `HudBannersBand.overflow_label` counts the goals the card could not show per
  club and prints `+N <ABBR>` for each side that has one, e.g. `+2 MCI`.
- The compact branch replaces its bare `+2` with that marker; the desktop
  branch still splits home and away into columns with their own `+N`.
- Regression test `test_the_whistle_card_names_the_club_of_each_hidden_goal`
  covers one club cut (`+2 MCI`), both clubs cut (`+1 MUN  +2 MCI`), nothing
  cut (`""`) and nothing shown (`+3 MUN  +3 MCI`).
