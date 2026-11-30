# Evidence — issue #768

- Issue: https://github.com/waigore/footballsim/issues/768
- PR: https://github.com/waigore/footballsim/pull/790 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS. Clearance is pure sim
  data read through the deal engine the desktop and mobile screens paint, so the
  same assertions stand for both.

## Expected

- Only a move between England, Spain, Germany or Italy waits for clearance; a
  same-association move seals without it.
- Entering clearance requires an open buying window; on agree the deal stores a
  deterministic 1–5 day `clears_on` and writes a `pending` registration, with
  cash, the contract and `signed` frozen.
- The window is checked at enter only: a deal agreed on the last window day may
  clear and seal after the window has shut.
- One deterministic refuse at the published fail share fails with `NO CLEARANCE`
  and moves nothing.
- Force on a pending clear ends the wait the same day, skips the random refuse
  and does not re-impose a closed window; a failing list lands `signed` +
  `ineligible`.
- The player reads `CLEARANCE · CLEARS <day>` while pending and `NO CLEARANCE`
  on a refuse.

## Proof

### Screenshots
![Player page in clearance: the TRANSFER block reads CLEARANCE · CLEARS 2026-08-22](images/issue-768-clearance-1600.png)
![Player page with agent and bonus terms](images/issue-768-terms-1600.png)

- `tests/test_market_clearance.gd`
  - `test_a_cross_association_move_pends_for_clearance` — pend, `clears_on`, the
    `pending` registration and no move.
  - `test_a_pending_clear_freezes_cash_and_contract` — no ledger row, no cash, no
    contract while pending.
  - `test_a_clear_after_the_window_shuts_still_signs` — a clear resolved after
    the window closes still signs and moves the fee.
  - `test_force_finishes_a_pending_clear_the_same_day` — Force signs the same
    day, moves the player and never names `window_closed`.
  - `test_a_failed_clearance_moves_nothing` — the refuse names `no_clearance`,
    closes the row and moves nothing.
  - `test_the_player_page_shows_clearance_with_a_date` — the player block reads
    `CLEARANCE · CLEARS <day>`.
  - `test_the_clearance_verb_pends_clears_and_fails` — the sim verb proves all
    three outcomes.
- `tests/test_market_constraints.gd` — registry 55 → 62 with the four
  `C-CLEAR-*` predicates and their plants.
- Formal: `python tools/check_market_constraints.py --self-test/--check
  --plants/--alloy`, `tools/check_constraints_all.py --check`, and
  `tools/check_alloy.py` (model clean and satisfiable; 8 broken variants caught).
- Sim verb transcripts:

```text
$ tools/market_sim.sh clearance --inject window --json
# a clear after the buying window shut still signs
{"agreed":"clearance_pending","clearance_days":5,"clears_on":"2026-08-25","injected":"window","outcome":"signed","reason":"list_refused"}

$ tools/market_sim.sh clearance --inject clearance --json
# a refuse fails NO CLEARANCE
{"agreed":"clearance_pending","clearance_days":5,"clears_on":"2026-08-25","injected":"clearance","outcome":"failed","reason":"no_clearance"}
```

## Notes

Wiki follow-ups done: [Transfers](transfers) (International clearance; God's
three verbs), [UX — Transfer hub](transfer-hub), [Market constraints](Market-constraints),
[Design Records](design-records) and [Design Changelog](design-changelog)
([DR-20261130-09](dr-20261130-09)).
