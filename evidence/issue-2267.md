# Evidence — issue #2267 (container)

- Issue: https://github.com/waigore/footballsim/issues/2267 — custom clubs: author a club outside any save, then place it into a new league in place of a real club.
- Sub-issues and evidence:

| Sub-issue | Scope | PRs (merged) | Evidence |
|---|---|---|---|
| #2268 | JSON file format, `user://custom_clubs/` store, validation, C-SETUP-06 | #2277 | [evidence/issue-2268](evidence/issue-2268) |
| #2269 | Stature defaults, manager presets, squad generator, C-SETUP-07 | #2278 | [evidence/issue-2269](evidence/issue-2269) |
| #2270 | Main menu door, list screen, 9-step creator/editor wizard | #2296, #2306 | [evidence/issue-2270](evidence/issue-2270) |
| #2271 | Placement step, save rewrite, load checks, C-SETUP-08..10, tier-2 E2E | #2310, #2302, #2312 | [evidence/issue-2271](evidence/issue-2271) |

- Platform(s) exercised: desktop 1600×900, phone landscape 913×411, phone portrait 411×914.

## Expected

Players build custom clubs from the main menu without touching JSON, files live in the user profile and survive game updates, New League lets each custom club replace one real club while keeping the league structure, and saves that use custom clubs load safely (blocked when the file is gone, drift notice when edited). Rules are in the wiki and proved by the league setup constraint registry.

## Proof

### Formal verification (main @ d15f0060)

```text
$ python3 tools/constraints/domain_league_setup.py --check --print-summary
10 predicates, 10 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python3 tools/constraints/domain_league_setup.py --prove --print-summary
proved 30 plants over 22 chains and 3 region(s)
```

C-SETUP-06 (file schema), C-SETUP-07 (stature + generator), C-SETUP-08 (placement), C-SETUP-09 (excision), C-SETUP-10 (load checks): each has Tier A oracle scans and Tier B seeded fuzz.

### End to end

`tools/e2e/custom_clubs_e2e.gd` (tier-2 job `custom-clubs-e2e`) authors a club, places it over `ENG-ARS1`, simulates league and cup matches, reloads, shows drift and blocks a missing file — `CUSTOM_CLUBS_E2E OK`. The UI robot walks the list, wizard and placement step on all three viewports — `UI_ROBOT OK visited=29/33 findings=0`.

## Wiki

[Custom clubs](custom-clubs), [League setup constraints](League-setup-constraints), [UX main menu](ux/main-menu), [UX league season](ux/league-season), [DR-20261222-04](dr-20261222-04), [Design changelog](design-changelog).
