# Evidence — issue #2578

- Issue: https://github.com/waigore/footballsim/issues/2578
- PRs: https://github.com/waigore/footballsim/pull/2610 (merged)
- Platform(s) exercised: headless Linux (Godot 4.7.x, `gd-tools test`); debug trace capture and bridge are shared by desktop and mobile.

## Expected

- A capture taken during a live highlight replay saves a trace centred on the live match clock and includes the replayed event.
- `/match/trace` without explicit times uses the live clock during a replay.
- Captures outside a replay behave as before.
- A test covers the replay case.

## Proof

### Code and tests (PR #2610)

Implemented:
- `scripts/debug/debug_match_probe.gd`: `live_clock(game)` reads `replay.held.clock` while a live highlight replay is active and falls back to the engine clock for saved clips and normal play. `trace_window` anchors its action and frame window on it; `replay_info` shares the helper.
- `scripts/debug/debug_bridge_routes.gd`: `/match/trace` defaults `until_clock` to `live_clock` when no explicit time is given; explicit `until_clock` still wins.
- `tests/test_debug_match_trace.gd`: `test_a_live_replay_anchors_captures_and_trace_queries_on_the_live_clock` rewinds the engine clock by 7 s while holding the real clock, then checks the capture window (`until_clock`, `since_clock` and the replayed event), the route's default upper bound and event inclusion, explicit-time override, saved-clip and non-replay fallbacks.

### Logs

```text
$ CI run 51768659880 (PR #2610): all required checks pass (tests + 80% patch gate, static-lints, constraints-lint, build, e2e-smoke, ux-vlm, ai-bench-report)

$ gd-tools test --timeout 240 tests/test_debug_match_trace.gd tests/test_debug_bridge.gd
Total 18 · Passed 18 · Failed 0 · Skipped 0 · 0.51s

$ gd-tools test --timeout 300 tests/test_debug_breadcrumbs.gd
Total 13 · Passed 13 · Failed 0 · Skipped 0 · 9.77s

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 74 churn (max 2880), 3 suites (max 80)
estimate: under cap — OK to open one PR for this diff

$ python tools/lint/lint_no_comments.py
All 1379 in-scope .gd files are comment-free.

$ python tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

## Notes

- Formal verification: N/A (debug tooling only; no simulation rule or invariant changes).
- UX layouts: N/A (no screen, chrome or layout changes).
- Local `gd-tools test --coverage` hangs in this environment even on untouched suites; CI runs the coverage gate.
CI run 51768659880 on PR #2610 passed static-lints, constraints-lint, build, tests (including the 80% patch coverage gate), e2e-smoke, ux-vlm and ai-bench-report. PR #2610 merged; ready for review.
