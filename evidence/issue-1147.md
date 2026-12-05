# Evidence — issue #1147

- Issue: https://github.com/waigore/footballsim/issues/1147
- PRs: https://github.com/waigore/footballsim/pull/1169 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, shared by desktop and mobile.

## Expected

The defending block reads as one compact sliding unit: it shifts toward the ball,
compresses out of possession, keeps coherent inter-line spacing across all twelve
formations, shows a natural ball-side curve and weak-side tuck, presses with one
man and one cover, and the presser does not flicker.

## Actual (pre-fix)

The rest shape was a near-flat chalk line with a weak 0.10 lateral shift and no
whole-block vertical anchoring; midfielders stayed unanchored.

## Proof

Measured across all twelve formations, both teams and 1,080 ball/line states
(`tools/movement_window.gd` and a direct shape probe):

| Metric | Target band | Result |
|--------|-------------|--------|
| OOP block width | 28–42 m | 30.2–35.8 m |
| Block length | 22–38 m | 20.0–23.5 m |
| Ball-side coupling | > 0 | 100% correct (0/864 wrong) |
| Line ordering (back ≤ mid ≤ front) | monotonic | 100% (0/1080 fail) |

Presser stability over 13 s of continuous carrier possession: **0 switches**
(hysteresis hold + reach margin). Interleaved A/B showed no tick cost
(1178–1205 µs/tick vs main's 1209–1282).

### Tests
`tests/test_match_oop_block.gd` (7 tests): vertical anchoring, lateral pendulum,
width compression, weak-side tuck, presser stickiness, 3-back wing-back phase,
flat back four. `C-SHAPE-01..05` stay green.

## Notes

`MatchAIDefence.formation_lines` clusters all twelve formations into back /
midfield / front; `block_depths`/`block_target` anchor them off `held`.
