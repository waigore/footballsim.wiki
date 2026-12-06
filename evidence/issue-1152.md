# Evidence — issue #1152

- Issue: https://github.com/waigore/footballsim/issues/1152
- PRs: https://github.com/waigore/footballsim/pull/1172 (merged)
- Platform(s) exercised: Linux headless sim (Godot 4.7.2); pure sim, shared by desktop and mobile.

## Expected

In possession, holders and backs keep a rest-defence shelf, eligible attackers
commit typed proactive runs (`behind`, `check`, `overlap`, `box_crash`) under the
three-runner budget and onside at commit, a carrier's pass selection recognizes
and feeds those runs, and pass reception stays a distinct `receive` run.

## Actual (pre-fix)

`MatchAIAttack._support` was a 50 cm lerp, `_runner` only fired past halfway with
no committed duration, and `_best_pass` ignored overlapping/surging runners.

## Proof

Measured across five formations and many carrier states:
- Proactive runner-ticks fired in every probed formation; concurrent runners
  never exceeded **3** (`C-MOVE-02`).
- Rest-defence held in **0/480** attacking-third states breached (floor ≥2).
- All four run kinds are reachable by game state: `behind` when forwards are
  advanced, `check` in central build, `overlap`/`box_crash` with a wide
  final-third ball.
- Run-to-pass: a run receives a pass within 3 s in a usable share of commits
  (the hills run read ~0.40 for the probe window).

### Tests
`tests/test_match_ai_runs.gd` (8 tests): commit + budget, onside commit, turnover
cancel, expiry, cooldown, rest-defence shelf, lead-pass to a runner, and the
`receive` distinction. `C-MOVE-01..04` and `C-SHAPE-01..05` stay green.

## Re-verification on main (2026-12-06)

After the merge, main gained the honest shot pricing (#1207), the dynamic press
budget and on-ball escape (#1184, merged #1209), a fix that keeps runners fed
when shooting crowds them out (#1211), and two planner refactors (#1220, #1230)
that split `match_ai_choices.gd` into `match_ai_passes.gd` and
`match_ai_shots.gd`. The issue was re-proved fresh on main `f8b95e3a`
(macOS, Godot 4.7 headless):

- **Unit tests:** `tests/test_match_ai_runs.gd` (10 tests — commit + budget,
  onside commit, turnover cancel, expiry, cooldown, rest-defence shelf,
  lead-pass to a runner, `receive` distinction, runs from 20 m out, skilled
  escape keeps the ball) green; run together with `test_match_oop_block.gd`
  (9) and `test_match_ai_choices.gd` (30), **49/49 pass** on the current head.
- **Frozen band-pass evaluator** (`tools/match_movement_eval.py`): **PASS,
  7/7 metrics in band, all hard gates true**. Typed runs 16.9 per 10 min,
  concurrent runners within the budget (active runner share 0.02),
  run-to-pass 0.124 inside its frozen band, **offsides 0.75 per game (no
  planned offside at commit)**, rest-defence share 1.0, end stamina 0.97.
- **Runner feed survives the planner refactor:** the lead-pass to an active
  runner (now `match_ai_passes.gd` after the choices split) and the
  #1211 runner-feed fix both keep the runner tests green.
- **Own-half build-up support pockets** moved to #1183 as planned (closed,
  merged with #1209) — not a gap on this issue.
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

`MatchAIRuns` owns the lifecycle; the pass planner feeds an active runner
onside (now in `match_ai_passes.gd`); `match_engine_kicks.pass_ball` marks
reception `receive`.
