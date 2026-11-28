# Evidence — issue #437

- Issue: https://github.com/waigore/footballsim/issues/437
- PR: https://github.com/waigore/footballsim/pull/485
- Platforms exercised: Linux desktop 1600x900 and phone pose 913x411 (touch layout)
- Wiki SoT: [UX — Europe](europe) · [UEFA club competitions](uefa)

## Expected

The Europe UX workstream of #433: a first-class Europe destination with the hubs,
league-phase tables, qualifying with drop badges, the knockout bracket, calendar
UEFA nights, encyclopedia hubs, continental podium, the wizard toggle (default
on), and a skippable animated draw ceremony.

## Proof

### Screenshots

Europe hub — three competition cards with stage, next night and clubs still in;
one pending-draw door plus the count of the rest; `TONIGHT` with AUTO / WATCH;
`CONTINUE`.

![Europe hub](images/issue437-europe-hub.png)

Draw ceremony — four pots, one pair at a time, `SKIP THE DRAW`; the fixtures list
fills in beside the pots.

![Draw ceremony](images/issue437-draw.png)

League phase — the 36-club table with the R16, knockout play-off and out bands and
the competition's own cut in the legend.

![League phase](images/issue437-league-phase.png)

A club's next fixtures open under its row on tap.

![League phase expanded](images/issue437-table-expanded.png)

Qualifying — round columns, both paths, both legs, the aggregate, and a drop badge
(`↓ UEL Q3`) that is itself a door to the other competition.

![Qualifying](images/issue437-qualifying.png)

Bracket — knockout play-off through the final as columns, with the settled-draw
`DRAW` door on the right.

![Bracket](images/issue437-bracket.png)

Calendar — `ALL` / `UCL` / `UEL` / `UECL` chips and a day captioned `UEFA NIGHT`
with the competition named.

![Calendar](images/issue437-calendar.png)

Phone pose — the hub at 913x411 with the same cards and doors; touch rows take the
44-unit target and the table scrolls sideways rather than truncating names.

![Phone hub](images/issue437-hub-phone.png)

![Phone table](images/issue437-table-phone.png)

Podium — `CONTINENTAL HONOURS` as its own block with each final's winner,
runner-up and score.

![Podium](images/issue437-podium.png)

### Logs

```text
$ gd-tools test tests/test_league_europe.gd tests/test_league_europe_ui.gd
7 passed, 0 failed

$ python tools/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python tools/lint_no_comments.py
All 331 in-scope .gd files are comment-free.

$ python tools/select_impacted_tests.py --base origin/main --check-complete
impact map complete (335 paths)
```

## Notes

- Every required v1 surface is exercised above on desktop; the phone pose covers
  the touch reading and the sideways-scrolling table.
- The draw is settled from the season seed before the ceremony opens, so `SKIP`
  never changes a competition; a shown draw re-reads as the settled list from the
  stage screen and is never redrawn.
- The wizard's `UEFA CLUB COMPETITIONS (2026/27)` toggle defaults on, and the load
  badge names Europe.
- Rules/UX follow-ups were completed in #434 ([DR-20261128-15](dr-20261128-15),
  [UEFA club competitions](uefa), [UX — Europe](europe)).
