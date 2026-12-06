# Evidence — issue #1232

- Issue: https://github.com/waigore/footballsim/issues/1232
- Sub-issues: #1233 wiki, #1234 data, #1235 sim, #1236 UX
- Platforms exercised: desktop (1600x900) and phone layout, headless capture under xvfb
- PRs: #1242 (data + sim core), #1258 (treaty/permits), #1261 (UX `barrage` band)

## Expected

France is the eighth licensed nation and runs a full domestic game:

- New League offers `LIGUE 1 · 2 LEAGUES` / `LIGUE 2`, with the `CUPS` tick.
- A finished season plays Ligue 2's 3rd–5th stepladder (single leg, straight to
  penalties) into a two-leg barrage against Ligue 1's 16th (Ligue 2 hosts leg
  one, Ligue 1 leg two, extra time then penalties), swapping two-or-three up and
  down so both leagues stay at eighteen.
- Ligue 1's 16th legend reads a distinct `BARRAGE` band.
- The Coupe de France runs a staggered Round 8 (92 clubs) → Round of 64 (+18
  Ligue 1), straight to penalties through the semi-finals, extra time only in the
  final, two-division hosting and a neutral Stade de France final; the Trophée
  des Champions is a single neutral match (PSG vs Lens prior).
- From season two, France's UEFA places come from live Ligue 1 and Coupe de
  France results (rank-5 shape: 3 UCL LP, 4th UCL Q3, cup + 5th UEL LP, 6th
  UECL PO), each association reading its own cup, the rank-6 play-off slot
  scoped to the Netherlands.
- Registration is treaty-aware: France exempts EU/EEA + Swiss + Samoa/ACP +
  EU-Association with a 4/2 non-EU cap (Ligue 1 / Ligue 2); post-Brexit England
  exempts only the UK and Ireland (72 floor); the Netherlands carries a 68 OVR
  floor; Spain adds Samoa; Italy and Germany add Switzerland.

## Proof

### Screenshots

League table (PL save) after the `barrage` band landed — the legend and the
coloured place bands paint from `LeagueTableChrome`:

![league table](images/ux-pr1261-league-table.png)

League hub (PL save):

![league hub](images/ux-pr1261-league-hub.png)

### Checks

- `python tools/pl_snapshot.py build && verify` → `verify: OK`, `db_version` 35,
  42 competitions, 1237 clubs (two new leagues and two cups).
- `tests/test_french_pyramid.gd` (16) — stepladder, barrage leg order, conditional
  swap, `lower_two` host, geometry balance.
- `tests/test_french_cups.gd` (11) — 7 rounds, entrant pools, extra-time law,
  hosting, neutral final, cups hub.
- `tests/test_market_permit.gd` (19) — post-Brexit England, France's treaty
  groups, Swiss free movement, NED 68 floor, FL 4 / FL2 2 caps.
- `tests/test_uefa_live_access.gd` — per-association cup (France reads the Coupe
  de France), non-Netherlands play-off slot isolation.
- `tests/test_pl_seed.gd`, `test_league_setup.gd`, `test_league_sheets.gd`,
  `test_ui_start_board.gd`, `test_multi_ui.gd`, `test_entity_search.gd`,
  `test_season_rollover.gd`, `test_league_table_chrome.gd`, `test_pl_stats.gd`,
  `test_ui_league_drawer.gd`, `test_market_windows.gd` — count pins updated.
- `check_season_geometry_constraints`, `check_uefa_access_constraints`,
  `check_market_constraints`, `check_league_setup_constraints` — clean.

### Merged PRs

- #1242 — `feat(league): France ships Ligue 1/2, the Coupe de France and the
  Trophée des Champions`
- #1258 — `feat(market): treaty-aware nationality, per-tier caps and the Dutch
  permit floor`
- #1261 — `feat(ui): the barrage band and the French cups in the hubs`
- Wiki — `Clarify France: Ligue 1/2, cups, UEFA access and the treaty/permit set:
  DR-20261206-05` (this change)
