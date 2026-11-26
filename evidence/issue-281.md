# Evidence — issue #281

- Issue: https://github.com/waigore/footballsim/issues/281
- PRs: https://github.com/waigore/footballsim/pull/296 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900

## Expected

The stats screen's month label and both chevrons read as one control at every
window size, with the forward chevron hugging the words it changes.

## Proof

The filter row now lays `[<] [ALL MONTHS] [>]` as three cells of one stepper,
each the same height with the same small gap, and the GOALS / ASSISTS chips keep
a visibly wider gutter after the group:

![stats filters](images/issue-281-stats-filters.png)

The whole stats sheet:

![stats](images/issue-281-stats-desktop.png)

### Geometry

Measured from `LeagueExtra.month_stepper` at 1280x720, 1600x900, 913x411 and
360x780 design units — the readout starts one `STEP_GAP` (4 units) after the back
chevron, the forward chevron starts one `STEP_GAP` after the readout, all three
share a height, the stat chips start at least `STEP_AFTER` (24 units) later, and
the group stays inside the sheet's right margin at every size. The readout is
measured on the bold font it paints with, so a longer month name grows the cell
instead of pushing the chevron away from it.
