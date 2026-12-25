# Evidence — issue #2607

- Issue: https://github.com/waigore/footballsim/issues/2607
- PRs: https://github.com/waigore/footballsim/pull/2614
- Platform(s) exercised: Linux headless tests and live UX capture at 1600x900; routing and transient-state cleanup only, with desktop and mobile layouts unchanged

## Expected

Season Watch `SKIP` and `BACK`, and Auto-advance `fixtures`/`STOP` pauses from any resume sheet, land on Today's Fixtures for the current date with stale report/roundup state, report filters, delete state and page history cleared; same-day hub filters stay and reset when the clock date advances; `SKIP` leaves the briefed fixture as `FT` while other watches on the same day stay pending; `BACK` keeps its `WATCH`; `STOP` keeps `STOPPED AT <date>`.

## Proof

### Screenshots

![league-hub](images/ux-pr2614-league-hub.png)

### Logs

```text
gd-tools test tests/test_pre_match.gd tests/test_league_advance_date.gd --timeout 600 --parallel 2
133 passed, 0 failed

New coverage:
- test_skip_from_a_results_roundup_lands_on_todays_fixtures
- test_back_from_a_results_roundup_lands_on_todays_fixtures
- test_finish_auto_fixtures_pause_lands_on_todays_fixtures
- test_finish_auto_stop_from_news_lands_on_todays_fixtures

All 9 impacted suites (test_clip_wait, test_goal_highlights,
test_league_advance_date, test_league_cup_ui, test_league_interest_news,
test_league_pulse_ui, test_league_surface, test_pre_match,
test_ui_league_drawer): 347 passed, 0 failed

python tools/lint/lint_pr_size.py --base origin/main --estimate
6 files, 201 churn, 9 suites — under cap

python tools/lint/lint_no_comments.py -> 0
python tools/lint/lint_docs_words.py -> 0
python tools/lint/lint_arch.py --require-rules-tests -> 0
python tools/lint/lint_dupes.py --base origin/main -> 0
python tools/ux_vlm/test_catalogue.py -> OK
```

## Notes

Design record [DR-20261225-16](dr-20261225-16) and [UX — Pre-match](ux/pre-match), [UX — League season](ux/league-season), [UX](ux) and [Season](season) updated. The live `league-hub` capture is the `ux-vlm` freshness proof; layout and chrome did not change. No formal verification was required (transient UI state and navigation only).
