# Evidence — issue #1159

- Issue: https://github.com/waigore/footballsim/issues/1159
- PRs: https://github.com/waigore/footballsim/pull/1165 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, shared by desktop and mobile.

## Expected

Out-of-possession rest targets shift laterally **toward** the ball side: when
`ball.pos.y > 34 m` the defending rest `y` increases toward the ball; when
`ball.pos.y < 34 m` it decreases toward the ball. Both home and away sides. Matches
[Match AI — Defending shape](https://github.com/waigore/footballsim/wiki/match-ai#defending-shape).

## Actual (pre-fix)

`MatchAIShapes._rest_target` subtracted the ball's lateral offset
`(bn.y - 0.5) * 0.10` instead of adding it, an effective lateral coupling of `-0.10`.
A ball on the right flank sent every defender toward the far wing:

```text
bally=6   back_target_y=42.6   # ball on the left, RCB pushed right (away)
bally=34  back_target_y=39.8
bally=62  back_target_y=37.0   # ball on the right, RCB pushed left (away)
```

## Proof

After flipping the sign (`+ (bn.y - 0.5) * 0.10`), the block moves with the ball, both
teams and both flanks:

```text
team=0 bally=6  back_ys=[37.0, 25.4]   # RCB and LCB both shift left
team=0 bally=34 back_ys=[39.8, 28.2]
team=0 bally=62 back_ys=[42.6, 31.0]   # RCB and LCB both shift right
team=1 bally=6  back_ys=[37.0, 25.4]
team=1 bally=62 back_ys=[42.6, 31.0]
```

### Tests

`tests/test_match_shape_constraints.gd`:

- `test_the_block_shifts_toward_the_ball_side` — asserts a right-flank ball raises the
  rest `y` and a left-flank ball lowers it, for backs and holders, both teams. Fails on
  the old code, passes on the fix.

`C-SHAPE-01..05` remain green.

## Notes

Full container evidence: [evidence/issue-1156](issue-1156).
