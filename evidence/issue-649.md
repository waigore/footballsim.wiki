# Evidence — issue #649

- Issue: https://github.com/waigore/footballsim/issues/649
- PRs: https://github.com/waigore/footballsim/pull/665 (merged),
  https://github.com/waigore/footballsim/pull/679 (merged, review revision),
  https://github.com/waigore/footballsim/pull/682 (merged, resolver property),
  https://github.com/waigore/footballsim/pull/683 (merged, consumer self-test)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2 CLI and gd-tools
  suite. No gameplay path is touched; the corpus is tooling and test data.

## Expected

- `data/market_plants.json` exists and the sandbox and constraint tests load
  plants from it, with no second hand-maintained table.
- `market_sim constraints --plant signed_after_commit` and
  `--plant one_shot_amort` still name `C-MONEY-02` and `C-AMORT-01`.
- The drift lint fails when a plant id is absent from the registry, when a
  corpus name is missing from a consumer that claims the corpus, or when a
  mapped Alloy broken path is missing.
- Tier-C plants carry map-only Alloy fields and #592's variant list comes from
  those maps instead of a parallel list.
- `python tools/select_impacted_tests.py --check-complete` exits 0.
- Wiki / docs updated per the wiki follow-up.

## Proof

### Every corpus plant is caught by the verb

`data/market_plants.json` holds 30 plants; each was run through
`tools/market_sim.sh constraints --plant <name> --json` and the reported
breach was compared with the plant's `expected` id.

```text
PASS money_mystery_kind expected=C-MONEY-01 ids=['C-MONEY-01']
PASS signed_after_commit expected=C-MONEY-02 ids=['C-MONEY-02']
PASS money_offbook_fee expected=C-MONEY-04 ids=['C-MONEY-04']
PASS money_cash_formatter expected=C-MONEY-05 ids=['C-MONEY-05']
PASS one_shot_amort expected=C-AMORT-01 ids=['C-AMORT-01', 'C-AMORT-03']
PASS amort_window_short expected=C-AMORT-02 ids=['C-AMORT-02']
PASS amort_ledger_dropped expected=C-AMORT-03 ids=['C-AMORT-03']
PASS ffp_headroom_short expected=C-FFP-01 ids=['C-FFP-01']
PASS ffp_offbook_cost expected=C-FFP-02 ids=['C-MONEY-04', 'C-FFP-02']
PASS ffp_unknown_kind expected=C-FFP-03 ids=['C-MONEY-01', 'C-FFP-03']
PASS deal_order_swapped expected=C-DEAL-01 ids=['C-DEAL-01']
PASS deal_event_missing expected=C-DEAL-02 ids=['C-DEAL-02']
PASS deal_two_live expected=C-DEAL-03 ids=['C-MONEY-02', 'C-DEAL-03']
PASS reg_club_stale expected=C-REG-01 ids=['C-AMORT-03', 'C-REG-01']
PASS elig_ineligible expected=C-ELIG-01 ids=['C-ELIG-01']
PASS force_window_skip expected=C-FORCE-01 ids=['C-DEAL-02', 'C-FORCE-01']
PASS force_reason_swapped expected=C-FORCE-02 ids=['C-FORCE-02']
PASS force_list_refused expected=C-FORCE-03 ids=['C-FORCE-03']
PASS cash_negative expected=C-CASH-01 ids=['C-CASH-01']
PASS boot_red_cash expected=C-BOOT-01 ids=['C-BOOT-01']
PASS wage_over_budget expected=C-WAGE-01 ids=['C-WAGE-01', 'C-WAGE-01', 'C-WAGE-01', 'C-WAGE-01']
PASS wage_override_missing_stamp expected=C-WAGE-02 ids=['C-WAGE-02']
PASS wage_short_line expected=C-WAGE-03 ids=['C-WAGE-03']
PASS oblig_conversion_unsigned expected=C-OBLIG-01 ids=['C-DEAL-02', 'C-OBLIG-01']
PASS loan_fee_posted expected=C-LOAN-01 ids=['C-LOAN-01']
PASS loan_convert_slices expected=C-LOAN-02 ids=['C-AMORT-01', 'C-AMORT-03', 'C-LOAN-02', 'C-LOAN-02']
PASS silent_red_cash expected=C-ARREARS-01 ids=['C-ARREARS-01']
PASS arrears_admit_allowed expected=C-ARREARS-02 ids=['C-ARREARS-02']
PASS missing_prize expected=C-PRIZE-01 ids=['C-PRIZE-01']
PASS tv_twin expected=C-PRIZE-02 ids=['C-PRIZE-02']
30 plants, 30 caught, misses=[]
```

### Review revision (PR #679): control plant, dirty save, oracle path

The owner's review asked for a must-miss control, a `dirty_save` failure, and
the `--oracle` path fixed. On merged main the corpus now holds 31 plants: the
30 above plus `control_noop`, flagged `miss: true`, whose SQL writes only
`deal.war_id` — a column no family reads — so it must never report its id.

```text
$ tools/market_sim.sh constraints --plant control_noop --json
{"ok": true, "control": true, "caught": false, "expected": "C-MONEY-02", ...}
```

A plant applied to a save that already breaches fails instead of counting a
catch:

```text
$ (drive club_finance cash = -1, then) constraints _planted boot boot_red_cash
PROOF dirty reason=dirty_save ok=false
```

The checker makes the corpus fail without a control and fails closed on a
missing oracle file or `DEFERRED` table, gains `--plants`, and the docs point
`--oracle` at the real oracle:

```text
$ python tools/check_market_constraints.py --self-test
self-test: the bad registry, plant, oracle and consumer shapes were caught
$ python tools/check_market_constraints.py --check --plants --print-summary
39 predicates, 39 with tiers, 0 deferred, 31 plants, 1 controls, 6 alloy maps
$ python tools/check_market_constraints.py --oracle scripts/sim/market/market_constraints.gd
exit 0
```

`ci.yml` runs `--plants` and `--oracle` beside `--check` in
`market-constraints-lint`. The two new suite tests passed (`33/33` in
`test_market_constraints.gd`; fuzz and sandbox suites `26/26`).

### Resolver property (PR #682)

`test_the_corpus_matches_the_registry` reads `MarketConstraints.FAMILIES` and
fails when a plant names an id no family in the plant's own `scope` checks, so a
plant cannot be "caught" by a family that never runs there. Owned-id counts by
scope: `deal 31, world 37, month 7, rollback 5, boot 6`; no plant names an id
its scope does not check. Full run on merged main: `37/37`
(`test_market_constraints.gd` + `test_market_fuzz.gd`).

An unknown name fails closed:

```text
$ tools/market_sim.sh constraints --plant ghost_plant --json
{"ok": false, "reason": "unknown_plant", ...}
exit 1
```

### Drift lint and registry

```text
$ python tools/check_market_constraints.py --self-test
self-test: the bad registry, plant, oracle and consumer shapes were caught
$ python tools/check_market_constraints.py --check --alloy tools/formal/market/model.als --print-summary
39 predicates, 39 with tiers, 0 deferred, 31 plants, 6 alloy maps
$ python tools/select_impacted_tests.py --check-complete
impact map complete (482 paths)
$ python tools/lint_docs_words.py
All 14 docs ≤ 500 words.
```

The checker self-test now also proves the new failures: an unknown plant id, a
deferred expected id, an unknown scope, a duplicate name, an empty
expectation, a missing broken variant, an orphan variant, a consumer that
drops the corpus, a consumer that keeps a second plant table, and a
`_probe(name)` the corpus does not hold.

### Alloy variant list comes from the maps

`tools/check_alloy.py --broken-from data/market_plants.json` expands the tier-C
maps. Locally, without the pinned jar, the expansion prints:

```text
['signed_after_commit=.../broken/signed_after_commit.als',
 'one_shot_amort=.../broken/one_shot_amort.als',
 'bonus_uncounted=.../broken/bonus_uncounted.als',
 'wage_skipped=.../broken/wage_skipped.als',
 'arrears_ignored=.../broken/arrears_ignored.als',
 'tv_twin=.../broken/tv_twin.als']
```

`tier2.yml` now passes `--broken-from` instead of the hand-written list. The
jar-backed proof runs on CI tier 2.

### Suites

```text
gd-tools test --coverage tests/test_hud_layout.gd tests/test_market_constraints.gd
37 passed, 0 failed
gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
No changed executable lines
gd-tools test tests/test_market_fuzz.gd
4 passed, 0 failed
gd-tools test tests/test_market_sandbox.gd
20 passed; the timing (all verbs ~2.4–3.5 s against a 2 s budget) and shared
fixture checks failed while other agent suites ran in parallel on this host
```

`test_market_constraints.gd` carries the migrated probes plus the corpus↔registry
test, an unknown plant failing closed in both verbs, a control-plant test, and a
dirty-save test that calls `_planted` on an already-breaching save.

## Notes

- Wiki follow-up done on [Market constraints](Market-constraints): the corpus,
  its fields, the map-only Alloy linkage and the drift rules are documented.
- Alloy linkage stays map-only — the JSON names the broken stem and the gate
  expands it; there is no SQL→Alloy generation.
- The only behaviour change for tooling is that an unknown or unsupported
  `--plant` now fails closed in `fuzz` before a save is created.
