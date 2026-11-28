# Issue #512 — UI architecture: Controls, reactive bus, Theme, CI

Container #512 and its five workstreams: #513 bus, #514 Controls, #515 Theme,
#516 lint, #517 docs.

## Expected outcome

- Non-match player-facing chrome is a Godot Control tree built from reusable
  widgets under `ui/components/`; the same screens stay playable at 1600x900 and
  on a phone.
- State lives in `scripts/ui/state/` objects carried by `UiBus`; an open hub
  follows `LeagueSeason.state_changed` / `match_recorded` without a manual
  refresh.
- `ui/themes/footballsim.tres` is the only palette; `*_chrome.gd` adapt it.
- Custom paint survives only in the HUD, the pitch and the pre-match pitch.
- `tools/lint_ui.py` fails a PR for new paint outside the allowlist, a palette
  fork, a pull-only season view, or a total canvas score over the fixed budget.

## Design

[DR-20261128-37](dr-20261128-37) — Chrome is Controls; the HUD and pitch paint.

## Status

| Workstream | Issue | State |
|------------|-------|-------|
| Design record + REQ/RUB | #517 | this page |
| Theme source of truth | #515 | pending |
| Reactive bus + state | #513 | pending |
| Controls + widgets | #514 | pending |
| arch-lint gates | #516 | pending |

## How it is checked

- `python tools/lint_ui.py` — allowlist, palette, reactivity and the fixed
  canvas budget.
- `python tools/lint_arch.py` — existing P3/P1 gates unchanged.
- gd-tools tier 1 impacted suites, plus the `ux-vlm` desk screenshots for every
  screen the migration touches.
- Manual: one desktop pass and one phone pass over the menu, settings, confirm,
  fixture picker, pre-match briefing, league hub and encyclopedia.
