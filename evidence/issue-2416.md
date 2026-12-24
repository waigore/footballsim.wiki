# Evidence — issue #2416

- Issue: https://github.com/waigore/footballsim/issues/2416 — custom competition setups, part 2: competition-rules-driven pyramid, swap, split, promedio, zone and cup registries (container #2414).
- PRs (merged):
  - [#2436](https://github.com/waigore/footballsim/pull/2436) — `LeaguePyramidLinks` registry (shipped chains plus each league's `link`), `LeagueRulesStore.declared` / `shipped`.
  - [#2440](https://github.com/waigore/footballsim/pull/2440) — direct swaps derived from tier rules; constraint `C-GEOM-24`.
  - [#2448](https://github.com/waigore/footballsim/pull/2448) — rule-driven mid-season splits (`RulesSplit`, `split_lock_<id>` locks).
  - [#2452](https://github.com/waigore/footballsim/pull/2452) — promedio relegation, zoned and two-half schedules from rules.
  - [#2456](https://github.com/waigore/footballsim/pull/2456) — cup entrant sources (`CupEntrantSources`).
  - [#2462](https://github.com/waigore/footballsim/pull/2462) — constraints `C-GEOM-25` (rule-driven splits) and `C-GEOM-26` (sourced cups).
  - [#2467](https://github.com/waigore/footballsim/pull/2467) — `C-GEOM-25` now proves halved/full split points carryover; plant and Alloy `SplitCarry` law.
  - [#2468](https://github.com/waigore/footballsim/pull/2468) — cup tier ranks and active cup lists read the pyramid chain and entrant sources, not fixed maps.
  - [#2475](https://github.com/waigore/footballsim/pull/2475) — all ten playoff/barrage/ladder formats and the relegation tie resolve their adjacent tiers generically.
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
| Custom play-offs and tie (`tests/test_portugal_pyramid.gd`, `tests/test_german_relegation.gd`) | relabelled custom pairs run the Portugal two-leg play-off bracket and the relegation tie; `LeagueRelegation`/`LeaguePromotion` pick the pair, apply the swap and land clubs in the custom tiers |
| Cup tiers and active lists (`tests/test_league_cups.gd`) | cup hosting tiers read the pyramid chain; a sourced custom cup joins `LeagueCup.active_ids` while switched-off countries and cups stay dark |
| Split carryover (`tests/test_rules_split.gd`) | full and halved splits prove the rounded-up half delta, catch a wrong delta and a phantom delta, and fuzz 80 seeded split shapes |
| Formal | `C-GEOM-24/25/26` in registry JSON + md mirror; plants `pyramid_link_refused`, `rules_split_cross_band`, `rules_split_bad_carry`, `sourced_cup_outsider` caught; 80-round seeded fuzz per predicate agrees with the oracle; Alloy model clean, 18 broken variants caught; constraints lint passes |
| Patch coverage (local / CI) | #2452 97%, #2456 95%, #2462 91% (gate 80%); #2467/#2468/#2475 green on CI |
| CI | all required checks green on every PR before auto-merge; all nine PRs merged |

## Seams for #2417

`competition.rules["link"]` (pyramid), split and promedio keys in league rules,
`competition.rules["entrant_sources"]` (cups), `club_zone` and `promedio_prior`
rows, `LeaguePyramidLinks` overlay and cache reset.

## Notes

- Every implemented play-off, barrage and ladder format now resolves its
  adjacent tiers from the pyramid registry, and the relegation tie picks its
  pair from rules rather than BL/BL2 codes. Shipped-only rule-law constraints
  (Japan, Korea, ladder laws) stay scoped to shipped tiers so custom formats
  are not forced into shipped dimensions.
- Split points-carryover math is verified by `C-GEOM-25` for both full and
  halved modes, including a planted wrong carry and the Alloy `SplitCarry` law.
- Cup tiers follow the resolved pyramid chain and active cups follow entrant
  sources or their country's chain.
- Remaining non-rules UI note: split labels for custom leagues in the league
  table view and promedio history accumulation at rollover were tracked outside
  these engine gaps.
