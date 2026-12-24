# Evidence — issue #2415

- Issue: https://github.com/waigore/footballsim/issues/2415 — custom competition setups, part 1: versioned format, validation, templates, shipped example and profile store (container #2414).
- PRs (merged):
  - [#2435](https://github.com/waigore/footballsim/pull/2435) — file schema, validation, catalogue, example file and constraint `C-SETUP-11`.
  - [#2437](https://github.com/waigore/footballsim/pull/2437) — profile store, templates and deterministic defaults.
- Rules: [Custom competitions](Custom-Competitions); decision [DR-20261224-01](dr-20261224-01).
- Platform(s) exercised: headless Godot 4.7 (CI and local); data and sim modules only, shared by desktop and mobile, no UI in this sub-issue.

## Expected

A custom league, cup or supercup can be saved as a versioned JSON file in the
player's profile and read back with the same fingerprint. Invalid files are
refused with errors that name the bad field, and broken files are listed apart
from valid ones. Every shipped league, cup and supercup copies into a valid
draft. `C-SETUP-11` catches each planted breakage and lets both controls pass.

## Proof

| Check | Result |
|-------|--------|
| CI `tests`, PR #2435 | 6 impacted suites, **121 tests passed**; patch coverage **93%** (gate 80%) |
| CI `tests`, PR #2437 | 9 impacted suites, **98 tests passed**; patch coverage **96%** (gate 80%) |
| CI `static-lints`, `constraints-lint`, `build`, `e2e-smoke`, `ux-vlm`, `ai-bench-report` | green on both PRs |
| `python tools/constraints/domain_league_setup.py --prove` | `proved 42 plants over 25 chains and 3 region(s)`: 10 new `C-SETUP-11` plants that must break and 2 controls that must pass |
| `python tools/constraints/check.py --all --check` | `37 registries, 407 facts, 0 pending` |
| `tests/test_custom_competition_templates.gd` | every playable shipped competition (more than 80) templates to a valid standalone draft; FA Cup and Community Shield drafts are topped up with generated clubs when the stub pool and pyramid are removed |
| `tests/test_custom_competition_schema.gd` | each league, cup, entrant-source and participant rule reports its field; seeded fuzz (seed 2415, 40 rounds) breaks or keeps `C-SETUP-11` as expected |
| `tests/test_custom_competition_store.gd` | write then read keeps the fingerprint; corrupt, empty and misnamed files are listed apart; a child league turns invalid when its saved parent is deleted; Duplicate gives inline clubs and players new ids |

## Notes

- Using custom competitions in a new save, and runtime clamping of mismatched
  promotion and relegation counts, are later sub-issues of #2414 (#2416, #2417).
