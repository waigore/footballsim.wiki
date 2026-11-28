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
- `ui/themes/footballsim.tres` is the only palette; the surviving chrome helpers
  read it, and the canvas constants are generated from it.
- Custom paint survives only in the HUD, the pitch and the pre-match pitch.
- `tools/lint_ui.py` fails a PR for new painted chrome, a palette fork, a manual
  hit-rect registry, a pull-only season view, or a total canvas score over the
  fixed budget.

## Design

[DR-20261128-37](dr-20261128-37) — Chrome is Controls; the HUD and pitch paint.

## Status

| Workstream | Issue | State | Evidence |
|------------|-------|-------|----------|
| Design record + REQ/RUB | #517 | **merged** (#518) | [dr-20261128-37](dr-20261128-37) |
| Theme source of truth | #515 | merged (#528); the encyclopedia and picker follow (#537) | [theme frames](#theme-frames) |
| Reactive bus + state | #513 | merged (#530): bus, hub state bag, season subscription. Host ports and the other screens remain | `test_ui_state.gd` |
| Controls + widgets | #514 | open — `ui/components/` and the per-screen Control trees | — |
| arch-lint gates | #516 | merged (#536): canvas/palette/hit-rect/reactive rules. The 180 ceiling flips to enforced with #514 | `canvas points: 294 total, 127 outside the allowlist` |

## Theme frames

1600x900, macOS arm64, `tools/theme_shots.gd`:

- [main menu](evidence/images/ui-arch-20261128-main-menu-1600.png)
- [settings](evidence/images/ui-arch-20261128-settings-1600.png)
- [quit confirm](evidence/images/ui-arch-20261128-quit-confirm-1600.png)
- [fixture picker](evidence/images/ui-arch-20261128-fixture-picker-1600.png)
- [pre-match briefing](evidence/images/ui-arch-20261128-pre-match-1600.png)
- [league hub](evidence/images/ui-arch-20261128-league-hub-1600.png)
- [league table](evidence/images/ui-arch-20261128-league-table-1600.png)
- [league calendar](evidence/images/ui-arch-20261128-league-calendar-1600.png)
- [encyclopedia](evidence/images/ui-arch-20261128-encyclopedia-1600.png)
- [match HUD](evidence/images/ui-arch-20261128-match-hud-1600.png)
- [match HUD hidden](evidence/images/ui-arch-20261128-match-hud-hidden-1600.png)
- [picker on the shared palette](evidence/images/ui-arch-wiki-20261128-fixture-picker-1600.png)
- [encyclopedia on the shared palette](evidence/images/ui-arch-wiki-20261128-encyclopedia-1600.png)

## What is left

- #514: the Control trees and `ui/components/` widgets; each screen's layout
  tests move to node geometry, which is why it lands per screen.
- #513 remainder: the wiki and shell surfaces onto the bus, and a narrow host
  port instead of `game.*` reach-ins.
- #516 remainder: flip the recorded 180 ceiling from printed to enforced once
  the allowlist is the only painted chrome.
