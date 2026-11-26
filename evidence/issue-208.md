# Evidence — issue #208

- Issue: https://github.com/waigore/footballsim/issues/208
- PRs: [#245](https://github.com/waigore/footballsim/pull/245) (merged)
- Platforms exercised: desktop Linux (1600x900) and a 2400x1080 handset design space (1096x493), both rendered with `xvfb-run`

## Expected

The player page's empty states read as player copy. No "snapshot", "dataset" or
"season line" jargon, and no heading that names the data file.

## Proof

### Screenshots

A player with no real-world season line and no career totals, on the shipped file:

![desktop player page from the shipped file](images/issue-208-desktop-file.png)

The same page inside a season he has not played in:

![desktop player page in a season](images/issue-208-desktop-season.png)

The phone viewport, same page and season:

![phone player page in a season](images/issue-208-phone-season.png)

Every shot's footer now says `DATA · 25/NOV/2026`; none says `SNAPSHOT`.

### Logs

The blocks the sheet drew, printed by `tools/issue208_shots.gd` on merged `main`:

```text
PAGE desktop file notes title=CASEMIRO
  SECTION: ATTRIBUTES
  SECTION: SEASON
  NOTE: NO SEASON STATISTICS YET
  SECTION: CAREER
  NOTE: NO CAREER TOTALS YET
  SECTION: IN FOOTBALLSIM
PAGE desktop season notes title=CASEMIRO
  SECTION: ATTRIBUTES
  SECTION: SEASON
  NOTE: NO SEASON STATISTICS YET
  SECTION: CAREER
  NOTE: NO CAREER TOTALS YET
  SECTION: IN FOOTBALLSIM  ·  SEASON
  NOTE: NO APPEARANCES YET  ·  HE HAS NOT PLAYED IN THIS SAVE
PAGE phone season notes title=CASEMIRO
  SECTION: ATTRIBUTES
  SECTION: SEASON
  NOTE: NO SEASON STATISTICS YET
  SECTION: CAREER
  NOTE: NO CAREER TOTALS YET
  SECTION: IN FOOTBALLSIM  ·  SEASON
  NOTE: NO APPEARANCES YET  ·  HE HAS NOT PLAYED IN THIS SAVE
```

## Notes

- The three empty states are now `NO SEASON STATISTICS YET`, `NO CAREER TOTALS YET` and `NO APPEARANCES YET  ·  HE HAS NOT PLAYED IN THIS SAVE` (was `NO REAL-WORLD SEASON LINE IN THE SNAPSHOT  ·  RATINGS ARE THE GAME'S DATASET`, `NO CAREER TOTALS IN THE SNAPSHOT`, `NO SEASON LINE YET`).
- Headings read `SEASON  ·  2026-27` and `CAREER` (was `SEASON  ·  2026-27 SNAPSHOT` and `CAREER  ·  BEST EFFORT`). The `IN FOOTBALLSIM  ·  SEASON` heading names the game, not the file.
- `tests/test_wiki_model.gd` walks every MUN player page and fails on `SNAPSHOT`, `DATASET`, `SEASON LINE`, `BEST EFFORT` or `LEDGER`; `tests/test_wiki_season.gd` covers the season state and the unused player.
- PR #245: 11 impacted suites, 113 tests passed; patch coverage 11/11 lines (100%).
