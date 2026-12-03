# Evidence — issue #1033

- Issue: https://github.com/waigore/footballsim/issues/1033
- PRs: https://github.com/waigore/footballsim/pull/1053 (merged)
- Platform(s) exercised: macOS arm64, headless Godot 4.7.2

## Expected

The defending block holds a flat line from the side's `line` instruction, sends
one body to press an owned carrier, keeps one cover goal-side, and collapses
only inside its own penalty area. Assisted AUTO clips show the held line and one
presser before the pass.

## Proof

### Line depth table

| `line` | held depth | oracle reads |
|--------|-----------|--------------|
| 0 | 8 m | 8 m |
| 0.25 | 16.5 m | 16.5 m |
| 0.5 | 25 m | 25 m |
| 0.75 | 33.5 m | 33.5 m |
| 1 | 42 m | 42 m |

### Tier A oracle over a live match

The shape oracle runs at the end of every shape pass. A full seed-7000 match
(ENG-MCI1 v ENG-IPS1) finished with **0 recorded breaches** across
`C-SHAPE-01..05`; seeds 1000 and 7013 also finished clean.

### Tier B seeded fuzz

`tests/test_match_shape_fuzz.gd` plays 40 seeds over random `line`, `press`,
`press_trigger`, marking, formation and box state; every seed holds the five
facts and a higher line never holds lower. All 6 cases pass.

### Suites

```text
tests/test_match_shape_constraints.gd  .... 11 passed
tests/test_match_shape_fuzz.gd         ....  6 passed
tests/test_match_ai_shapes.gd          ....  5 passed
tests/test_engine_rules.gd             .... (green)
tests/test_match_laws.gd               .... (green)
```

## Notes

- One presser per side holds in live play; the second body is recorded as the
  cover and stands on the ball-to-goal line.
- The block only collapses inside the defending penalty area, so the line stays
  flat through open play.
- The clip path plays the same shape; the clip guard still stops the defence
  winning the ball, so an assisted clip shows the held line and one presser.
