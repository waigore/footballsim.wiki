# Evidence — issue #2254

- Issue: https://github.com/waigore/footballsim/issues/2254
- PRs: https://github.com/waigore/footballsim/pull/2280 (merged), https://github.com/waigore/footballsim/pull/2327 (merged), https://github.com/waigore/footballsim/pull/2339 (open)
- Design Record: [DR-20261222-05](dr-20261222-05)
- Platform(s) exercised: Desktop (macOS and Linux, headless Godot 4.7.2)

## Expected
Colombia, Uruguay, Ecuador and Chile ship as playable two-tier calendar-year nations (Primera A/B, Primera/Segunda, LigaPro Serie A/B, Primera División/Primera B) with direct two-up / two-down swaps, a domestic cup each (Copa Colombia, Copa AUF Uruguay, Copa Ecuador, Copa Chile) whose winner enters the Libertadores group stage, market rows and matchday foreign caps, and real seeded clubs in place of their CONMEBOL stubs. Bolivia, Paraguay, Peru and Venezuela stay stub associations (36 stubs).

## Proof
### Logs
```text
python3 tools/seed/seed.py pl-snapshot verify
seed: 90 competitions, 2090 clubs, 41191 players, starters 22990, db_version: 71
verify: OK

python3 tools/constraints/check.py --all --check
36 registries, 383 facts, 0 pending

python3 tools/constraints/check.py --domain season-geometry --check --print-summary
15 predicates, 15 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python3 tools/constraints/check.py --domain conmebol-access --check --print-summary
9 predicates, 9 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

gd-tools test tests/test_south_america_seed.gd tests/test_south_america_season.gd
[OK] All 9 test(s) passed.

# PR #2327 (cup draws, cup fields kept across swaps)
gd-tools test tests/test_south_america_season.gd --timeout 1500
status: passed (8 tests: Tier A oracles, Tier B seeded swap and CONMEBOL fuzz, one full rollover)

python3 tools/constraints/check.py --all --check
36 registries, 391 facts, 0 pending

godot --headless --path . --script res://tools/e2e/all_leagues.gd
all-leagues e2e passed (54.6 s)

# Revision PR #2339 (Australia Cup activation restored; registration rules documented)
gd-tools test tests/test_australia_cup.gd
[OK] All 3 test(s) passed.

gd-tools test tests/test_south_america_seed.gd
[OK] All 6 test(s) passed.

python3 tools/constraints/check.py --all --check
36 registries, 392 facts, 0 pending

python3 tools/lint/lint_arch.py --require-rules-tests --base-ref origin/main
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 2 files (max 64), 6 churn (max 2880), 15 suites (max 80)
```

## Notes
- Wiki pages updated: `dr-20261222-05.md`, `design-records.md`, `design-changelog.md`, `season.md`, `domestic-cups.md`, `conmebol.md`, `Season-geometry-constraints.md`, `conmebol-access-constraints.md`, `Evidence.md`.
- Formal verification: `C-GEOM-01/04/05` and `C-CONM-01/06/08` extended in the registries and their prose mirrors; no new predicate.
- Direct swaps (`LeagueDirectSwap`) now keep a moved club's cup and super-cup rows, so seeded cup fields stay whole across seasons (Copa AUF Uruguay had dropped from 32 to 28).
- Known limitation: Copa Colombia keeps its seeded round-one / round-of-32 split across seasons.
- Revision PR #2339 restores Australia in `LeagueCup.COUNTRY_LEAGUES` so the Australia Cup activates again, adds a regression check in `tests/test_league_cups.gd`, and documents the South American matchday foreign-player caps (Colombia 4; Uruguay, Ecuador and Chile 6) and Uruguay's Mercosur exemption on the [Registration](registration) wiki page.

### Merged
- #2280 merged 2026-12-22T14:00Z (`a8799b51`): leagues, seed (`db_version` 71), CONMEBOL entrants, market rows.
- #2327 merged 2026-12-22T20:13Z (`285c8d02`): cup draws for Copa Colombia, Copa AUF Uruguay, Copa Ecuador and Copa Chile; direct swaps keep cup fields whole.

### Open revision
- #2339 open: restores Australia Cup activation and documents the South American foreign-player rules.
