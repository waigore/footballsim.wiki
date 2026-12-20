# Evidence — issue #2121

- Issue: https://github.com/waigore/footballsim/issues/2121
- PRs: https://github.com/waigore/footballsim/pull/2125 (merged), https://github.com/waigore/footballsim/pull/2131 (merged compact card revision), https://github.com/waigore/footballsim/pull/2138 (merged compact chip and commentary clearance)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261220-03
- Platform(s) exercised: Godot 4.7.2; desktop 1600×900 and phone 913×411 design captures, plus headless test and constraint runs over the shared simulation core.

## Expected

AI managers can make zero to three substitutions in one stoppage and at half-time or extra-time breaks, keeping the IFAB change and window limits and the like-for-like bench order. A second change at the same stoppage succeeds even on the side's final window without spending another window, while every distinct stoppage (restart, goal, open-play red card, open-play injury) advances its stoppage token so prior windows never leak. Follow-on changes meet the 0.24 need floor and use the capped follow-on roll, a batch earns one added-time credit per stoppage, and ordinary changes leave one change in reserve before 4800 s for later injuries and keeper cover. Commentary narrates the batch, the manager toast shows one grouped `DOUBLE CHANGE` / `TRIPLE CHANGE` card with every change and one shared counter, and the dugout keeps truthful `SUBS x/5` and `WINDOWS y/3` counts.

## Proof

### Screenshots

![Double change manager toast on desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2121-multi-sub-double-desktop.png)

![Dugout counters and manager calls after the double change](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2121-multi-sub-dugout-desktop.png)

![Triple change manager toast on phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2121-multi-sub-triple-phone.png)

### Logs

```text
gd-tools test --timeout 240 $(python3 tools/ci/select_impacted_tests.py --base origin/main)
[OK] All 1125 test(s) passed. (38.86s)

gd-tools test tests/test_shots_catalogue.gd
[OK] All 4 test(s) passed.

python3 tools/constraints/check.py --domain substitutions --check --plants --print-summary \
  --oracle scripts/sim/match_engine/substitutions_constraints.gd \
  --alloy tools/formal/substitutions/model.als
14 predicates, 14 with tiers, 0 deferred, 34 plants, 1 controls, 23 alloy maps

python3 tools/formal/alloy_check.py --model tools/formal/substitutions/model.als \
  --broken-from data/substitutions_plants.json
alloy: model.als clean and satisfiable; 23 broken variant(s) caught

python3 tools/constraints/check.py --all --check --strict
35 registries, 375 facts, 0 pending

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (98% vs 80% required)

gd-tools test --timeout 240 tests/test_dugout_constraints.gd tests/test_hud_chrome.gd tests/test_injury_replacement.gd tests/test_match_engine_fuzz.gd
[OK] All 240 test(s) passed. (10.89s)

gd-tools test --timeout 240 tests/test_hud_chrome.gd tests/test_hud_toggle.gd
[OK] All 118 test(s) passed. (3.12s)

python3 tools/lint/lint_docs_words.py
All 40 docs ≤ 500 words.
python3 tools/lint/lint_no_comments.py
All 1026 in-scope .gd files are comment-free.
python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
python3 tools/lint/lint_dupes.py --base origin/main
no duplicate scripts among 2 changed file(s); 70% threshold, Rule B <= 2 definitions
python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 3 files (max 64), 72 churn (max 2880), 4 suites (max 38)
```

### New coverage

- `tests/test_managers.gd`: final-window sharing, double/triple batches with batch metadata and one window, half-time and final-window batches, need floor, 200 s stopping gap, reserve before and after 4800 s, injury/keeper reserve use, single added-time credit, goal and open-play red-card token advances, and yellow cards not advancing the token.
- `tests/test_commentary.gd`: double/triple headline, team fallback and follow-on lines, plus renderer batch fields.
- `tests/test_hud_chrome.gd`: grouped `DOUBLE CHANGE` / `TRIPLE CHANGE` card rows and single counter, interval and extra-time break notes, metadata-less same-stoppage grouping, separate changes, injury non-grouping, compact card placement beside the HIDE HUD pill, and pill tap priority.
- `tests/test_lineup_constraints.gd` and `tests/test_conditions_constraints.gd`: 14 substitutions predicates, batch scope, and the new plant corpus.
- Alloy model and broken variants for `C-SUB-03`, `C-SUB-12` and `C-SUB-14`.

## Notes

Code, registry/prose mirrors, plants, Alloy model, commentary, HUD manager card and the screen-capture scenario merged in PR #2125 with all required checks green. Wiki rules, AI, UX, constraints, design record and changelog are updated. The three screenshots come from `godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=multi_sub_change_shots`; CI ux-vlm passed and its captures for `match-hud` and `match-hud-hidden` are attached in the PR body.

PR #2131 revises the compact manager card: on phone viewports the card now starts just right of the HIDE HUD pill with its width clamped to the remaining margin, so the triple-change card keeps its counter and TAP FOR DUGOUT clear, and the pill keeps tap priority over the card. The phone screenshot above is refreshed from the same capture command, and `tests/test_hud_chrome.gd` adds the compact layout and tap-priority checks.

PR #2138 finishes the compact layout: the card uses a 40-point header and 14-point rows (or a 38-point header when no row fits) and sits below the simulating chip beside the HIDE HUD pill, or right of the chip under the stats panel when that fits more rows, keeping clear of the chip, commentary bar, stats panel, pill and control bar. The phone screenshot above is refreshed again from the same capture command, and `tests/test_hud_chrome.gd` covers chip and commentary clearance on 913x411, 800x360 and 640x300. CI checks passed and the PR merged.
