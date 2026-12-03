# Evidence — issue #971

- Issue: https://github.com/waigore/footballsim/issues/971
- PRs: https://github.com/waigore/footballsim/pull/995 (merged)
- Platform(s) exercised: Linux headless (Godot 4.7.2); shared sim/data layer plus
  the hub's own `LeaguePlanSheet.layout`, no OS-specific path.

## Expected

One block per competition on Today's Fixtures. All Champions League Q1 rows sit
under a single heading, then all Conference League Q1 rows under theirs, even
when both competitions kick off at 12:30 / 15:00 / 17:30.

## Proof

### Cause

`LeagueFixtures.on` returns the day ordered by competition, but
`_in_save_order` re-sorted by save order then `kickoff`, `kickoff_time`, `id`.
UEFA qualifying competitions are not in the save's active list, so they share
the fallback rank and interleave by time; `LeaguePlanSheet.layout` emits a
`league_head` on every competition change.

### Logs

```text
$ gd-tools test tests/test_multi_league.gd
| Total | Passed | Failed | Skipped |
|    17 |     17 |      0 |       0 |
[OK] All 17 test(s) passed.
```

`test_unsaved_competitions_keep_one_block_per_league` feeds an interleaved day
(`UCL-Q1` 12:30, `UECL-Q1` 12:30, `UCL-Q1` 15:00, `UECL-Q1` 15:00, `UCL-Q1`
17:30) through `_in_save_order` and the real `LeaguePlanSheet.layout`:

- block order: `["UCL-Q1", "UECL-Q1"]` — one switch, not four;
- heading order: `["UCL-Q1", "UECL-Q1"]` — one heading per competition.

Mutation check (source reverted, test file kept):

```text
$ git stash push -- scripts/data/league_fixtures.gd
$ gd-tools test tests/test_multi_league.gd --test test_unsaved_competitions_keep_one_block_per_league
1 failed, 0 passed, 0 skipped
Error: 1 test(s) failed         # "an interleaved kick-off reopens a league's block mid-day"
```

Tier-1 impacted selection also green:

```text
$ gd-tools test tests/test_interest_constraints.gd tests/test_league_interest.gd
| Total | Passed | Failed | Skipped |
|    22 |     22 |      0 |       0 |
```

## Notes

- Fix: `_in_save_order` tie-breaks on `competition_id` after the save-order rank.
  Active competitions keep the save order; unknown ones group and sort by id.
- Acceptance boxes: one heading per competition per day, and no identical
  heading twice on one hub — both asserted by the new case.
- Wiki rules: silent on this (pure UX ordering); no design record needed.
