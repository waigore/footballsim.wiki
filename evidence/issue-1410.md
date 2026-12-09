# Evidence — issue #1410

- Issue: https://github.com/waigore/footballsim/issues/1410
- PRs: https://github.com/waigore/footballsim/pull/1464 (merged as 6b8f2588)
- Platform(s) exercised: CI Linux renderer at 1600×900 (the `ux-vlm` live
  capture); phone design space 913×411 and 730×411 on the macOS renderer.

## Expected

Every league sheet keeps its heading on the phone layout. TABLES, STATS,
SYSTEM, JOBS, CUPS, TRANSFERS, EUROPE and TEAMS OF INTEREST are named in the
header instead of opening unnamed.

## Proof

### The sheet title survives the phone lane

The header measures the title against the sheet's right lane on touch, not the
magnifier's left edge. Before, `TABLES` was dropped at both phone poses because
the lane came out negative; after, it starts at 238 with room to the primary
door.

```text
main   phone vp=(913.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='' at=184.0
main   phone vp=(730.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='' at=184.0
branch phone vp=(913.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='TABLES' at=238.0
branch phone vp=(730.0, 411.0) magnifier=[P: (182.0, 6.0), S: (44.0, 44.0)] sheet_title='TABLES' at=238.0
```

### Desktop after

The desktop header is unchanged.

![League hub at 1600×900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1409-league-hub.png)

## Notes

The new test lays out `TABLES` through the touch search lane at 913×411 and
730×411 and asserts it is drawn, starts after the magnifier, and stays clear of
CONTINUE. STATS, SYSTEM, JOBS, CUPS, TRANSFERS, EUROPE and INTERESTS use the
same header path.
