# League setup constraints

Season-setup's named invariants. The machine view is
`data/league_setup_constraints.json`; this page mirrors the repo page of the
same name, so both move in the same change.

The New League wizard chooses one **floor** per nation: the lowest league
simulated, which includes every league above it. Region grouping, the floor
map and the create payload are all derived from data, so a mistake there is a
data error, not a drawing error. Setup has no settle or rollover commit, so
these predicates are proved by the registry lint and the unit proofs in the
wizard suites; the save-isolation and simulated-valuation rule (`C-SETUP-12`)
also runs through the `save_isolation` oracle scope.

A floor means exactly `LeagueTiers.close_up` of that league: the chosen tier
and every tier above it, in published order. Cups follow the nation, never a
single competition, so a nation whose floor is `NOT IN THIS SAVE` runs no cups
even while its old choice is remembered. A saved custom competition may extend
a nation's floor list (attached below a bottom tier) or appear under
`CUSTOM COMPETITIONS` (standalone, replacement, cup or supercup); selecting one
still follows C-SETUP-02, C-SETUP-03 and C-SETUP-13, and
[Custom competitions](Custom-Competitions) describes the flow.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-SETUP-01 | Every seeded country appears in exactly one region, and no country is listed twice. | A |
| C-SETUP-02 | A create payload's competitions equal the close-up of the chosen floors, so a floor means that league and every league above it. | A |
| C-SETUP-03 | Cups run only for a nation whose floor is set, and a create payload carries at least one competition. | A |
| C-SETUP-04 | The Season Start default equals south_america if and only if active South American domestic tiers strictly outnumber active European tiers; europe on a tie or when Europe has more; an explicit override is always honoured. | A, B |
| C-SETUP-05 | Every region's continental toggle is live if and only if at least one nation in that region has a floor set, and it adds only that region's continental competitions. | A, B |
| C-SETUP-06 | Every valid custom club file has a unique UUID v4 id matching its file name, the custom club format and a supported version (version 2 files carry no finance_overrides key, while version 1 files stay readable with finance_overrides stripped in memory), optional colours.away_kits holding 0 to 3 kit objects with valid hex shirt and shorts and an optional supported pattern (defaulting to solid), 18 to 35 players with at least 2 goalkeepers, unique shirt numbers 1 to 99, canonical roles, ages 16 to 42, heights 160 to 210 cm and sub-stats 1 to 99. | A, B |
| C-SETUP-07 | Stature default finances sit inside the target competition's revenue formula at the smallest and largest seeded capacity, academy defaults are 1 to 5 and never drop as stature rises, target squad strength stays within 45 to 92 and never drops as stature rises, the stature table carries no hardcoded preview block, and finance overrides are read only from the placement slot, applied last, verbatim, while any club-file overrides are ignored. | A, B |
| C-SETUP-08 | Custom club placement keeps every competition's club count, places each custom club and replaces each slot at most once, only replaces non-stub clubs in the save's active domestic leagues, and validates optional finance overrides bounds (whole pounds 0 to 1000000000000; reputation 1 to 99). | A, B |
| C-SETUP-09 | After the placement rewrite no player of a replaced club, nor any of their live simulated stat, archive, history or form rows, remains in the save, and each replaced slot is seated and contracted only to its custom manager. | A, B |
| C-SETUP-10 | Every save_meta custom_clubs entry resolves to a readable, schema-valid file with a matching id and supported version before load succeeds; a missing or invalid file blocks the load with an error naming the club, and fingerprint drift only raises a notice without changing the save. | A, B |
| C-SETUP-11 | Every custom competition file has a unique UUID v4 id matching its file name, the custom competition format and a supported version, a known kind, identity, link mode and parent (a bottom shipped tier or an acyclic saved custom league), zero promotion places with no league above and zero relegation, playoff and playout places with no league below, continental places only when it replaces a shipped tier, a participant list matching the league size with each club listed once and only shipped clubs claimed, optional finance overrides only on custom or inline club slots and within bounds (whole pounds 0 to 1000000000000; reputation 1 to 99), and cup rounds that pair every club down to a single final. | A, B |
| C-SETUP-12 | Every created or migrated league save contains none of the real-world snapshot or unbound sandbox tables (season_stat, career_stat, table_row, fixture, sim_player_stat, sim_club_stat) and none of the snapshot provenance metadata keys (snapshot_date, source, ratings_source); in a bound save, market valuation's form multiplier reads only the save's simulated season stats and returns 1.0 when simulated appearances are zero. | A, B |
| C-SETUP-13 | Selected custom competitions install as a valid dynamic pyramid: no custom parent link loops, at most one custom league attaches below any parent and at most one replaces any shipped tier, an attach parent is not replaced in the same save, every active boundary pair involving a custom league clamps promotion and relegation to the same smaller count, each club is claimed by at most one active league (standalone dual membership is allowed) and each saved custom club is used at most once across competitions and placements, and season rollover preserves every active league's club count. | A, B |
| C-SETUP-14 | Every save_meta custom_competitions entry resolves to a readable, schema-valid file with a matching id and supported version before load succeeds; a missing or invalid file blocks the load with an error naming the competition, fingerprint drift only raises a notice without changing the save, and loading never mutates it. | A, B |

## Checker

```bash
python tools/constraints/domain_league_setup.py --check --print-summary
python tools/constraints/domain_league_setup.py --plants --print-summary
python tools/constraints/domain_league_setup.py --prove --print-summary
python tools/constraints/domain_league_setup.py --oracle scripts/sim/league/league_setup_constraints.gd
```

`--prove` runs the shipped predicates over the shipped `data/league_regions.json`
and every plant override, so a plant that should be caught must be caught and
the clean seed must stay green. The GDScript oracle carries the same rules for
the editor and the wizard; the wizard suites prove the payload rule and the
`save_isolation` plants prove the save boundary.

Decisions: [DR-20261203-10](dr-20261203-10); custom clubs
(C-SETUP-06 to C-SETUP-10) [DR-20261222-04](dr-20261222-04) and [DR-20261225-04](dr-20261225-04), see [Custom clubs](custom-clubs);
custom competitions (C-SETUP-11) [DR-20261224-01](dr-20261224-01), see
[Custom competitions](Custom-Competitions); save isolation and simulated
valuation (C-SETUP-12) [DR-20261224-04](dr-20261224-04), see [Season](season).

## For agents

- Registry: `data/league_setup_constraints.json`; mirror: this page.
- Tier A: `LeagueSetupConstraints.scan("league_setup", payload)`; custom club
  files use `scan("custom_club", {"custom_clubs": [{file, doc}]})`.
- Tier B: `tests/test_league_floors.gd` (round-trip every chain), the wizard
  suites, and the seeded file mutations in `tests/test_custom_club_store.gd`.
- `--prove` also patches `data/custom_club_example.json` with each custom club
  plant; every patch must break C-SETUP-06 and the unknown-key control must not.
- C-SETUP-07: `scan("custom_club", {"stature_cases": [...]})`; each case carries
  its placement `overrides` (club-file overrides are ignored); `--prove` checks
  `data/custom_club_statures.json` against the seeded capacity range, academy and
  squad-strength monotonicity and the absence of a `preview` block, and
  `tests/test_custom_club_stature.gd` fuzzes stature, capacity and placement overrides.
- C-SETUP-06/08/11 plants cover version 2 `finance_overrides` refusal, legacy
  version 1 controls, optional `colours.away_kits` schema (non-list, >3,
  non-object, bad hex, bad pattern and valid 0–3 controls), placement override
  bounds and competition slot override bounds.
- C-SETUP-08..10: `scan("custom_club", {"placement_cases": [...], "excision":
  {...}, "load_cases": [...]})`; the Python mirror runs them under `--prove`, and
  `tests/test_custom_club_placement.gd` fuzzes 64 placement sets and 24 file
  states over a real created save.
- C-SETUP-13: New League selection, Place Custom Clubs use-once and rollover
  conservation are exercised by `tests/test_league_wizard_custom.gd`,
  `tests/test_league_membership.gd`, `tests/test_league_season.gd` and the
  tier-2 `tools/e2e/custom_competitions_e2e.gd` drive.
- C-SETUP-12: `scan("save_isolation", {"save_isolation": {"tables": [...],
  "meta": [...]}, "valuation_cases": [...]})`; `--prove` runs the snapshot-table,
  snapshot-metadata, real-world-form and clean-save plants in
  `data/league_setup_plants.json`, and `tests/test_league_save.gd` plus
  `tests/test_save_isolation.gd` prove creation, v26 migration, bound doors and
  valuation form.
- Tier C: none. An Alloy partition model may be added later with a plant
  carrying `alloy.broken` in the same change.
- Do not carry IDs in `.gd` comments; the registry is the machine view.
- Do not add a second cascade: a floor is `LeagueTiers.close_up`.
