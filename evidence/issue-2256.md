# Evidence — issue #2256

- Issue: https://github.com/waigore/footballsim/issues/2256
- PRs: https://github.com/waigore/footballsim/pull/2392 (default sell-on, residency passports, and the stacked slices below; squash-merged into main as `d5d0207b`), https://github.com/waigore/footballsim/pull/2399 (prospect scouting track, `91e7f4dd`), https://github.com/waigore/footballsim/pull/2400 (AI development loans, `ab4a1006`), https://github.com/waigore/footballsim/pull/2401 (atomic buy-and-loan-back with C-FEED-03, `2eda8002`), https://github.com/waigore/footballsim/pull/2402 (deal-sheet loan-back line, FORCE BUY + LOAN BACK door, residency strip, `2381bac4`), https://github.com/waigore/footballsim/pull/2403 (a loan-back is not cut at the season end, `507e8504`)
- Design Record: [DR-20261223-04](dr-20261223-04)
- Platform(s) exercised: Desktop (macOS, Godot 4.7.2; headless for sim runs)

## Expected
European clubs scout young high-potential South Americans along links and corridors. Young upward sales carry a default sell-on. A young South American below first-team level, or under 18, is bought and loaned straight back in one commit, and god can force this. European clubs loan surplus youngsters to feeders and bridge leagues. A residency clock grants EU passports (Spain 2 years for Ibero-Americans; Portugal, Belgium, Netherlands, Italy, France 5). All of it shows on the deal and player sheets.

## Proof
### Organic run (headless, seed 2256, PL + LL + LP1 + BSA + APD, 235 days from 2026-01-17)
No god actions. Counts at the end of the run:

| What | Count | Examples |
|------|-------|----------|
| Signed permanent deals | 119 | — |
| Upward sales with a default sell-on | 7 | Fortaleza → Osasuna 15%, Vitória → Villarreal 20%, Delfín → Levante 10% |
| Buy-and-loan-back | 2 | Fortaleza → Osasuna (age 20), Vitória → Villarreal (age 18), both loaned back until 2026-12-06 |
| AI development loans | 18 | Man City → Lommel, Benfica → River Plate II, Real Madrid → Palmeiras |
| Residency clocks ticking | 1,135 | top: 316 of 730 days in Spain |

The run found that sales won in a transfer war dropped the loan-back term, and that the check used the league median rather than the buyer's squad. Both were fixed on #2392 (`695d259b`) before this count.

### Screenshots (desktop 1600×900)

| Surface | Image |
|---------|-------|
| Signed loan-back deal: LOANED BACK TO BAHIA UNTIL 2026-12-06 under the verdict | ![](images/issue-2256-loan_back_deal.png) |
| Deal menu on a live sale: FORCE BUY + LOAN BACK beside FORCE / BLOCK / REWRITE | ![](images/issue-2256-forceback_menu.png) |
| Confirm: "signs for Alavés and goes straight back to Botafogo on loan." | ![](images/issue-2256-forceback_confirm.png) |
| Player page CONTRACT: EU RESIDENCY 1.4 / 2.0 YRS · ESP and the milestone bar | ![](images/issue-2256-residency_strip.png) |
| CI capture, Market hub (#2392) | ![](images/ux-pr2392-695d259b-league-transfers.png) |
| CI capture, Encyclopedia (#2392) | ![](images/ux-pr2392-695d259b-encyclopedia.png) |

### Logs
```text
gd-tools test tests/test_market_pipeline.gd tests/test_market_ai_loans.gd
  tests/test_market_prospects.gd tests/test_market_loan_back.gd
  tests/test_feeder_network_constraints.gd tests/test_market_ui.gd
[OK] All 63 test(s) passed (prospect weights, sell-on rates, residency
grant + overlap, dev-loan picks, loan-back wants/until/force/rollback,
won war keeps the term, seeded loan-back fuzz with replay, deal sheet copy,
forceback confirm, residency strip)

patch coverage (war-path fix): 88% vs 80% required

python3 tools/constraints/check.py --all --check
37 registries, 406 facts, 0 pending
python3 tools/constraints/check.py --domain feeder-network --plants --print-summary
18 plants, 4 controls, 5 alloy maps
python3 tools/formal/alloy_check.py --model tools/formal/feeder_network/model.als --broken-from data/feeder_network_plants.json
alloy: model.als clean and satisfiable; 5 broken variant(s) caught
```
