# Evidence — issue #713

- Issue: https://github.com/waigore/footballsim/issues/713
- PRs: https://github.com/waigore/footballsim/pull/761 (open, awaiting merge)
- Platform(s) exercised: headless Godot 4.7.2 (Linux); desktop + mobile share the
  code paths, the surface flags are covered by the UI suites.

## Expected

From the issue:

- One nationality table in rules data replaces the hardcoded EU and association
  lists; the permit floor is read from the same file.
- Data generation maps a blank nationality to Stateless; a check raises a fix
  issue on a blank or unmapped nationality in the seed.
- `ineligible` registrations still take a squad slot and count in list tallies.
- Permit and cap copy lines; the inspector previews the permit at propose.
- Tests: a Welsh player at a Welsh club and at an English club; an ISO-3 EU
  nationality; a Stateless nationality; a refused permit still takes a slot; a
  cap-of-zero refusal.
- A player-visible check: an English club signing a non-EU player under the bar
  warns before the deal, reads `PERMIT · 68 / 72` after it, and the signing still
  occupies a squad slot.
- The `C-PERMIT-01`…`C-PERMIT-04` predicates are listed, checked and proved,
  plus the `C-ELIG-01` extension.

## Proof

### The one nationality table

`data/nationalities.json` holds one row per nationality (code, name, association,
`eu`, `home`) plus the Stateless row, and `permit_min_ovr` (England 72).
`MarketNationalities` resolves a full name and a code to the same row:
`code_of("Netherlands") == code_of("NED") == "NED"`.

Data generation: `python tools/pl_snapshot.py clean --bump-version` mapped 581
blanks to `Stateless` and the rebuilt seed carries no blank or unmapped
nationality (`python tools/pl_snapshot.py verify` reports `verify: OK`).
`verify` and `build` fail on a blank or unmapped nationality in the seed.

### Tier A — the runtime oracle and the suites

`tests/test_market_permit.gd` (15 tests):

- `test_the_table_agrees_on_a_full_name_and_its_code` — `NED` and `Netherlands`
  are the same fact and both read EU.
- `test_a_home_nation_player_is_never_non_eu_at_a_home_association` — a Welshman
  at an English club is not non-EU and is association-trained; at a Spanish club
  he is non-EU.
- `test_an_iso3_eu_nationality_is_not_non_eu` — `FRA`, `POR`, `DEN` clear the
  permit.
- `test_a_welsh_player_at_a_welsh_club_and_an_english_club` — both clubs belong
  to the English association, so the permit never fires.
- `test_a_stateless_nationality_cleans_and_reads_non_eu`.
- `test_a_seed_carries_no_blank_nationality` — the shipped seed has zero blanks.
- `test_a_non_eu_player_under_the_bar_signs_ineligible_and_keeps_his_slot` — the
  slot count rises by one and the permit names its bar.
- `test_a_non_eu_player_over_the_bar_is_registered`, and
  `test_a_matching_association_never_fails_the_permit`.
- `test_a_deal_is_never_refused_for_permit` — a below-bar non-EU signing seals
  `signed`, never `failed` for `permit`.
- `test_a_zero_cap_is_named` — a German zero cap reads `NO NON-EU PLACE`.
- `test_the_inspector_previews_the_permit_before_the_deal` — `SIGNS UNREGISTERED ·
  PERMIT 50 / 72`.
- `test_the_reading_names_the_bar_after_the_deal` — `PERMIT · 50 / 72`.
- `test_the_permit_scope_is_green_and_its_plants_are_caught`.

The `permit` oracle scope (`ConstraintPermit`) checks `C-PERMIT-01`…`04`; the
three plants (`permit_voided`, `permit_seed_blank`, `permit_slot_shed`) trip
theirs; the must-miss control does not. The full market suite (176 tests) and the
registration, deals, UI, squad-list and constraint suites are green.

### Tier B — the seeded fuzz

`tools/check_market_fuzz.py` replays the same transcript and keeps mode parity;
the permit family adds no breach to the clean corpus.

### Tier C — the Alloy model

`tools/formal/market/model.als` declares `C-PERMIT-01` (`permit01` /
`C_PERMIT_01`) and checks it at `3 Permit, 4 Int`; the model runs clean and is
satisfiable. `tools/formal/market/broken/permit_voided.als` treats the permit as
a validator that voids a refused deal and produces a counterexample for
`C-PERMIT-04`.

### Player-visible

The squad block and the player page read `PERMIT · 68 / 72`; the deal inspector
warns `SIGNS UNREGISTERED · PERMIT 68 / 72` before the deal. An ineligible
signing keeps its row, wage and slot. A German club's registration block prints
`NO NON-EU PLACE · A CAP OF ZERO`.

## Screenshots

- The player page reads `REGISTRATION: INELIGIBLE · NO PERMIT` and `PERMIT: 50 / 72`
  after an English club signs a Brazilian under the bar:
  `evidence/images/issue-713-permit-reading.png`.
- The encyclopedia screen used by the UX VLM gate:
  `evidence/images/issue-713-encyclopedia.png`.
