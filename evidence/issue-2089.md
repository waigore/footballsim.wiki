# Evidence — issue #2089

- Issue: https://github.com/waigore/footballsim/issues/2089
- Sub-issues: https://github.com/waigore/footballsim/issues/2087 · https://github.com/waigore/footballsim/issues/2088
- PRs: https://github.com/waigore/footballsim/pull/2102 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS; engine tests, constraint checks, Alloy model and full-match probes; no UI or platform-specific surface changed.

## Expected
Every goal-line crossing in open play follows one half-independent order on the line the ball crossed. After half time or extra time the ball runs out behind the line it crossed (never snapping to the other end), with any corner or goal kick at that same end. Shots aimed at the post or bar hit the frame, are credited as woodwork, record the commentary and stats, and rebound back into play. Shots that are not on target or aimed at the frame can never score as a goal mouth, and players and keepers do not touch a ball already behind the line before the goal-line check.

## Proof
### Logs
```text
python3 tools/constraints/check.py --domain match_phase --check --plants \
  --oracle scripts/sim/match_engine/match_phase_constraints.gd \
  --alloy tools/formal/match_phase/model.als --print-summary
38 predicates, 38 with tiers, 0 deferred, 48 plants, 1 controls, 36 alloy maps

python3 tools/constraints/check.py --all --check --strict
35 registries, 368 facts, 0 pending

python3 tools/formal/alloy_check.py --model tools/formal/match_phase/model.als \
  --broken-from data/match_phase_plants.json
alloy: model.als clean and satisfiable; 36 broken variant(s) caught

gd-tools test --coverage --parallel 4 --timeout 240 \
  tests/test_engine_rules.gd tests/test_goal_highlights.gd \
  tests/test_hud_chrome.gd tests/test_injury_replacement.gd \
  tests/test_managers.gd tests/test_match_ai_choices.gd \
  tests/test_match_engine_fuzz.gd tests/test_match_floor.gd \
  tests/test_match_laws.gd tests/test_match_mode.gd \
  tests/test_match_movement_fuzz.gd tests/test_match_phase_constraints.gd \
  tests/test_match_report_constraints.gd tests/test_match_shape_constraints.gd \
  tests/test_match_stats.gd tests/test_tactics.gd
[OK] All 895 test(s) passed. (47.57s)
gd-tools test tests/test_poisson_model.gd tests/test_pl_stats.gd
[OK] All 40 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (87% vs 80% required)

python3 tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words.

python3 tools/lint/lint_no_comments.py
All 1015 in-scope .gd files are comment-free.

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 25 files (max 64), 1051 churn (max 2880), 16 suites (max 38)

Full-match woodwork probe, seeds 1000-1002 (MUN v MCI, headless):
Before (main): 3 matches, 123 shots, 1 woodwork hit (0.33/match),
               7 goals vs 5.287 xG.
After  (fix):  3 matches, 102 shots, 7 woodwork hits (2.33/match),
               3 goals vs 5.485 xG.
Across both three-match probes: 10 goals vs 10.77 xG.
WOODWORK_P stays 0.18 (about one in five misses take the frame branch, some
blocked before the line); scoring-envelope and census-level tests stay green.
```

## Notes
- Merged as PR #2102 on 2026-12-19.
- Design Record: [DR-20261219-06](dr-20261219-06).
- Wiki updates: [Open play](open-play), [Restarts](restarts), [Match phase constraints](match-phase-constraints), [Design Records](design-records), [Design Changelog](design-changelog), [Evidence](Evidence).
- Formal verification: `C-PHASE-38` (goal-line exit end-lock), `C-PHASE-39` (goal-line woodwork resolution); `C-PHASE-17` fuzz extended to both halves. Registry, prose mirror, plants, ownership and Alloy model updated.
- Sub-issue evidence: [evidence/2087](issue-2087), [evidence/2088](issue-2088).
