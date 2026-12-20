# Evidence — issue #2121

- Issue: https://github.com/waigore/footballsim/issues/2121
- PRs: https://github.com/waigore/footballsim/pull/2125 (open)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261220-03
- Platform(s) exercised: headless Godot 4.7.2 on Linux; shared simulation core, no UI or platform-specific surface changed.

## Expected
AI managers can make several substitutions in one stoppage window and at half-time or extra-time breaks, keeping the IFAB change and window limits and the like-for-like bench order. A second change at the same stoppage succeeds even on the side's final window without spending another window, the 200 s tired-legs floor applies between stoppages rather than inside a batch, and ordinary changes leave one change in reserve before 4800 s for later injuries and keeper cover. Commentary and the dugout feed show each change with the shared window count.

## Proof
### Logs
```text
gd-tools test tests/test_managers.gd tests/test_injury_replacement.gd tests/test_match_laws.gd
[OK] All 145 test(s) passed. (13.96s)

gd-tools test --timeout 240 \
  tests/test_engine_rules.gd tests/test_goal_highlights.gd tests/test_hud_chrome.gd \
  tests/test_injury_replacement.gd tests/test_lineup_constraints.gd tests/test_managers.gd \
  tests/test_match_ai_choices.gd tests/test_match_engine_fuzz.gd tests/test_match_floor.gd \
  tests/test_match_laws.gd tests/test_match_mode.gd tests/test_match_movement_fuzz.gd \
  tests/test_match_phase_constraints.gd tests/test_match_report_constraints.gd \
  tests/test_match_shape_constraints.gd tests/test_tactics.gd
[OK] All 952 test(s) passed. (227.12s)

python tools/constraints/check.py --domain substitutions --check --plants --print-summary
13 predicates, 13 with tiers, 0 deferred, 26 plants, 1 controls, 15 alloy maps

python tools/constraints/check.py --all --check --strict
35 registries, 373 facts, 0 pending

python tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words.
python tools/lint/lint_no_comments.py
All 1022 in-scope .gd files are comment-free.
python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 10 files (max 64), 224 churn (max 2880), 16 suites (max 38)
python tools/lint/lint_arch.py --require-rules-tests
arch-lint OK
python tools/lint/lint_dupes.py --base origin/main
no duplicate scripts among 4 changed file(s)
```

New unit coverage in `tests/test_managers.gd`:
- `test_a_second_change_shares_the_final_window` — second change at the same stoppage on the final window keeps `windows_used` unchanged, while a new stoppage is refused.
- `test_a_manager_batches_changes_at_one_stoppage` — one stoppage call makes a double change in one window, leaves the late reserve, logs both changes with the same window number and does not double-count the dugout board.
- `test_a_manager_batches_changes_at_half_time` — a double change at the interval spends no window and keeps the reserve.
- `test_the_stoppage_gap_runs_between_stoppages_not_changes` — the 200 s floor blocks a fresh stoppage but not a second change in the same stoppage.
- `test_ordinary_changes_keep_one_reserve_before_4800`, `test_the_late_reserve_lifts_at_4800`, `test_a_bench_keeper_may_use_the_late_reserve` — reserve holds ordinary changes, lifts at 80 minutes, and injury/keeper paths may use it.

## Notes
Code, registry prose mirrors and design record are in PR #2125 and the wiki. No screenshots: this is a simulation-only rules change with no screen or layout difference.
