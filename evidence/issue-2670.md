# Evidence — issue #2670

- Issue: https://github.com/waigore/footballsim/issues/2670
- PRs: https://github.com/waigore/footballsim/pull/2672 (merged `84f33eb8`), https://github.com/waigore/footballsim/pull/2674 (merged `79b4cc13`), https://github.com/waigore/footballsim/pull/2675 (merged `c90a0902`)
- Platform(s) exercised: headless Godot 4.7.2 (local); GitHub Actions tier-2 runs on the fix branches and on `main`; `python tools/ux_vlm/test_catalogue.py`

## Expected

The scheduled tier-2 gate on `main` is green again: all eight `tests-full`
shards, the merged 90% `coverage-gate`, `alloy (season_geometry)` and
`ux-vlm-catalogue` pass.

## Proof

### Source failure

Run: https://github.com/waigore/footballsim/actions/runs/51962484239
Failed jobs: `tests-full shard 3/8`, `tests-full shard 5/8`,
`alloy (season_geometry)`, `ux-vlm-catalogue`; `coverage-gate` skipped.

```text
tests-full shard 3/8:
SSL/SCL rules.tiebreak_order: unknown token "h2h_away_games"
test_wiki_model.test_all_seeded_clubs_meet_palette_bounds_and_envelope_counts:
expected 2,387 seeded clubs (actual 2447)

tests-full shard 5/8:
test_conditions_constraints.test_every_family_shares_one_count:
season_geometry counted 29 predicates, not 28
test_conditions_constraints.test_one_domain_base_reports_under_its_slug:
expected 28, actual 29

alloy (season_geometry):
Syntax error in tools/formal/season_geometry/model.als (C_GEOM_* commands)

ux-vlm-catalogue:
FAIL spacing: missing rubric result from model (match-hud-hidden)
```

### Fix (PR #2672, merged `84f33eb8`)

- Accept `h2h_away_games` in the custom-competition tiebreak token list.
- Sync the season-geometry predicate count (29) and seeded club count (2,447)
  with the Swiss seed and `C-GEOM-28`.
- Scope `SwissRef` on every Alloy command so `alloy (season_geometry)` runs.
- Retry once when the UX VLM grader omits a rubric row, still failing closed.

### Tier-2 on the PR #2672 branch

Run: https://github.com/waigore/footballsim/actions/runs/51973972695 — success.

```text
All tests-full shards 1-8 passed
coverage-gate passed (91.3% lines, 90.3% branches; threshold 90%)
alloy (season_geometry) passed
ux-vlm-catalogue passed
```

### Post-merge main run

Run: https://github.com/waigore/footballsim/actions/runs/51981233016 on `main` `84f33eb8`.

```text
tests-full shards 1-8: success
coverage-gate: success (merged 91.3% lines, 90.3% branches; threshold 90%)
alloy (season_geometry): success
53 jobs passed, 1 failed: ux-vlm-catalogue
```

The one failure was a flaky VLM grade on `league-conmebol`:
`FAIL cta: Primary action 'CONTINUE' is not clearly visible.` The captured
screenshot (`ux-vlm-failures` artifact) shows the yellow CONTINUE button
top-right, and the same screen passed in run 51973972695.

### UX VLM retry hardening (PR #2674 merged `79b4cc13`, PR #2675 merged `c90a0902`)

Remaining `ux-vlm-catalogue` failure after PR #2674:

```text
Run: https://github.com/waigore/footballsim/actions/runs/51984007115
FAIL overflow/contrast/clipping/spacing/density/pitch-action: missing rubric result from model
FAIL cta: Primary action 'CONTINUE' is not clearly visible.
```

The retry prompt named only the failed `cta` row, so the grader replied with
just that row and left the other rubrics missing. PR #2675 names every rubric
id in the retry prompt and keeps the first complete grade when a retry comes
back incomplete.

Local verification:

```text
$ python tools/ux_vlm/test_catalogue.py
test_catalogue: OK

$ python tools/ux_vlm/check_screens.py --mode live --shots-dir shots/ux_vlm \
    --fail-file .gd-tools/ux_vlm_failures.json      # gpt-4o-mini, CI shots
All screens passed. Elapsed: 57.6s for 37 image(s)

$ python tools/lint/lint_docs_words.py
All 41 docs ≤ 500 words.

$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1126 .gd files, 4 hubs)
```

### Tier-2 on the PR #2675 branch

Run: https://github.com/waigore/footballsim/actions/runs/51986952390 on `main`
tree `c90a0902` — success (53 jobs passed, 0 failed).

```text
tests-full shards 1-8: success
coverage-gate: success (merged 91.3% lines, 90.3% branches; threshold 90%)
alloy (season_geometry): success
ux-vlm-catalogue: success
```

## Notes

- PR #2672 cleared the failing Godot suites, Alloy model and the dropped UX
  VLM rubric row.
- PRs #2674 and #2675 harden the UX VLM grader against a flaky failed row
  without weakening the rubric (a persistent fail stays failed).
- All fix PRs are merged; ready for review.
