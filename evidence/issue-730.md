# Evidence — issue #730

- Issue: https://github.com/waigore/footballsim/issues/730
- PRs: https://github.com/waigore/footballsim/pull/785 (merged)
- Platform(s) exercised: macOS arm64 (headless Godot 4.7 sim and UI sheet layout);
  the recall door uses the shared touch tap height, so it is finger-sized on
  phone as every other transfer door.

## Expected

- A loan ends on its agreed end date, or the season end when earlier; a loanee
  whose club has no fixtures left stays until his date.
- Each market day a buy-out is settled before the return; a same-day season-end
  buy-out converts instead of returning.
- God can recall on a closed window and the player can play for his parent at
  once; a recall is refused while a compulsory buy is live.
- A parent sale while the player is loaned is refused with a plain reason.
- A returned loan reopens that club's cap slots.
- Registry and prose mirror list the return predicates; the oracle checks them.

## Proof

### Screenshots

The `ON LOAN` band in the transfer hub, with `ENDS <date>` and the `RECALL`
door on an optional-buy loan:

![Transfer hub, desktop](images/issue-730-transfer-hub-desktop.png)

The same band on a touch handset (913×411 at 2×): the `RECALL` door keeps its
full tap height.

![Transfer hub, phone](images/issue-730-transfer-hub-phone.png)

### Code-path tests

`tests/test_market_loans.gd` — 21 tests, all pass. New cases:

- `test_a_loan_returns_on_its_end_date_while_fixtures_remain`
- `test_a_loan_end_past_the_season_returns_at_the_season_end`
- `test_a_same_day_season_end_buy_out_converts_instead_of_returning`
- `test_god_can_recall_on_a_closed_window`
- `test_a_recall_through_a_compulsory_buy_is_refused`
- `test_a_parent_sale_while_loaned_is_refused`
- `test_a_returned_loan_reopens_its_cap_slots`

`tests/test_market_ui.gd` — 19 tests, all pass. New cases:

- `test_the_hub_carries_the_on_loan_band_and_the_recall_door`
  (the `ON LOAN` row, the `god:recall:<loan>` door, and the recall restoring the
  parent club)
- `test_a_compulsory_loan_shows_no_recall_door`
  (no recall door on an obligation loan, and a direct recall is refused
  `recall_obligation`)

`tests/test_market_constraints.gd` — 35 tests, all pass (registry now holds 54
predicates, including `C-LOAN-03`..`C-LOAN-07`).

Impacted suite (`tools/select_impacted_tests.py --base origin/main`) — 377 tests,
all pass.

### Registry lint

```text
$ python3 tools/check_market_constraints.py --check --print-summary
54 predicates, 54 with tiers, 0 deferred, 40 plants, 1 controls, 7 alloy maps
$ python3 tools/check_market_constraints.py --alloy tools/formal/market/model.als
$ python3 tools/check_market_constraints.py --oracle scripts/sim/market/market_constraints.gd
```

Both drift gates exit 0.

## Notes

The wiki follow-ups are done: Transfers (Loans and god verbs), Market AI (no AI
recall, refused parent sale), UX — Transfer hub (`ON LOAN` band and `RECALL`
door), Market constraints (five new tier-A predicates), and the design record
[DR-20261130-06](../dr-20261130-06).
