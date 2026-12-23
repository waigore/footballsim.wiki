# Evidence — issue #2283

- Issue: https://github.com/waigore/footballsim/issues/2283 (container https://github.com/waigore/footballsim/issues/2279)
- PRs (all merged, squash):
  - https://github.com/waigore/footballsim/pull/2337 — J1/J2 head-to-head goals-for step and both-legs gate
  - https://github.com/waigore/footballsim/pull/2340 — J1/J2 league fixtures kept out of the winter break
  - https://github.com/waigore/footballsim/pull/2342 — J2 play-off: 90-minute ties hosted by the higher seed
  - https://github.com/waigore/footballsim/pull/2343 — Emperor's Cup and Levain Cup wired into Japanese saves
  - https://github.com/waigore/footballsim/pull/2346 — J.League matchday foreign cap oracle (C-ELIG-21) and display-only Asian bands
  - https://github.com/waigore/footballsim/pull/2348 — season-geometry proof of the J2 play-off and Japanese cup pools (C-GEOM-19, C-GEOM-20)
- Platform(s) exercised: headless Godot 4.7 (gd-tools suites), Alloy 6, CI tier 1

## Expected

Japan's sim rules from [DR-20261222-07](../dr-20261222-07): J1/J2 seasons on
Japan-only and mixed saves that roll over; J1 relegates three, J2 promotes two
plus one play-off winner over a closed floor of three; single-leg J2 play-offs
(3v6, 4v5, final) hosted by the higher seed, level after 90 minutes → higher
seed, no extra time or penalties; both cups finish with one winner and the
Levain Cup's four byes (previous J1 1st–4th, AFC-entrant hook); matchday
foreign caps J1 5 / J2 4 with the eight Partner Nations exempt and cups
uncapped; display-only Asian bands; formal verification in the season-geometry,
rollover and market domains; no size-allowlist or fan-in violations.

## Proof

### Acceptance → where it landed

| Acceptance item | Landed in | Proof |
|-----------------|-----------|-------|
| Japan-only and mixed saves play full J1/J2 seasons and roll over | #2337, #2340, #2342 | `test_japan_pyramid`: `test_a_japan_only_save_swaps_three_and_three`, `test_a_mixed_save_rolls_japan_beside_england`; `test_japan_calendar` (38 rounds split around the break, no fixture in the break, rescheduled ties skip it) |
| J1 3 down; J2 2 up + 1 play-off winner; J2 closed floor of 3 | #2342, #2348 | `test_japan_pyramid`; C-GEOM-19 pyramid law (`law_breaches`) |
| Single-leg 3v6 / 4v5 / final hosted by the higher seed; level after 90 → higher seed; no ET or penalties | #2342, #2348 | `test_higher_seeds_host_ninety_minute_semis_and_the_final`, `test_a_level_tie_after_ninety_goes_to_the_higher_seed`; C-GEOM-19 bracket oracle + seeded fuzz + plant `japan_playoff_level_lower_seed` |
| Emperor's Cup and Levain Cup finish with one winner; four Levain byes (J1 1st–4th, AFC-entrant hook) | #2343, #2348 | `test_japan_cups`: `test_both_cups_play_down_to_one_winner`, `test_afc_entrants_take_the_byes_best_finish_first`; C-GEOM-20 + plant `japan_levain_outsider_bye` |
| Matchday caps J1 5 / J2 4; THA, VIE, MYA, CAM, SIN, IDN, MAS, QAT exempt; cups uncapped | #2346 | `test_japan_market` (law, 200 seeded sheets, a played Japan season with eight forced Brazilians per club staying within cap); C-ELIG-21 + plant `elig_jleague_bench_cap` |
| Display-only Asian bands | #2346 | `test_the_asian_bands_read_the_j1_table`: 1st–3rd ACLE league stage, 4th ACLE preliminary stage (ACL Two on defeat), Emperor's Cup winner ACL Two, passing to J1 5th for a top-four or cups-off winner; a stub winner keeps it |
| Formal verification | #2346, #2348 | Tier A runtime oracles, Tier B seeded fuzz, Tier C Alloy for C-ELIG-21, C-GEOM-19 and C-GEOM-20; registry lint green |
| No size-allowlist or fan-in violations | all | `arch-lint`, `select_impacted_tests.py --check-complete` green on every PR |

### Formal verification logs (local, final heads)

```text
alloy: tools/formal/market/model.als clean and satisfiable; 39 broken variant(s) caught
alloy: tools/formal/season_geometry/model.als clean and satisfiable; 11 broken variant(s) caught
season_geometry: 21 predicates, 21 with tiers, 0 deferred, 19 plants, 1 controls, 11 alloy maps
constraints-lint: All 36 domains and the cross-domain pass passed.
graph impact complete (967 .gd files, 4 hubs)
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
```

### Suites (local, then CI tier 1 on each PR)

```text
test_market_constraints + test_japan_market      29/29 passed
test_japan_market (after the ACLE PS change)      4/4 passed
test_japan_geometry + test_japan_cups             8/8 passed
test_season_geometry_constraints + test_japan_geometry + test_conditions_constraints  56/56 passed
```

### Wiki follow-ups

| Page | Change |
|------|--------|
| [Season geometry constraints](../Season-geometry-constraints) | Rows synced with the repo mirror; C-GEOM-18, C-GEOM-19 and C-GEOM-20 added |
| [Market constraints](../Market-constraints) | Rows synced with the repo mirror; C-ELIG-18 to C-ELIG-21 added |

## Notes

- The wiki revision of DR-20261222-07 (64-club Emperor's Cup, all clubs in
  round one, early-December final; single-leg Levain quarter-finals and
  semi-finals) landed after the Japan seed. #2348 makes the Emperor's Cup pool
  and C-GEOM-20 read the cup's league-entry round from its rules, so the
  seed fix on #2282 needs no sim change. Until it lands, the seeded data still
  carries 88 clubs and two-leg Levain ties.
- J1 4th is painted as the ACL Elite preliminary stage (`ACLE` round `PS`,
  label `PRELIMINARY STAGE / ACL2`), per the wiki rather than the container's
  older "play-off" wording.
