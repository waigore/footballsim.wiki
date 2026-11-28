# Evidence — issue #380

- Issue: https://github.com/waigore/footballsim/issues/380
- PRs: https://github.com/waigore/footballsim/pull/387 (merged),
  https://github.com/waigore/footballsim/pull/404 (regression test)
- Platform(s) exercised: headless Godot 4.7.2 on macOS arm64. The observed
  playtest was desktop; this page proves the recording layer the desktop
  surfaces read, which is platform-neutral.

## Expected

Every surface that reports a match agrees: the stored result, the stored goal
events and the scorer list all describe the same goals, however the match was
watched (8x, `HIGHLIGHTS`, the `SKIP` key, or leaving the watch early).

## What was wrong

The report of a watched fixture was read out of the live commentary ring, capped
at 600 rows, and each row was resolved through `by_id` — which erases a player
the moment the bench replaces him. A goal scored before a substitution left the
record, so the playtest's 3–3 stored five goal rows: the day card counted 2–3
from those rows while the match report read 3–3 from the fixture.

#387 closed the three drop paths at the source:

| Path | Before | Now |
|---|---|---|
| Substitution | `by_id` lookup failed, the goal was skipped | `MatchEngine.report_log` stamps the scorer's stable key and name at `_emit` |
| Live ring trim | a goal older than 600 rows left the ring | the report log is never trimmed |
| Booking colour | a first yellow was filed as a red once the man was sent off | `_emit` records the colour actually shown |

`LeagueSettle.watch` / `PLSimStats.record_match` also fold player lines from the
`appeared` roster, so a replaced man keeps his apps, goals and cards.

## Proof

### The acceptance rows, pinned in one regression

`tests/test_league_season.gd` →
`test_a_fast_skipped_watch_keeps_every_goal_and_one_scoreline` (#404): a watched
fixture, a goal, that scorer substituted off, 650 commentary rows pushing the
live ring past its 600 cap, then `run_to_full_time()` — the `SKIP` /
leave-early path — recorded through `PLSimStats.record_match`.

```text
$ gd-tools test tests/test_league_season.gd --durations
│ pass │ test_league_season │ test_a_fast_skipped_watch_keeps_ev… │ 0.07s │
│ Total │ Passed │ Failed │ Skipped │ Duration │
│    19 │     19 │      0 │       0 │    1.56s │
[OK] All 19 test(s) passed.
```

It asserts the goal rows total the stored score, the substituted scorer's goal is
still in the record, and `LeagueRoundup`'s per-side goal count on the day card
equals the fixture score for both sides — the three rows of the issue's
acceptance.

### Red proof

Putting the pre-#387 `engine_events` back (read `engine.events`, resolve through
`by_id`, skip when the man is gone) fails the same test:

```text
2 failed, 17 passed, 0 skipped
test_a_fast_skipped_watch_keeps_every_goal_and_one_scoreline
  assert_eq: the recorded goal rows do not total the stored score (actual 0, expected 1)
  assert_true: the fast-skipped watch lost the goal its scorer left behind
```

### Checks on #404

```text
gd-tools test --coverage --parallel 4 --timeout 240 tests/test_league_season.gd
  Total 19  Passed 19  Failed 0  Skipped 0  1.56s
gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
  No changed executable lines
tools/lint_no_comments.py  All 283 in-scope .gd files are comment-free.
tools/lint_arch.py --base origin/main  arch-lint OK
tools/lint_docs_words.py  All 12 docs <= 500 words.
select_impacted_tests.py --check-complete  impact map complete (287 paths)
```

## Notes

| Acceptance | Where |
|---|---|
| A watched match's `match_event` goal rows total its stored score | asserted in the #404 regression for the whole fixture, both goals |
| The results card and the match report show the same scoreline | the card's per-side goal count (`LeagueRoundup.sides`) is asserted against the fixture score for home and away |
| A regression test covers a high-event-count watched match (fast-skipped) keeping every goal | 650 emitted rows, ring past 600, `run_to_full_time()`, scorer substituted off before the whistle |

The stored score itself never left the sim — `league_fixture` always held the
engine's `score`; the bug was the goal rows behind the card. Rules: wiki
[Season](https://github.com/waigore/footballsim/wiki/season) (watched-report
rule) and [DR-20261128-04](https://github.com/waigore/footballsim/wiki/dr-20261128-04).
