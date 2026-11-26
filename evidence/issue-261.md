# Evidence — issue #261

- Issue: https://github.com/waigore/footballsim/issues/261
- PRs: [262](https://github.com/waigore/footballsim/pull/262) (code, merged),
  [263](https://github.com/waigore/footballsim/pull/263) (docs follow-up, merged),
  [264](https://github.com/waigore/footballsim/pull/264) (podium paint, merged)
- Platform(s) exercised: macOS arm64, 1600x900 and a phone-scaled sheet

## Expected

New League groups the leagues under country headings with per-league toggles;
turning a lower tier on locks in every tier above it; turning a higher tier off
cascades that tier and everything below; usable on desktop and mobile.

## Proof

### Screenshots

Desktop:

![Wizard desktop](images/issue-261-wizard-desktop.png)

Phone scale:

![Wizard phone](images/issue-261-wizard-phone.png)

### Logs

```
$ HOME=/tmp/gdhome1 gd-tools test --parallel 4 tests/test_league_sheets.gd \
      tests/test_league_panel_ui.gd tests/test_league_ui.gd tests/test_ux_parity.gd
Test Results
Total  Passed  Failed  Skipped  Duration
   96      96       0        0     4.73s
[OK] All 96 test(s) passed.
```

The sheet suite pins the country order (`ENGLAND`, `SPAIN`, `GERMANY`), the
eight toggles, and every cascade case:

| Press | Result (asserted) |
|-------|-------------------|
| `LEAGUE TWO` on | Premier League, Championship, League One and League Two selected |
| `NATIONAL LEAGUE` on | all five English tiers selected |
| `CHAMPIONSHIP` off | only the Premier League left |
| `PREMIER LEAGUE` off | refused: the sheet never empties |
| `2. BUNDESLIGA` on | Bundesliga and 2. Bundesliga selected |
| `BUNDESLIGA` off | both German tiers cleared |

## Notes

- The fuse `GERMAN FOOTBALL` chip is gone: Germany is two toggles under its own
  heading with the same cascade.
- The panel's edge door is now hidden in the front-door poses (New League and
  Load): there is no reading behind it before a season exists, and on a handset
  its floating square sat over the sheet's own text. Both shots show the
  headings clear.
- The wizard scrolls on a short window; the country groups, every toggle and
  `CREATE SEASON` stay reachable at the phone scale.
