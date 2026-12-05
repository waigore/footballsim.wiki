# Evidence — issue #1127

- Issue: https://github.com/waigore/footballsim/issues/1127
- PRs: https://github.com/waigore/footballsim/pull/1189 (merged as e03efc3c)
- Platform(s) exercised: Linux desktop (1600x900 live capture through the UX VLM catalogue) plus the headless test harness.

## Expected

A multi-competition day's Today's Fixtures shows a pinned filter strip beneath the header (`ALL` + today's competitions + `FOLLOWED` when applicable) that filters the grouped list in place, keeps per-competition headers, scrolls horizontally without squashing chips on narrow/busy days, remembers the filter across same-day navigation, resets to `ALL` on a day advance, and leaves single-competition days unchanged. Filtering never changes what `CONTINUE` or `SUGGEST WATCHES` settle.

## Proof

### Screenshots

The live catalogue capture of Today's Fixtures on a two-competition UEFA day, with the
counted strip (ALL (40), CHAMPIONS LEAGUE (14), CONFERENCE LEAGUE (26)) pinned under the
header:

![league hub with the pinned competition strip](images/ux-20261205-issue-1127-league-hub.png)

A single-competition New League day, where the strip is correctly absent:

![new league wizard](images/ux-20261205-issue-1127-new-league.png)

### Suites

```text
$ gd-tools test tests/test_hub_filter.gd
[OK] All 12 test(s) passed.

$ gd-tools test --parallel 4 \
    tests/test_hub_filter.gd tests/test_league_sheets.gd tests/test_ui_body_board.gd \
    tests/test_ui_plan_rows.gd tests/test_multi_ui.gd tests/test_league_interest.gd \
    tests/test_fixture_scheduler.gd tests/test_ui_start_board.gd
[OK] All 215 test(s) passed.   # 115 s wall, inside the tier-1 five-minute budget
```

The new suite pins: counted per-day chips (`ALL`/`UCL`/`UECL` + counts), the
single-competition day hiding competition chips while still offering `FOLLOWED`,
`FOLLOWED` combining with a competition chip and emptying to `No fixtures match
these filters.`, the whole-day hint and `SHOWING n OF m TODAY · CONTINUE PLAYS
ALL` line, distinct narrow badges across all 38 seeded competitions, a
nine-competition phone day scrolling instead of squashing (thumb-height chips),
same-day retention through the nav snapshot vs a date-change reset, the chip
doors toggling, and the strip swipe only reading inside its pinned band.

### Lints

```text
$ python tools/lint_arch.py --require-rules-tests   # clean
$ python tools/lint_ui.py                            # canvas points 170 ≤ 180
$ python tools/lint_docs_words.py                    # 33 docs ≤ 500 words
$ python tools/lint_no_comments.py                   # 739 files comment-free
$ python tools/select_impacted_tests.py --check-complete   # map complete (771 paths)
```

## Notes

- Wiki: UX — League season gains a Hub mention and a "Today's Fixtures filters"
  section; DR-20261205-03 records the design and the changelog is prepended.
- Full-day semantics are unchanged: the filter is presentation only, and the
  view-only guarantee is proven by the hint/summary assertions above.
