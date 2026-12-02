# Evidence — issue #900

- Issue: https://github.com/waigore/footballsim/issues/900
- PRs: merged https://github.com/waigore/footballsim/pull/915
- Platform(s) exercised: desktop Linux (xvfb), 1600x900 live capture; layout asserted at 1600x900, 913x411 and 2560x1440

## Expected

The Full league table shows overall, home and away as three labelled groups,
every column fits inside the window, and widening the window keeps the groups
on screen.

## Proof

### Screenshots

Full reading at 1600x900 after the fix. OVERALL, HOME and AWAY now sit above
their own columns, and the last away column is inside the sheet:

![league table full 1600x900](images/ux-issue900-league-table-frozen.png)

Before the fix the same pose had no readable group titles: the caption labels
were placed at the board's top-left corner instead of over their columns.

### Tests

`tests/test_ui_table_board.gd` now checks every group caption keeps its label
and stays inside its band at 1600x900, 913x411 and 2560x1440. The impacted
suites pass:

```text
test_ui_table_board, test_league_table_chrome, test_league_table_order,
test_form_guide, test_league_sheets, test_league_interest,
test_league_touch_targets — all passed
```

## Notes

The layout already fitted all twenty columns at both window sizes; the visible
defect was the misplaced group captions. The caption band now uses the same
height the group line reserves, so the label fits and cannot drift off the
sheet. Wiki mechanics are N/A (pure UX); formal verification is N/A.
