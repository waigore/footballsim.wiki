# Evidence — issue #1786

- Issue: https://github.com/waigore/footballsim/issues/1786
- Sub-issues: #1787 (bug), #1788 (deal sheet layout), #1789 (wiki)
- PRs: [#1808](https://github.com/waigore/footballsim/pull/1808)
- Platform(s) exercised: macOS desktop 1600x900; headless suite at desktop and phone viewport sizes

## Expected

A signed deal never shows a false club-at-seller blocker: it reads the recorded
seal verdict (window sealed, club checks the player at the buyer, gates passed at
signing, forced-gate override notes shown). The DEAL sheet reads as a board
briefing in the order player title, verdict strip, one-line briefing, route and
package cards (side by side wide, stacked on phones), blocker-first compliance
with human copy and Details / Paper trail toggles, and the unchanged god menu.
The wiki documents the presentation and sealed-deal display rule.

## Proof

### Screenshot

![The DEAL sheet on desktop showing the verdict strip, briefing, route and package cards, and compliance](images/issue-1786-deal-desktop.png)

Failed-deal capture from `market_ui_shots` at 1600x900. The signed-deal reading
is covered by the UI suite (sealed checks, override notes, permit and cup-tied
warnings, toggles, and wide-vs-phone card positions).

The refreshed `league-transfers` UX baseline is stored at
`evidence/images/ux-20261215-league-transfers-1600.png` and referenced from
`tools/ux_vlm/screens.yaml`.

### Logs

```text
gd-tools test tests/test_market_deals.gd
[OK] All 30 test(s) passed.

gd-tools test tests/test_market_ui.gd
[OK] All 37 test(s) passed.

gd-tools test tests/test_market_constraints.gd
[OK] All 38 test(s) passed.

gd-tools test tests/test_market_registration.gd tests/test_player_name_holds.gd
[OK] All 51 test(s) passed.

python3 tools/constraints/check.py --domain market --check --print-summary
77 predicates, 77 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps

python3 tools/constraints/check.py --domain market --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 70 plants, 1 controls, 38 alloy maps

python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08)

python3 tools/lint/lint_no_comments.py
All 928 in-scope .gd files are comment-free.
```

## Notes

- Bug #1787: `MarketDealRules` sealed mode fixes the signed club-at-seller false
  failure; pre-sign checks are unchanged and tested.
- UX #1788: DEAL sheet rebuilt as a board briefing; desktop/phone layout and
  toggle defaults are covered by UI tests.
- Wiki #1789: [UX — Transfer hub](https://github.com/waigore/footballsim/wiki/transfer-hub),
  [Transfers](https://github.com/waigore/footballsim/wiki/transfers) and
  [Market constraints](https://github.com/waigore/footballsim/wiki/Market-constraints)
  updated; C-DEAL-04 recorded with a corpus plant.
