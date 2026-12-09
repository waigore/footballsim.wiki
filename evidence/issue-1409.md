# Evidence — issue #1409

- Issue: https://github.com/waigore/footballsim/issues/1409
- PRs: https://github.com/waigore/footballsim/pull/1464 (merged as 6b8f2588)
- Platform(s) exercised: CI Linux renderer at 1600×900 (the `ux-vlm` live
  capture); phone design space 913×411 and 730×411 on the macOS renderer.

## Expected

On the phone layout the magnifier no longer sits on the sheet title. `NEW
LEAGUE` and `LOAD LEAGUE` read in full, and the encyclopedia player title is not
covered by the search lane.

## Proof

### Phone title lane, before and after

The magnifier sits at `(182, 6)`–`(226, 50)` on both phone poses. Before, a
sheet title started at 184 (under the button) and the wizard title at 136 (under
it); the league sheet then dropped the title entirely. After the fix every
title starts at 238, clear of the button.

```text
main   phone vp=(913.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='' at=184.0 wizard_title='NEW LEAGUE' at=136.0
main   phone vp=(730.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='' at=184.0 wizard_title='NEW LEAGUE' at=136.0
branch phone vp=(913.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='TABLES' at=238.0 wizard_title='NEW LEAGUE' at=238.0
branch phone vp=(730.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='TABLES' at=238.0 wizard_title='NEW LEAGUE' at=238.0
```

### Desktop after

The desktop header is unchanged: the title keeps its lane and the search field
stays between the title and the primary door.

![New League header at 1600×900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1409-new-league.png)

![Load League header at 1600×900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1409-load-league.png)

![Encyclopedia at 1600×900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1409-encyclopedia.png)

## Notes

New tests pin the phone title lane after the magnifier for both a wizard header
and a league sheet header. The same change starts the encyclopedia's compact
reading after the magnifier, so a player's name is not covered.
