# Evidence — issue #2472

- Issue: https://github.com/waigore/footballsim/issues/2472 (container; covers #2473 and #2474)
- PR: https://github.com/waigore/footballsim/pull/2479 (squash auto-merge armed)
- Platform(s) exercised: desktop 1600×900, compact touch 410×492 design space; Godot 4.7.2; generated season seed 2472; gd-tools headless tests + real-game shot harness

## Expected

Opening any player's Development Overview shows a continuous dashed projection with an always-visible legend, OVR/AGE captions, no clipped declining curves or overlapping notes, and four deterministic career-stage example curves (2×2 desktop, 1×4 phone). Opening a club's Position Race shows POS and FIXTURE DAYS captions with the gold NOW marker. Wiki rules, Design Record, Design Changelog and `C-DEV-08` match the implementation.

## Proof

| Acceptance item | Proof |
|-----------------|-------|
| Continuous dashed projection, solid history meeting gold NOW dot, Day 1 dot+dashed only, edge-safe PEAK/NOW labels, dedicated note row | `ui/components/wiki_row_chart.gd`; `tests/test_ui_wiki_row.gd` (`test_the_curve_paints_a_legend_captions_and_connected_dashes`, `test_a_short_curve_span_still_paints_a_dash_and_bends_stay_connected`, `test_the_curve_anchors_history_and_projection_at_now`, `test_the_now_label_flips_left_and_the_legend_wraps_on_a_phone`); `tests/test_wiki_development.gd` (`test_a_free_agent_notice_is_a_note_row_below_the_curve`) |
| Always-visible legend and OVR/AGE captions; 10-unit text; 156/136 curve and 116/96 spark rows | `ui/components/wiki_row_chart.gd`, `scripts/ui/wiki_body_layout.gd`; `tests/test_ui_wiki_row.gd` checks labels and reading floor |
| Y bounds cover current, potential, history and projection with ±3 padding and ≥6 span, 1..99 clamp | `scripts/ui/wiki_player_development.gd`, `scripts/sim/development/development_curve.gd`; `tests/test_wiki_development.gd` (`test_the_player_curve_bounds_cover_its_history_and_projection`) |
| Team Position Race POS / DAY 1 / FIXTURE DAYS / NOW captions and gold NOW marker | `ui/components/wiki_row_chart.gd` `_spark`; `tests/test_ui_wiki_row.gd` (`test_the_chart_rows_paint_their_axes_lines_and_notes`); desktop and compact screenshots below |
| Four deterministic sim-generated career-stage curves, 2×2 desktop / 1×4 phone, below academy PROMOTE, omitted in BY FAMILY | `scripts/sim/development/development_archetypes.gd`, `scripts/ui/wiki_player_development.gd`, `scripts/ui/wiki_body_layout.gd`; `tests/test_development_tick.gd` (5 archetype tests); `tests/test_wiki_development.gd` (`test_the_overview_shows_four_archetype_examples_after_promote`, `test_the_family_view_omits_the_archetype_examples`) |
| `C-DEV-08` registry, prose mirrors, oracle, plants, Tier C documented unblocker | `data/development_constraints.json`, `data/development_constraints.md`, `docs/development-constraints.md`, `data/constraint_ownership.json`, `data/development_plants.json`, `scripts/sim/development/development_constraints.gd`, `tools/formal/development/README.md`; `tests/test_rollover_constraints.gd` (`test_the_registry_reads_eight_predicates`, `test_the_archetype_plants_trip_the_archetype_predicate`) |
| Wiki follow-up, Design Record and Design Changelog | [Player development](../player-development), [UX — Player dashboard](../ux/player-dashboard), [UX — Team dashboard](../ux/team-dashboard), [Development constraints](../development-constraints), [DR-20261224-03](../dr-20261224-03), [Design Records](../design-records), [Design Changelog](../design-changelog) |

### Logs

```text
$ gd-tools test --timeout 300 tests/test_development_tick.gd tests/test_rollover_constraints.gd \
    tests/test_ui_wiki_body.gd tests/test_ui_wiki_row.gd tests/test_wiki_development.gd \
    tests/test_wiki_model.gd tests/test_wiki_screen.gd tests/test_wiki_season.gd
Total: 185  Passed: 185  Failed: 0  Skipped: 0  Duration: 27.92s
[OK] All 185 test(s) passed.

$ python tools/constraints/check.py --domain development --check --plants --print-summary
8 predicates, 8 with tiers, 0 deferred, 15 plants, 1 controls, 6 alloy maps

$ python tools/constraints/check.py --all --check --strict
38 registries, 419 facts, 0 pending

$ python tools/formal/alloy_check.py --model tools/formal/development/model.als \
    --broken-from data/development_plants.json
alloy: model.als clean and satisfiable; 6 broken variant(s) caught

$ python tools/lint/lint_no_comments.py
All 1333 in-scope .gd files are comment-free.

$ python tools/lint/lint_ui.py
canvas points: 180 (outside allowlist: 0; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

$ python tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 18 files (max 64), 948 churn (max 2880), 8 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

### Screenshots

Desktop 1600×900:

![Player Development Overview curve and legend](images/issue-2472-player-desktop-curve.png)

![Player Development Overview example curves](images/issue-2472-player-desktop-examples.png)

![Team Position Race desktop](images/issue-2472-team-desktop-race.png)

Compact touch 410×492 design space:

![Player Development Overview compact curve and wrapped legend](images/issue-2472-player-phone-curve.png)

![Player Development Overview compact 1x4 example curves](images/issue-2472-player-phone-examples.png)

![Team Position Race compact](images/issue-2472-team-phone-race.png)

## Notes

All issue tasks are covered by the single body PR and the wiki update. The
screenshots were captured from the real game scene (generated season seed 2472,
academy player `Y0-ENG-ARS1-02`, club `ENG-ARS1`) at desktop and compact design
spaces; the compact shots show the wrapped two-row legend and 1×4 example stack.
