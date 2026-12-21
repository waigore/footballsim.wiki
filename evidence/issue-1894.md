# Evidence — issue #1894

- Issue: https://github.com/waigore/footballsim/issues/1894
- Parent: [#1892](issue-1892)
- Merged PRs: #2110 (seed), #2090 (FAČR windows), #2192 (Czech market cap rows and the `CZE` EU exemption), #2193 (Czech youth names mapping)
- Platform(s): data, shared by desktop and mobile

## Expected

The seed builds with `CZ1`, `CZ2` and `CZC` (no Czech Super Cup), with Slavia
Prague B and Baník Ostrava B linked by `reserve_of`. The five `CZE` UEFA stubs
become real clubs. Market rules, windows, the neutral Fortuna Arena venue and
youth rows exist for Czechia.

## Proof

Seed (`data/pl_seed.sqlite` on main):

| Check | Result |
|-------|--------|
| `CZ1` Chance Liga | 16 clubs, `split_after` 30, `split_bands` [6, 4, 6], 1 down + 2 barrage places |
| `CZ2` Chance Národní Liga | 16 clubs, `playoff_format` `czech_barrage`, 1 up + 2 barrage places, `floor_places` 2 |
| `CZC` MOL Cup | 48-club field; no Czech super cup row |
| Reserve sides | Slavia Prague B and Baník Ostrava B carry `reserve_of` their seniors |
| UEFA | the season-one Czech entrants are real `CZ1` clubs (no `CZE-*` stub left) |

Rules data:

- `data/market_rules.json`: `CZ1` / `CZ2` / `CZC` matchday non-EU cap 5 (#2192).
- `data/nationalities.json`: `CZE` exempts EU/EEA and Swiss players (#2192).
- FAČR windows 21 June–8 September and 15 January–15 February (#2090).
- `job_mint.gd` / `youth_intake.gd` map `CZE` to the Czechia youth names (#2193).

Tests on main: `tests/test_czech_cups.gd` (MOL Cup field and Europe reads),
`tests/test_czech_lineup.gd` (cap and exemptions).
In-game proof is on [#1892](issue-1892).
