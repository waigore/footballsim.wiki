# Evidence — issue #976

- Issue: https://github.com/waigore/footballsim/issues/976
- PRs: https://github.com/waigore/footballsim/pull/977 (merged, `1455d3a`);
  https://github.com/waigore/footballsim/pull/983 (closed as a duplicate)
- Platform(s) exercised: Linux, Godot 4.7.2, live capture at 1600x900
  (`xvfb` + opengl3)

## Expected

On the New League wizard, league (and other) choice chip labels read
vertically centred in their gold/dark plates, and the Domestic Cups row's gold
accent follows the rounded plate with no corner wedge.

## Proof — league chip text

| Before (`19a6d96`) | After (`5866e1b`, carries #977) |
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

| Before (`19a6d96`) | After (`5866e1b`, carries #977) |
|--------|-------|
| ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-before-cups.png) | ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-after-cups.png) |

The left edge of the cups row, sampled one pixel inside the plate's left edge
(`x + 1`) down a 50-unit plate whose corner radius is 6:

```
before  gold (245,199,77) at rows 1,3,5,6,7,9,25,41,43,44,46,48,49
        — full height, both corners bitten
after   background at rows 1..6 and 43..49, gold only from row 7 to row 41
```

The after stripe starts below the top corner arc and stops before the bottom
one, so both corners read as plate, not as stripe.

## Full frames

| Before (`19a6d96`) | After (`5866e1b`, carries #977) |
|--------|-------|
| ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-before-wizard.png) | ![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-976-after-wizard.png) |

## Test proof

The merged PR carries `test_the_cups_stripe_clears_the_rounded_corners` and
`test_a_choice_label_sits_on_the_row_baseline` in `tests/test_ui_start_board.gd`,
so CI pins the stripe pad and the row baseline.

This run's own duplicate branch (closed) measured the same acceptance and ran
the impacted selection green: 193 tests across the eight suites the change
touches, patch coverage 5/5 changed lines (100% vs 80% required).

## Notes

Formal verification is N/A for this issue (pure chrome; no simulation rule or
invariant). Wiki rules pages are silent on chrome geometry, so no rules-page
follow-up was owed.
