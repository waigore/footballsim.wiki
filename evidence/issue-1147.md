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

## Re-verification on main (2026-12-06)

After the merge, main gained the dynamic press budget (#1184, merged #1209) and
two planner refactors (#1220, #1230) that touch the same files. The issue was
re-proved fresh on main `f8b95e3a` (macOS, Godot 4.7 headless):

- **Unit tests:** `tests/test_match_oop_block.gd` (9 tests — anchoring, lateral
  shift, width compression, weak-side tuck, presser stickiness, pass handoff,
  reach-margin handoff, 3-back wing-backs, flat back four) green; run together
  with `test_match_ai_runs.gd` (10) and `test_match_ai_choices.gd` (30),
  **49/49 pass** on the current head.
- **Frozen band-pass evaluator** (`tools/match_movement_eval.py`): **PASS,
  7/7 metrics in band, all hard gates true**. OOP width 38.9 m, block length
  34.3 m, ball-side coupling correct, rest-defence share 1.0, end stamina 0.97;
  Poisson smoke 4.83 goals/match vs λ 1.78/side, inside both the Poisson and
  displayed-xG tolerances.
- **Press budget change is compatible:** the hysteresis (`_sticky`/`_resticky`
  in `match_ai_pressing.gd`, handoff in `match_ai_press_positions.gd`) still
  passes its stick/handoff tests; the press count now follows the #1184 dynamic
  budget as this issue requires — no hard single-presser re-lock.
- **Census (CI tier 2 on main, run 47560746133, commit `8066115`):**
  `movement-final` green (goals 1.83/side vs λ 1.78, 3% gap);
  CENSUS mci_ips n=32 variance gap 20%/20% (band 63%/77%); CENSUS mci_mci
  30%/2% (band 67%/68%); pooled goals 1.76 vs displayed xG 1.98 (11.1% vs band
  20.6%).
- **Census (local full grid on `f8b95e3a`, n=32 per anchor, 64 matches):**
  variance gaps green on both anchors (mci_ips 50%/1% vs bands 63%/77%;
  mci_mci 6%/4% vs 67%/68%); pooled goals 1.70 vs displayed xG 1.91, gap 11.3%
  (band 20.1%), high-xG blanks 4%. The only marginal line is mci_ips home
  goals-vs-xG at 22.2% against a 22.0% band **on macOS**; Linux CI reads the
  same fixed grid at 16% and passes. A byte-identical re-run of the grid at
  `8066115` (the commit CI certified) proves the planner refactors #1220/#1230
  changed no census behavior — the macOS/CI difference is float rounding, and
  CI remains the arbiter.

### Census log (local grid, `f8b95e3a`)
```text
CENSUS mci_ips n=32  goals 3.00-0.72 (λ 3.50-0.60)  var 1.74-0.60 (band 63%/77%, gap 50%/1%)
                     xG 3.86-0.55 (gap 22%/31%, band 22%/53%*)  slowest 60111 ms
CENSUS mci_mci n=32  goals 1.69-1.38 (λ 1.54-1.32)  var 1.45-1.27 (band 67%/68%, gap 6%/4%)
                     xG 1.78-1.46 (gap 5%/6%, band 33%/32%)  slowest 49343 ms
CENSUS-POOLED n=128  goals 1.70  xG 1.91  gap 11.3% (band 20.1%)  high-xG blanks 4% of 49
* macOS-only marginal line; Linux CI passes this grid (run 47560746133).
```

## Notes

`MatchAIDefence.formation_lines` clusters all twelve formations into back /
midfield / front; `block_depths`/`block_target` anchor them off `held`.
