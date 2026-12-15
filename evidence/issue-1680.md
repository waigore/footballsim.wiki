# Evidence — issue #1680

- Issue: https://github.com/waigore/footballsim/issues/1680
- PR: https://github.com/waigore/footballsim/pull/1775 (merged)
- Sub-issues: #1681 (saga aggregation + card UI), #1682 (copy, null-safe detail, stage lines), #1683 (UNREGISTERED deal/war refs), #1684 (tests + wiki Evidence)
- Platform(s) exercised: desktop 1600×900 render capture; headless desktop + phone 913×411 layout suites

## Expected

Interest News shows one card per transfer saga (`war|war_id` when the deal has a
war id, else `deal|deal_id`) with dated plain-English stages, seller → buyer
direction, no `<null>` or broken arrows, humanised registration reasons, at
most five newest stages plus `+N earlier`, card-based NEW/TRANSFERS counts and
unchanged Live Interest.

## Proof

### Screenshots

![ToI News transfer saga card](images/ux-20261215-1680-league-interest-news.png)

The Meulensteen fixture on the catalogue screen: `M. MEULENSTEEN`,
`GO AHEAD EAGLES → REAL MADRID`, `Signed but not listed · squad list full`,
the three dated stages, and the mixed flat injury card.

### Logs

```text
gd-tools test tests/test_league_interest_news.gd tests/test_league_interest_sagas.gd
[OK] All 19 test(s) passed.

gd-tools test --parallel 4 tests/test_competition_projection_rollover.gd   tests/test_interest_capture.gd tests/test_interest_constraints.gd   tests/test_interest_store.gd tests/test_knockout_constraints.gd   tests/test_league_auto_advance.gd tests/test_league_interest_news.gd   tests/test_league_interest_sagas.gd tests/test_league_reason.gd   tests/test_market_amortisation.gd tests/test_market_constraints.gd   tests/test_market_ffp.gd tests/test_market_fuzz.gd tests/test_market_news.gd   tests/test_market_registration.gd tests/test_market_ui.gd   tests/test_market_wars.gd tests/test_squad_quota.gd tests/test_wiki_screen.gd
[OK] All 354 test(s) passed.

python tools/constraints/check.py --domain market --check --plants --print-summary
76 predicates, 76 with tiers, 0 deferred, 69 plants, 1 controls, 38 alloy maps
python tools/constraints/check.py --domain market --alloy tools/formal/market/model.als
python tools/constraints/check.py --domain market --oracle scripts/sim/market/market_constraints.gd
python tools/constraints/check.py --all --check
30 registries, 325 facts, 0 pending

python tools/lint/lint_arch.py                    OK
python tools/lint/lint_no_comments.py             OK
python tools/lint/lint_ui.py                      OK
python tools/lint/lint_entity_doors.py            OK
python tools/lint/lint_market_rows.py             OK
python tools/lint/lint_sticky_heads.py            OK
python tools/ux_vlm/test_catalogue.py             OK
```

CI on PR #1775 passed static-lints, constraints-lint, tests, build,
e2e-smoke, ai-bench-report and ux-vlm.

Covered: saga grouping and key resolution (deal and war), UNREGISTERED fold
and war-deal refs, per-saga dedupe and two failing deals, clearance-pending →
signed completion stage, seller → buyer direction, humanised and unknown
registration reasons, null-safe detail and club-only prose, counts/NEW/club
lens, `+N earlier` across the 300-row feed window, desktop 2-column / phone
1-column grid, card anatomy A–G, one door per card, no inner card scroll.

### Wiki updates

- [Market constraints](Market-constraints): `C-NEWS-01..05` under scope `news`,
  oracle/plant/fuzz notes; repo mirror `data/market_constraints.md` matches.
- [UX — League season](ux/league-season): ToI News saga card rules and section.
- [Transfers](transfers): Interest News saga write path and keys.
- [DR-20261215-01](dr-20261215-01), [Design Records](design-records),
  [Design Changelog](design-changelog).

## Notes

Merged in https://github.com/waigore/footballsim/pull/1775. All issue tasks finished; ready for verification. The
container's acceptance checklist is covered by the saga suite, constraint
switches and the desktop render capture above.
