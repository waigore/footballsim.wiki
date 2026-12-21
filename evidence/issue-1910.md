# Evidence — issue #1910

- Issue: https://github.com/waigore/footballsim/issues/1910
- Parent: https://github.com/waigore/footballsim/issues/1907
- PRs: [#2204](https://github.com/waigore/footballsim/pull/2204) (merged), [#2207](https://github.com/waigore/footballsim/pull/2207) (merged), [#2203](https://github.com/waigore/footballsim/pull/2203) (merged), [#2213](https://github.com/waigore/footballsim/pull/2213) (merged)
- Platform(s) exercised: headless gd-tools, constraint checkers and lints (macOS), CI tier 1 (Linux)

## Expected

Norway runs as a peer nation in the sim:

- ELS and OBO play a calendar-year season and roll in December, while NMC and UEFA stay on the August–May cycle.
- OBOS-ligaen's 3rd–6th step ladder feeds a two-leg final against Eliteserien's 14th.
- The NM Cupen draws 64 clubs, all in round one.
- Tables use the NFF order (points, GD, GF, then head-to-head).
- The max-9 non-locally-trained squad cap is enforced.
- In June, Norway's UEFA places come from the last finished Eliteserien.
- Formal checks cover the new geometry and the multi-cycle rollover.

## Proof

### NM Cupen, NFF order and the non-local cap (PR #2204)

- **NM Cupen pool:** 64 clubs, all in round one: Eliteserien, OBOS-ligaen, then stub slots. Calendar-year countries rebuild the pool without an archived table.
- **NFF order:** the shared head-to-head sorter reads `gd_gf_before_h2h`, giving points, GD, GF, head-to-head points, head-to-head GD, head-to-head GF, then name. Forfeit losses are counted for Turkey only.
- **Non-local cap:** `MarketNorway.is_local` treats a player as local if he is association-trained by nationality or was trained at a Norwegian club. Eligibility counts `non_local` against the cap of 9, repair drops non-local players first, and the deal copy reads `OVER THE NON-LOCAL CAP`. The homegrown rule does not apply to NOR.
- **Formal:** new C-ELIG-18 in the `NATIONAL_QUOTAS` listing next to Turkey's C-ELIG-17.
- **Tests:** `test_norway_rules` (5 tests); 38 impacted suites and 592 tests passed.

### Shared ladder (PR #2207)

- `LeagueLadderPlayoff` is one table-driven ladder for the SPFL and OBOS-ligaen. For Norway: round 1 is 5th v 6th, then the winner plays at 4th and at 3rd, all single legs with penalties. The two-leg final against Eliteserien's 14th has the 14th hosting the second leg.
- **Formal:** new C-GEOM-14 with the `norway_ladder_geometry` plant. C-GEOM-04 names the Norwegian ladder.
- **Tests:** `test_norway_ladder` checks the round names, that 5th hosts 6th, the two-leg final, and promotion or relegation. 31 impacted suites passed.

### Calendar-year cycle (PR #2203)

- `SeasonHemisphere` has three cycles. `finished_cycle`, `cycle_over` and `multi_cycle` replace the two-continent checks.
- Settle and rollover are scoped to the finishing cycle. The calendar-year label moves on one year (for example 2026 → 2027), and the Europe index stays put.
- **Formal:** the C-ROLL-01 oracle now checks that every other cycle's index and label pair is unchanged, with the new `other_cycle_moved` plant.
- **Tests:** `test_norway_cycle` covers the December roll, the pyramid move and a Norway-only save with UEFA.

### June UEFA handoff and clock stop (PR #2213)

- `LeagueEuropeCalendar` reads the latest archived Eliteserien once next year's season has started. The entries, the picks (NMC → UEL) and the projection all read the same table.
- The clock and the advance stop at the end of each cycle.
- **Tests:** `test_the_june_uefa_handoff_reads_the_last_finished_eliteserien`.
