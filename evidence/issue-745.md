# Evidence — issue #745

- Issue: https://github.com/waigore/footballsim/issues/745
- PR: https://github.com/waigore/footballsim/pull/786 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS. The club page, deal
  commit and cup-tied filter are pure data read through the model the desktop and
  mobile screens paint, so the same assertions stand for both.

## Expected

- A club's UEFA List A opens a subsequent registration after its last
  league-phase fixture and closes at 23:59 on 4 February (season one 4 February
  2027).
- The door takes at most 3 new names per competition.
- The list stays at 25 and the 4 association-trained places still apply; adding
  past 25 needs an unlist.
- A fee deal still needs an open domestic window or the free-agent exception.
- Force never skips the cap or the 25 ceiling; an over-cap or over-ceiling
  signing reads `ineligible`.
- The cup-tied exception needs the player on List A after a subsequent
  submission; he stays barred from the remaining league-phase fixtures.
- The club page reads `SUBSEQUENT · OPENS 4/FEB · 0 / 3 USED` while open and
  `LIST FROZEN · CLOSED 4/FEB/2027` when shut.

## Proof

- `tests/test_squad_list.gd`
  - `test_the_subsequent_window_opens_after_the_league_phase_and_closes_on_four_february`
    — door opens after the club's last LP fixture, closes 2027-02-04, reads the
    `SUBSEQUENT` line open and `LIST FROZEN` after.
  - `test_a_subsequent_signing_joins_the_list_and_the_fourth_name_is_ineligible`
    — a subsequent signing joins List A and is stamped; a fourth name fails the
    verdict with `subsequent_cap` and a forced fourth signing reads `ineligible`.
- `tests/test_cup_tied.gd`
  - `test_a_post_league_phase_list_a_signing_frees_the_knockout` — a mere
    post-phase signing no longer frees the knockout; a subsequent List A
    registration does, and the league phase stays barred.
- `tests/test_market_constraints.gd` — registry count 49 → 50 with `C-ELIG-16`.
- Formal: `python3 tools/check_market_constraints.py --self-test/--check
  --plants/--oracle`, `tools/check_constraints_all.py --check`.
- Lint: `lint_arch.py --require-rules-tests`, `lint_docs_words.py`,
  `lint_no_comments.py`.

## Notes

The 4 February close is derived from the generated season year (the season-label
year), so later seasons use the same calendar day as the season window rolls.
The cup-tied exception now keys off the `subsequent_submission` row plus a live
List A registration, instead of the old deal-date proxy.
