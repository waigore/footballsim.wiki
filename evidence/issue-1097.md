# Issue #1097 — Global entity search

| Field | Value |
|-------|-------|
| **Issue** | [#1097](https://github.com/waigore/footballsim/issues/1097) (children #1098, #1099) |
| **Design** | [DR-20261204-02](dr-20261204-02) |
| **Status** | implemented; code PRs pending |

## Expected outcome

A player types part of a club, player, manager, league or cup in the top bar of any
season sheet or in the encyclopedia and gets at most eight ranked rows; the row
they choose opens that entity's encyclopedia page, and `BACK` returns to the sheet
exactly where it was left. `club:` / `team:`, `player:`, `manager:`, `league:` and
`cup:` filter the type, as do the `ALL` + five type chips. `/` and `Ctrl`/`Cmd`+`K`
take the field; `Esc` steps close-list → blur → the sheet's own back. On a phone the
field is a 44-unit magnifier door in the header and opens in its own band.

## Screenshots

| Pose | Image |
|------|-------|
| Desktop hub, field with the query `manchest` and its list | ![hub list](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1097-search-hub-list.png) |
| Desktop hub, field idle | ![hub idle](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1097-search-hub-idle.png) |
| Phone hub, magnifier door only (no field in the band) | ![phone door](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1097-search-phone-door.png) |
| Phone hub, field opened in its own band with the query `ars` | ![phone list](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1097-search-phone-list.png) |
| Encyclopedia top bar with its own field | ![wiki](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1097-search-wiki.png) |

Measured geometry at 1600×900 (desktop hub): field `P(612, 14) S(320, 30)`, list
`P(612, 48) S(320, 116)`, two Manchester rows. Phone design viewport 730.7×411:
magnifier door `P(182, 6) S(44, 44)`, field-on-demand full-width at `y = 64`,
list `P(24, 112) S(682.7, 248)`. Encyclopedia 1600×900: field `P(648, 14)
S(320, 30)`, clear of `‹ BACK`, `FOLLOW` and `✕`.

## Checks

`tests/test_entity_search.gd` (14) and `tests/test_league_search.gd` (16) prove
every named check in DR-20261204-02. Measured on this machine (macOS, native):
corpus build cold 165 ms / warm 110 ms over 18,132 rows; 12 keystrokes 62 ms,
5.2 ms per keystroke with no database query (write stamp unchanged).

## Platforms exercised

- Desktop (1600×900), native macOS.
- Phone-scale design viewport (730.7×411) via `ui_scale`.
- Not yet: a physical Android/iOS device.

## Regression note

`tests/test_season_rollover.gd` fails three cases on this branch **and identically
on untouched `origin/main` (f860f128)** — verified in a throwaway worktree. Not
caused by this change.
