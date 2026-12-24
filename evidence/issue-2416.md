# Evidence — issue #2416

- Issue: https://github.com/waigore/footballsim/issues/2416 — custom competition setups, part 2: competition-rules-driven pyramid, swap, split, promedio, zone and cup registries (container #2414).
- PRs (merged):
  - [#2436](https://github.com/waigore/footballsim/pull/2436) — `LeaguePyramidLinks` registry (shipped chains plus each league's `link`), `LeagueRulesStore.declared` / `shipped`.
  - [#2440](https://github.com/waigore/footballsim/pull/2440) — direct swaps derived from tier rules; constraint `C-GEOM-24`.
  - [#2448](https://github.com/waigore/footballsim/pull/2448) — rule-driven mid-season splits (`RulesSplit`, `split_lock_<id>` locks).
  - [#2452](https://github.com/waigore/footballsim/pull/2452) — promedio relegation, zoned and two-half schedules from rules.
  - [#2456](https://github.com/waigore/footballsim/pull/2456) — cup entrant sources (`CupEntrantSources`).
  - [#2462](https://github.com/waigore/footballsim/pull/2462) — constraints `C-GEOM-25` (rule-driven splits) and `C-GEOM-26` (sourced cups).
- Rules: [Custom competitions](Custom-Competitions#in-a-save), [Multi-season](multi-season), [Season geometry constraints](Season-geometry-constraints); decision [DR-20261224-02](dr-20261224-02).
- Platform(s) exercised: headless Godot 4.7 (CI and local); data and sim modules only, shared by desktop and mobile, no UI in this sub-issue.

## Expected

Shipped pyramids, swaps, splits, promedio, zones and cups behave exactly as
before, now read from competition rules. A league or cup the game does not ship
can join a pyramid (standalone, below the bottom tier, replacing a tier, or
under another custom league), split its table, relegate by promedio, play zones
and fill its cup rounds from six source kinds, with no new hardcoded ids.

## Proof

| Check | Result |
|-------|--------|
| Shipped equivalence | derived direct swaps equal the legacy eight pairs; SPL, GSL, CZ1, ABL and KL1 splits rebuild the same pre-split fixture counts, bands and legs from rules (`tests/test_rules_split.gd`); APD promedio and zones read from rules (`tests/test_promedio_rules.gd`); shipped cups own no entrant sources |
| Custom split (`tests/test_rules_split.gd`) | a 12-club custom league splits after 22 rounds into bands of 4: 36 post-split fixtures, all in-band, points halved, settled once |
| Custom promedio (`tests/test_promedio_rules.gd`) | relegates annual bottom, promedio bottom (with priors) and the next annual club up to `relegation_places` 3; zoned build 60 fixtures, halves 72 |
| Custom cup (`tests/test_cup_entrant_sources.gd`, `tests/test_sourced_cup_geometry.gd`) | six source kinds resolve with no double entry (R2 12, R1 29); cup winner and fallback; live save activates, rebuilds a 14-club pool and goes dark when switched off |
| Formal | `C-GEOM-24/25/26` in registry JSON + md mirror; plants `pyramid_link_refused`, `rules_split_cross_band`, `sourced_cup_outsider` caught; 80-round seeded fuzz per predicate agrees with the oracle; Alloy model clean, 16 broken variants caught; constraints lint: all 38 domains pass |
| Patch coverage (local / CI) | #2452 97%, #2456 95%, #2462 91% (gate 80%) |
| CI | all required checks green on every PR before auto-merge |

## Seams for #2417

`competition.rules["link"]` (pyramid), split and promedio keys in league rules,
`competition.rules["entrant_sources"]` (cups), `club_zone` and `promedio_prior`
rows, `LeaguePyramidLinks` overlay and cache reset.

## Notes

- Left for later: split labels for custom leagues in the league table view;
  promedio history is seed-only (not accumulated at rollover); cup round tiers
  for custom leagues still use the shipped tier lookup.

### Merged

All six PRs merged: https://github.com/waigore/footballsim/pull/2436, https://github.com/waigore/footballsim/pull/2440, https://github.com/waigore/footballsim/pull/2448, https://github.com/waigore/footballsim/pull/2452, https://github.com/waigore/footballsim/pull/2456, https://github.com/waigore/footballsim/pull/2462.
