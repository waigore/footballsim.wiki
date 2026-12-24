# Evidence — issue #2474

- Issue: https://github.com/waigore/footballsim/issues/2474 (sub-issue of #2472)
- PR: https://github.com/waigore/footballsim/pull/2479 (merged)
- Platform(s) exercised: desktop 1600×900 and compact touch 410×492; headless sim tests; Godot 4.7.2

## Expected

Four named archetype diagrams render on the DEVELOPMENT page on desktop and
mobile, are identical across runs, come from a UI-free sim module running the
real `DevelopmentCurve.project` + `FCRatings.card` pipeline, and `C-DEV-08` is
registered with Tier A + Tier B checks and a documented Tier C unblocker.

## Proof

- `scripts/sim/development/development_archetypes.gd` holds four fixed `CM`
  presets (Wonderkid, Average Starter, Late Bloomer, Declining Veteran), splits
  points at each NOW age, derives every OVR through `FCRatings.card`, bounds the
  chart, and caches the computed curves once.
- `scripts/ui/wiki_player_development.gd` appends `EXAMPLE CURVES` on OVERVIEW
  only (omitted in BY FAMILY) after any academy `PROMOTE` door; desktop 2×2 and
  compact 1×4 layout come from `WikiBodyLayout`.
- `C-DEV-08` is in `data/development_constraints.json`, prose mirrors, ownership
  map, oracle scope `archetypes`, and four seeded plants in
  `data/development_plants.json`. Tier C Alloy stays deferred with the
  `ArchetypeExample` signature unblocker in the model README and model comment.
- Tests: `tests/test_development_tick.gd` adds five archetype tests;
  `tests/test_rollover_constraints.gd` adds the archetype plant test;
  `tests/test_wiki_development.gd` adds the Overview/FAMILY placement tests. All
  185 impacted tests pass (log on [evidence/issue-2472](issue-2472)).
- Checks: development constraints `8 predicates, 8 with tiers, 0 deferred, 15
  plants, 1 controls, 6 alloy maps`; cross-domain `38 registries, 419 facts, 0
  pending`; Alloy clean with 6 broken variants caught.
- Screenshots: [desktop examples](images/issue-2472-player-desktop-examples.png),
  [compact 1×4 examples](images/issue-2472-player-phone-examples.png).
- Wiki follow-up: [Player development](../player-development),
  [Development constraints](../development-constraints), [DR-20261224-03](../dr-20261224-03).

## Notes

The example cards reuse the main curve legend from #2473.
