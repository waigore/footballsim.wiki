# Evidence — issue #1414

- Issue: https://github.com/waigore/footballsim/issues/1414
- PR: https://github.com/waigore/footballsim/pull/1463
- Platform(s) exercised: macOS headless (Godot 4.7.2), GitHub Actions (Linux)

## Expected

On a phone, a tap on the header magnifier between `NAV` and the primary door
opens the global search field on every season sheet (TABLES, STATS, CUPS and
the match-detail screen included). The door already answered a direct
`SearchPress` call; the press had to reach it.

## Proof

`LeagueScreenInput.button_at` now consults the search overlay's own doors when
the phone magnifier is the shown lane, before the drawer, pinned list and body
fall-throughs. `SearchOverlay.doors()` still gates the door on `visible`.

Tests: the phone door test now asserts `screen.button_at(door_centre)` returns
`search:door` and that the routed press opens the field; a second test repeats
the tap on HUB, TABLES and STATS. Tier-1: 11 impacted suites, 384 passed (the
search suites included).

Live capture from the PR:
[league hub](images/ux-pr1463-league-hub.png).

## Status

Merged in #1463. Tier-1 checks on the squash merge: `static-lints`,
`constraints-lint`, `build`, `tests`, `e2e-smoke` and `ux-vlm` all pass.
