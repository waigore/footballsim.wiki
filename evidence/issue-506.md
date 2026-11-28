# Evidence — issue #506

- Issue: https://github.com/waigore/footballsim/issues/506
- PRs: https://github.com/waigore/footballsim/pull/520
- Platform(s) exercised: desktop headless Godot 4.7 (rollover suite). Pool rebuild is
  sim-only and shared with mobile.

## Expected

After `NEW SEASON` with domestic cups on:

- the five main cups' entry pools rebuild from that season's live tiers;
- every stub keeps the same id in the same round;
- each supercup opens as champion v cup winner; a double or a missing cup sends
  the next league place, named in the stored reading;
- a country whose cup toggle is off writes nothing.

Rules: [Domestic cups and supercups §Season two and later](../domestic-cups),
[Multi-season](../multi-season) step 7, [DR-20261128-36](../dr-20261128-36).

## Proof

### Logs

`gd-tools test tests/test_season_rollover.gd` — 23 tests, all passing (≈14 s),
including:

| Test | Acceptance covered |
|------|--------------------|
| `test_season_two_pairs_the_shield_from_last_season` | Community Shield = champion + FA Cup winner; stub ids stay in the FA Cup pool |
| `test_a_double_or_missing_cup_sends_the_league_runner_up` | double and missing-cup fallbacks, named in `cup_pools` meta |
| `test_carabao_byes_follow_the_english_europe_list` | Carabao R3 follows English UEFA membership (shape 9) |
| `test_spain_reuses_the_supercopa_four_in_the_copa` | Supercopa four = Copa late R32 |
| `test_the_cups_are_redrawn_for_the_new_season` | cups redraw after rollover |

```text
Total 23  Passed 23  Failed 0  Duration ~14s
```

### Screenshots

Season-two cup surfaces from an earlier capture on this issue (desktop 1600×900).
The shield field is the rebuilt champion and cup winner:

![Community Shield field after the rollover](images/issue-506-shield.png)

![Cups hub in season two](images/issue-506-hub.png)

![FA Cup page in season two](images/issue-506-fa-cup.png)

The supercup page now draws the `FIELD` line from the stored sources, so the
pairing names why each club is there (`PL 1ST`, `FAC WINNER`, and the double or
missing-cup fallbacks):

![Community Shield field line on a rolled-over season](images/issue-506-field.png)

![The same field line on a phone](images/issue-506-field-phone.png)

## Notes

- Code: `LeagueCupPools.rebuild` rewrites domestic `competition_member` rows after
  `LeagueEuropeEntries.regenerate` and before `LeagueCupState.start`. Sources live
  in `save_meta.cup_pools`.
- `LeagueCupPools.field_line` reads those sources back as the supercup page's
  `FIELD` line; `LeagueCupView.cup` carries it and `LeagueCupSheet` paints it. A
  main cup draws none.
- Season-one priors stay frozen: rebuild runs only on rollover when that country's
  top table is archived.
- Wiki and [DR-20261128-36](../dr-20261128-36) already carried the season-two rules.
- Out of scope: UEFA entrants (#481), cup-tied.
