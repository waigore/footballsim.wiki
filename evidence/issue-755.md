# Evidence — issue #755

- Issue: https://github.com/waigore/footballsim/issues/755
- PRs: https://github.com/waigore/footballsim/pull/789 (merged)
- Platform(s) exercised: macOS arm64 — headless Godot 4.7 sim (`fire`/`exercise_option`
  transcripts) and the real game scene for the transfer-hub layout at desktop
  (1600×900) and a touch handset (913×411 at 2×). The `EXERCISE` door uses the
  shared tap height, so it is finger-sized on phone as every other transfer door.

## Expected

- A loan sheet names the buy kind and the trigger in plain words.
- An obligation converts only when its stated reading says it should; its four
  triggers (`appearances_n`, `league_position`, `club_promoted`, `season_end`)
  are spelled out.
- An option never auto-fires from a trigger; it converts only via god or a
  need-based AI exercise that still respects normal cash and FFP.
- The transfer hub carries an `EXERCISE` door on an option.

## Proof

### Screenshots

The `ON LOAN` band in the transfer hub with an **option** loan: `ENDS <date>` and
an `EXERCISE` door (a compulsory buy shows no `EXERCISE`, an optional one no
longer shows `RECALL`):

![Transfer hub, desktop](images/issue-755-transfer-hub-desktop.png)

The same band on a touch handset (913×411 at 2×): the `EXERCISE` door keeps its
full tap height.

![Transfer hub, phone](images/issue-755-transfer-hub-phone.png)

### Engine transcript

A headless run of the new engine path (`market_loan_obligations.gd` /
`market_loans.gd`, seed 7550):

```text
obligation sealed=active; fire(appearances_n target 10, 12 apps) := 1
option sealed=active;     fire(season_end, league unfinished)     := 0
option under no cash := state=<none> reason=no_cash
option god exercise with cash := state=converted deal_kind=loan_option deal_state=signed
plain loan with a trigger sealed=active; fire(league over)        := 0
obligation without a trigger := code=loan_buy_terms detail=an obligation needs a trigger
```

This shows, line by line: an obligation fires its appearance trigger; an option
does **not** auto-fire from a trigger (the loanee's league is not over); an
option with no cash is refused `no_cash`; with cash, god's exercise converts a
`loan_option` deal and signs it; a plain loan with a trigger never converts; and
an obligation with no trigger is refused at seal.

### Code-path tests

`tests/test_market_loans.gd` — 27 tests, all pass. New cases:

- `test_an_option_never_auto_fires_from_a_trigger`
- `test_an_obligation_needs_a_trigger`
- `test_a_trigger_on_a_none_loan_never_converts`
- `test_god_exercises_an_option_through_the_permanent_path`
- `test_an_option_pays_under_normal_cash_rules`
- `test_the_market_ai_exercises_an_option_only_by_need`

`tests/test_market_ui.gd` — 20 tests, all pass; new
`test_an_option_loan_shows_an_exercise_door`.

`tests/test_market_constraints.gd` — 35 tests, all pass; new plants
`option_auto_convert` (C-OBLIG-02), `obligation_no_trigger` (C-OBLIG-03) and
`option_conversion_free` (C-OBLIG-04).

Full tier-1 impacted set — 374 tests pass. Registry lints (`check_market_constraints
--check/--plants/--oracle`, `check_constraints_all`, `lint_no_comments`,
`lint_tools_hygiene`, `lint_arch`, `lint_docs_words`) are green.

## Notes

- Wiki follow-ups done in this push: Transfers (Loans), Market AI, Market
  constraints, UX — Transfer hub, plus Design Record
  [DR-20261130-08](dr-20261130-08) and the Design Changelog / index.
- Formal verification: `C-OBLIG-02` (an option never auto-fires from a trigger),
  `C-OBLIG-03` (an obligation names a trigger) and `C-OBLIG-04` (an option pays
  normal cash and FFP) added to the registry, the prose mirror, the ownership map
  and the plant corpus, all tier A. `C-LOAN-07` (a parent sale while loaned) now
  exempts the option conversion alongside the obligation one, since both are
  legitimate buy-outs through the parent.
