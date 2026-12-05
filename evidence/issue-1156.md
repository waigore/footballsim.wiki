# Evidence — issue #1156

- Issue: https://github.com/waigore/footballsim/issues/1156
- Container sub-issues: #1158 (line inversion), #1159 (lateral inversion)
- PRs: https://github.com/waigore/footballsim/pull/1165 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, desktop and mobile share the same module.

## Expected

Out-of-possession rest targets should:

- shift the whole defending block laterally **toward** the ball side (both flanks, both teams), and
- respond to `line` so that raising `line` pushes midfielders and forwards higher with
  the back line (and lowering it drops them deeper), keeping holding midfielders ahead
  of the back four.

## Cause

Two coordinate-sign inversions in `MatchAIShapes._rest_target`:

- Non-defender depth *subtracted* `(line - 0.5) * 0.10`, so a higher line pulled
  midfield/forwards deeper; at `line = 1.0` the holders targeted ~8 m **behind** a 42 m
  back line, and at `line = 0.0` opened a ~37 m cavern.
- Every rest target *subtracted* the ball's lateral offset `(bn.y - 0.5) * 0.10`, so a
  right-flank ball shifted the block to the left.

## Proof

### Before the fix (probe on the pre-fix tree)

```text
line=0.0 back_depth=6.7  hold_depth=44.7   # holder 38 m ahead of a 6.7 m back line
line=0.5 back_depth=23.7 hold_depth=39.4
line=1.0 back_depth=40.7 hold_depth=34.2   # holder 6.5 m BEHIND the back line
bally=6   back_target_y=42.6               # ball left, block pushed right (away)
bally=34  back_target_y=39.8
bally=62  back_target_y=37.0               # ball right, block pushed left (away)
```

### After the fix (same probe, both teams identical)

```text
team=0 line=0.00 back=6.7  hold=34.2 ahead=true
team=0 line=0.25 back=15.2 hold=36.8 ahead=true
team=0 line=0.50 back=23.7 hold=39.4 ahead=true
team=0 line=0.75 back=32.2 hold=42.0 ahead=true
team=0 line=1.00 back=40.7 hold=44.7 ahead=true
team=1 line=0.00 back=6.7  hold=34.2 ahead=true
...
team=0 bally=6  back_ys=[37.0, 25.4]        # RCB, LCB both move toward the left ball
team=0 bally=34 back_ys=[39.8, 28.2]
team=0 bally=62 back_ys=[42.6, 31.0]        # both move toward the right ball
```

### Tests

`tests/test_match_shape_constraints.gd` gains three regression tests that **fail on the
pre-fix code (3 failures) and pass on the fix (15/15)**:

- `test_a_higher_line_pushes_midfield_higher_not_deeper`
- `test_holding_midfielders_stay_ahead_of_the_back_line`
- `test_the_block_shifts_toward_the_ball_side`

`C-SHAPE-01..05` stay green across `test_match_shape_constraints` and
`test_match_shape_fuzz`; the impacted suite set (shape, tactics, choices, laws, rules) is
149/149 green.

## Notes

Pure sim change; the same module drives desktop and mobile, so both platforms inherit the
corrected block geometry. Broader whole-block anchoring and lateral compression remain the
job of #1150/#1147; this only restores sane baseline signs.
