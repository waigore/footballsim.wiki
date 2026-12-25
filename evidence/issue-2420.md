# Evidence — issue #2420

- Issue: https://github.com/waigore/footballsim/issues/2420 — Custom competitions: New League selection, Hub drift notice and end-to-end drive (container #2414).
- PR: [#2528](https://github.com/waigore/footballsim/pull/2528) (merged) — New League selection for attached, replacement and standalone custom competitions; Place Custom Clubs compatibility; Hub drift and Load League block notices; standalone rollover fixes; headless tier-2 drive.
- Rules: [Custom competitions](Custom-Competitions), [League setup constraints](League-setup-constraints), [UX — League season](ux/league-season).
- Platform(s) exercised: headless Godot 4.7 (CI and local), desktop capture 1600×900 and phone capture 411×914 (touch).

## Expected

Saved custom competitions appear in New League like shipped ones. Attached-below
leagues extend their country's floor selector and pull in the pyramid above;
tier-replacement leagues toggle onto their target tier and a second replacement
of the same tier is disabled; standalone leagues, cups and supercups sit under
`CUSTOM COMPETITIONS` and cascade the leagues they require. Inline warnings are
scoped by link kind: claim warnings for attached or tier-replacing leagues, a
milder dual-league congestion warning for standalone leagues.

`PLACE CUSTOM CLUBS` offers custom league slots and hides saved custom clubs
already used as competition participants with a count note, so each custom club
is used at most once per save. After creation, the competitions appear across
the Hub, Standings, Fixtures, Calendar, Search and Encyclopedia.

A missing or invalid referenced competition file blocks Load League with a red
banner naming the competition and path. Editing a referenced file after the save
started shows a dismissible Hub drift notice and leaves the save's own copy
unchanged; dismissing clears both custom club and custom competition notices.

## Screenshots

| Screen | Screenshot |
|--------|------------|
| New League with custom competitions | ![new league](images/ux-pr2528-new-league.png) |
| Place Custom Clubs | ![placement](images/ux-pr2528-league-placement.png) |
| Hub after creation | ![hub](images/ux-pr2528-league-hub.png) |
| Load League block | ![load league](images/ux-pr2528-load-league.png) |

## Proof

| Check | Result |
|-------|--------|
| `godot --headless --path . --script res://tools/e2e/custom_competitions_e2e.gd` | `CUSTOM_COMPETITIONS_E2E OK` (319 s, budget 900 s): attached Sunday Premier plus standalone City League selected in New League; two seasonal rollovers with clamped promotion/relegation; dual-league members preserved; clean reload; JSON edit shows drift notice and keeps the save copy; JSON delete blocks Load League with a named error |
| `tests/test_league_wizard_custom.gd` | floor extension, replacement once, standalone toggle, cup cascade, rows/warnings, hidden note, placement hide/slots, layout |
| `tests/test_league_membership.gd` / `tests/test_league_season.gd` | standalone custom league keeps members across promotions/relegations and builds Season 2 fixtures |
| `gd-tools test --coverage` (wizard, placement, setup, membership, season) | 90/90 passed; local patch coverage 88% (gate 80%) |
| `tools/e2e/custom_competitions_e2e.gd` in tier 2 | `custom-competitions-e2e` job added to `.github/workflows/tier2.yml` and `sticky.needs` |
| Static lints | `lint_arch`, `lint_no_comments`, `lint_dupes`, `lint_docs_words`, `lint_pr_size --estimate`, `select_impacted_tests --check-complete` |
| CI on PR #2528 | `static-lints`, `constraints-lint`, `tests-plan`, `build`, `ai-bench-report`, `ux-vlm`, `tests shard 1/2`, `tests shard 2/2`, `e2e-smoke`, `tests` green |
| Formal | Existing `C-SETUP-13` / `C-SETUP-14` plants and Python oracle cover the install pyramid, club uniqueness, rollover conservation and clean/drift/block load; the drive is the end-to-end proof |

## Notes

- `C-ELIG-09` and one `C-PRIZE-01` debug assertions also fire on a plain England
  National League baseline on `main`; they do not stop the drive and are not
  introduced here.
- Wiki updated: [Custom competitions](Custom-Competitions) (Choosing in New
  League), [UX — League season](ux/league-season) (New League, Place Custom
  Clubs, Load League block and Hub drift notice), [League setup
  constraints](League-setup-constraints).
