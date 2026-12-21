# Evidence — issue #1895

- Issue: https://github.com/waigore/footballsim/issues/1895
- Parent: [#1892](issue-1892)
- Merged PRs: #2091 (rules templates), #2092 (tier-graph season order), #2188 (MD 30 split), #2190 (barrages, floor, B-team drops), #2192 (5-non-EU matchday cap), #2193 (MOL Cup pools and UEFA access), #2197 (CI shards)
- Platform(s): sim is shared; desktop captured

## Expected

A Czechia save settles the pyramid, the MD 30 split (1–6 / 7–10 locked /
11–16), band-locked standings with the LFA head-to-head order, two-leg
barrages, B-teams and the 48-club MOL Cup. The 5-non-EU cap holds on the XI and
at live substitutions. UEFA rank-9 places refill from live results, and the
formal checks are green.

## Proof

| Rule | Code | Test suite |
|------|------|------------|
| MD 30 lock into 6/4/6, five single-RR rounds, top three seeds host three | `CzechSplit` on `SplitLock` (#2188) | `test_czech_split.gd` (13 tests) |
| Band-locked final order; whole-season LFA head-to-head | `TffHeadToHead.bands`, `LeagueStandingsLocks` | `test_czech_split.gd` |
| Two-leg barrages: 15th vs 2nd eligible, 14th vs 3rd eligible, Chance Liga hosts leg 2 | `CzechBarrage` (#2190) | `test_czech_barrage.gd` |
| B-team drop with senior, `SENIOR ENTERED THE TIER`, closed floor of two into the MOL Cup pool | `ReserveFloor.CZECH` (#2190) | `test_czech_barrage.gd` |
| MOL Cup 48-club stagger, single legs, neutral final, no Super Cup | `LeagueCupPoolGreece.CZECHIA` (#2193) | `test_czech_cups.gd` |
| UEFA: Chance Liga places + MOL Cup to the UEL play-off, live refill | `LeagueEuropePicks` / `LeagueEuropeEntries` (#2193) | `test_czech_cups.gd` |
| 5-non-EU on-pitch cap on the XI and live subs; relaxes only to keep seven | `LineupSheetCap` (#2192, aligned in #2212) | `test_czech_lineup.gd` |

Formal verification (`data/*_constraints.json`, oracle tests):

- `C-GEOM-12`: the 6/4/6 one-leg split; `test_the_oracle_flags_a_missing_lock`.
- `C-GEOM-04`: the barrage swap balances; `test_the_pyramid_swaps_equal_sizes_and_balances`.
- `C-GEOM-05`: the 48-club MOL Cup field; `test_the_cup_geometry_holds_for_the_mol_cup`.
- `C-LINEUP-13`: the Czech on-pitch cap; `test_a_czech_live_sub_keeps_five_non_eu_on_the_pitch`.

Lint and graph checks passed on every PR. The played season and its screenshots
are on [#1892](issue-1892).
