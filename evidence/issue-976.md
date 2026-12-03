# Evidence — issue #976

- Issue: https://github.com/waigore/footballsim/issues/976
- PRs: https://github.com/waigore/footballsim/pull/983
- Platform(s) exercised: Linux, Godot 4.7.2, live capture at 1600x900
  (`xvfb` + opengl3); the headless suites run the desktop 1600x900 and the
  phone 913x411 canvas

## Expected

On the New League wizard, league (and other) choice chip labels read
vertically centred in their gold/dark plates, and the Domestic Cups row's gold
accent follows the rounded plate with no corner wedge.

## Proof — league chip text

| Before | After |
|--------|-------|
| ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-before-chip.png) | ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-after-chip.png) |

The selected Premier League chip at 1600x900, cropped from the live frame
(3x nearest neighbour). Measured on the PNG by scanning for dark ink pixels
inside the 50-unit gold plate (plate local rows):

```
before  ink rows 14..24  centre 19.0   (6.0 above the plate centre)
after   ink rows 20..30  centre 25.0   (plate centre 25.0)
```

The before reading is the reported defect: more gold below the letters than
above. The after reading is pixel-centred, not merely "closer".

## Proof — Domestic Cups stripe

| Before | After |
|--------|-------|
| ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-before-cups.png) | ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-after-cups.png) |

The left edge of the cups row, sampled one pixel inside the plate's left edge
(`x + 1`) down a 50-unit plate whose corner radius is 6:

```
before  gold (245,199,77) at rows 1,3,6,9,25,41,44,47,49  — full height, both corners bitten
after   background/plate at rows 1,3,6,9 and 41,44,47,49   — gold only in the 25 band
```

The after stripe starts 8 units inside the plate and stops 8 units before the
bottom, so both rounded corners read as plate, not as stripe.

## Full frames

| Before | After |
|--------|-------|
| ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-before-wizard.png) | ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-after-wizard.png) |

## Test proof

```
gd-tools test tests/test_league_cup_ui.gd tests/test_league_doors.gd
  tests/test_league_europe_ui.gd tests/test_league_sheets.gd
  tests/test_league_text_fields.gd tests/test_league_ui.gd
  tests/test_ui_board_pool.gd tests/test_ui_start_board.gd --coverage
All 193 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/ui/board_pool.gd   3/3  (100%)
scripts/ui/start_board.gd  2/2  (100%)
Patch coverage gate: PASS (100% vs 80% required)
```

Both new cases were mutated: reverting only the two source files gives
`difference 4.5 exceeds the allowance 1.0` and `the cups stripe bit into the
top corner`; restoring them greens the suite.

## Notes

Formal verification is N/A for this issue (pure chrome; no simulation rule or
invariant). Wiki rules pages are silent on chrome geometry, so no rules-page
follow-up was owed.
