# Evidence — issue #1909

- Issue: https://github.com/waigore/footballsim/issues/1909
- Parent: https://github.com/waigore/footballsim/issues/1907
- PRs: [#2198](https://github.com/waigore/footballsim/pull/2198) (merged 2026-12-21)
- Platform(s) exercised: headless gd-tools and lints (macOS), CI tier 1 (Linux), `all_leagues` e2e

## Expected

The seed carries Norway at UEFA rank 11. Eliteserien (`ELS`) has 16 clubs
and the real 2026 fixtures. OBOS-ligaen (`OBO`) has 16 clubs and the step
ladder format. The NM Cupen (`NMC`) is 64 clubs, all in round one. The NOR
access list is filled with real clubs, and the market has the Norwegian rows
and the max-9 non-locally-trained cap.

## Proof

### Seed (PR #2198)

- **Eliteserien:** 16 clubs and 240 real 2026 ESPN fixtures (`nor.1`). It
  relegates 2 directly and sends the 14th to the play-off, with 2 UCL, 1 UEL
  and 1 UECL places. The NFF order flags are `h2h_tiebreak` and
  `gd_gf_before_h2h`.
- **OBOS-ligaen:** 16 curated clubs. It promotes 2, sends 3rd–6th into the
  `norway_step_ladder` play-off, and has a closed floor of 2.
- **NM Cupen:** 64 clubs in round one (32 league clubs plus 32 lower-tier
  stubs). Six single-leg rounds with extra time, lower-tier hosting, and a
  neutral final at Ullevaal Stadion. The winner goes to the UEL play-off.
  There is no Super Cup.
- **UEFA:** `ACCESS["NOR"]` covers UCL POCH and Q3LP, UEL PO (cup) and Q2,
  and UECL Q2MP. Viking, Bodø/Glimt, Lillestrøm, Tromsø and Brann replace the
  five Norwegian stubs, taking real entrants from 74 to 79.
- **Market:** revenue, ticket, prize and cup rows, plus
  `registration.non_local_cap_by_competition` = 9 for ELS and OBO.
- **Wiring:** the tier chain `Norway: [ELS, OBO]`, the Europe region and the
  `db_version` bump from 65 to 66. Every pre-existing club is byte-identical.

### Tests

- `tests/test_pl_seed.gd` checks the club counts, rules, the 240 fixtures,
  the NM Cupen shape and pool, the five UEFA entrants and the market rows.
- Pyramid, picker and UEFA counts were bumped: 736 → 768 clubs, 33 → 35
  leagues, 29 → 30 cups.
- 529 impacted tests passed locally, plus the `all_leagues` e2e (35 leagues).
  CI tier 1 was green on the merged head.
- A follow-up commit gave `test_league_rules` its own seed cache, so its
  legacy-migration test no longer locks the shared cache in parallel shards.
