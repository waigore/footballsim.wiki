# Evidence — issue #2476

- Issue: https://github.com/waigore/footballsim/issues/2476
- PRs (all merged):
  - [#2480](https://github.com/waigore/footballsim/pull/2480) — repository doors and simulated market valuation
  - [#2488](https://github.com/waigore/footballsim/pull/2488) — real-fixture loader guard while bound
  - [#2498](https://github.com/waigore/footballsim/pull/2498) — save isolation, v26→v27 migration, custom-club excision and `C-SETUP-12`
  - [#2499](https://github.com/waigore/footballsim/pull/2499) — save-context encyclopedia pages and footer
  - [#2505](https://github.com/waigore/footballsim/pull/2505) — Season 2+ rollover generates schedules
- Platform(s) exercised: Godot 4.7 desktop capture at 1600×900 and portrait phone capture at 412×914 (touch), plus headless suites at desktop and phone sizes.

## Expected

A pre-season league save is a pure simulation: its player, league, team and cup encyclopedia pages show only simulated records or explicit empty/inactive notes, the footer shows `SAVE  ·  <D/MMM/YYYY>` from the save clock, and no `SNAPSHOT` or `REAL DATA` labels appear. Snapshot tables and provenance stay out of saves (create and v26 → v27 migration), `REAL FIXTURES` reads Season 1 from the seed before writing the save and rolls to generated schedules on Season 2+, repository doors and market valuation read simulated save data only, and the formal `C-SETUP-12` checks catch table, metadata and real-world-form leaks.

## Proof

### Screenshots

Captured from a pre-season `REAL FIXTURES` save (`2026-08-07`, `2026-27`) with the real game scene and encyclopedia sheet.

| Surface | Desktop 1600×900 | Phone 412×914 |
|---------|------------------|---------------|
| League (active, `20 CLUBS · IN PLAY`, `SAVE · 7/AUG/2026`) | ![league desktop](images/issue-2476-league-desktop.png) | ![league phone](images/issue-2476-league-phone.png) |
| League (inactive `LL`, `NOT IN THIS SAVE` / `NOT SIMULATED IN THIS SAVE`) | ![inactive league](images/issue-2476-league-inactive-desktop.png) | — |
| Player (empty `SEASON` / `CAREER` / `MATCH BY MATCH` notes, no duplicate block) | ![player desktop](images/issue-2476-player-desktop.png) | ![player phone](images/issue-2476-player-phone.png) |
| Team (`SEASON · IN PLAY`, real fixtures ahead, empty results) | ![team desktop](images/issue-2476-team-desktop.png) | ![team phone](images/issue-2476-team-phone.png) |
| Cup (`FA CUP`, subtitle without snapshot date) | ![cup desktop](images/issue-2476-cup-desktop.png) | — |

### Logs

```text
SAVE slug=save-isolation-evidence date=2026-08-07 label=2026-27
PAGE issue2476_league_desktop title=PREMIER LEAGUE subtitle=20 CLUBS  ·  IN PLAY rows=146 save_footer=true snapshot_chrome=false
CHROME ‹  BACK ✕ PREMIER LEAGUE  ·  2026-27 PREMIER LEAGUE 20 CLUBS  ·  IN PLAY CLICK A ROW TO OPEN  ·  ESC BACK  ·  WHEEL, DRAG OR KEYS SCROLL SAVE  ·  7/AUG/2026
PAGE issue2476_league_inactive_desktop title=LA LIGA subtitle=20 CLUBS  ·  NOT IN THIS SAVE rows=126 save_footer=true snapshot_chrome=false
PAGE issue2476_player_desktop title=S. LAMMENS subtitle=MANCHESTER UNITED  ·  GK  ·  #31  ·  24  ·  BELGIUM rows=32 save_footer=true snapshot_chrome=false
PAGE issue2476_team_desktop title=MANCHESTER UNITED subtitle=OLD TRAFFORD  ·  MANCHESTER  ·  R. AMORIM rows=96 save_footer=true snapshot_chrome=false
PAGE issue2476_cup_desktop title=FA CUP subtitle=FIRST ROUND  ·  80 CLUBS IN rows=108 save_footer=true snapshot_chrome=false
CHROME ‹  BACK ✕ FA CUP  ·  2026-27 FA CUP FIRST ROUND  ·  80 CLUBS IN ESC BACK  ·  WHEEL, DRAG OR KEYS SCROLL SAVE  ·  7/AUG/2026
```

```text
python tools/constraints/domain_league_setup.py --check --print-summary
12 predicates, 12 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python tools/constraints/domain_league_setup.py --prove --print-summary
proved 46 plants over 25 chains and 3 region(s)

python tools/constraints/domain_league_setup.py --oracle scripts/sim/league/league_setup_constraints.gd --print-summary
python tools/constraints/domain_league_setup.py --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 46 plants, 9 controls, 0 alloy maps
```

## Notes

- Wiki follow-up complete: [Season](season), [Market AI](market-ai), [UX — League dashboard](ux/league-dashboard), [UX — Team dashboard](ux/team-dashboard), [UX — Player dashboard](ux/player-dashboard), [League setup constraints](League-setup-constraints); [DR-20261224-04](dr-20261224-04) added, superseding snapshot-in-save notes in [DR-20261125-08](dr-20261125-08), with Design Records index and Design Changelog prepended.
- All PRs merged into `main`. Code/tests: `LeagueSaveIsolation` strips the six banned tables and three metadata keys on create and v26 → v27 migration with `VACUUM`; `REAL FIXTURES` installs Season 1 from the seed and rolls to generated Season 2 schedules; bound repository doors and valuation read simulated data only; custom-club excision operates on live sim tables; `docs/data.md` aligned.
- Formal verification: `C-SETUP-09` updated; `C-SETUP-12` added in the registry, prose mirror and wiki; named checks and planted-defect proofs in `tests/test_league_rules.gd`, `tests/test_league_save.gd`, `tests/test_season_rollover.gd`, `tests/test_wiki_season.gd`, `tests/test_fixture_calendar.gd`, `tests/test_custom_club_placement.gd`.
