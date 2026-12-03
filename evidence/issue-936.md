# Evidence — issue #936

- Issue: https://github.com/waigore/footballsim/issues/936
- PRs: https://github.com/waigore/footballsim/pull/1000
- Platform(s) exercised: desktop (headless simulation) and the save schema

## Expected

An auto-settled fixture can mark an own goal without moving the scoreline. The
man named is a defender on the side that conceded, the keeper included; any
assist is an attacker on the side that gained the goal; a penalty is never also
an own goal; and the same seed rebuilds the same mark. The report and the
roundup mark the man `(OG)` under the side that gained it, and the player's
match-by-match row reads `1 OWN GOAL` for the defender and `1 ASSIST` for the
helper, on a watched night and an auto night alike.

## Measurement (the share comes from the watcher)

`tools/own_goal_sweep.gd` plays whole watched matches on fixed seeds (1 to 48)
and reads each goal's own-goal flag off the engine's own `goal_sheet`:

```text
TOTAL seeds=48 matches=48 goals=143 own=5 share=0.0350 (1 in 29)
```

So the auto constant is `OWN_GOAL_SHARE = 0.035`. The same seed range prints the
same ratio, so a future change to the engine's own-goal rate can re-run this and
move the constant with it.

## Proof

### A settled season (auto path)

`tools/own_goal_shots.gd` settles six days of a generated season and runs the
match-report oracle over the saved events:

```text
EVIDENCE goals=192 own=6
LINE 51' M. Cho
LINE 70' S. Ajayi
LINE 76' T. Iroegbunam
LINE 7' J. Egan (OG)
LINE 8' R. Gravenberch
LINE 46' A. Isak (F. Wirtz)
LINE 47' A. Isak (C. Gakpo)
PLAYER J. Egan
PART 1 OWN GOAL
ORACLE report_ok=true clips_ok=true
```

- The report shows `7' J. Egan (OG)` under the side that gained the goal.
- The tagged defender's player row reads `1 OWN GOAL`.
- The scoreline is unchanged: `C-MATCH-14` (goal events number the saved score)
  and the clips checks pass.
- The mark is lawful: `C-MATCH-27` (A), its seeded fuzz (B) and its Alloy model
  (C) all pass.

### Tests

All of the following pass on the branch:

- `tests/test_league_rules.gd` — the draw: a goal for the gaining side, a
  defender on the conceding side, an assist from the benefiting side, the same
  seed rebuilding the mark, and the scoreline never moving.
- `tests/test_match_report_constraints.gd` — `C-MATCH-27` oracle cases and the
  two new plants.
- `tests/test_match_report_fuzz.gd` — the seeded fuzz over 60 fixtures.
- `tests/test_goal_highlights.gd` — the own-goal clip is marked and credited to
  the gaining side.
- `tests/test_league_sheets.gd` — the `(OG)` report line on a flagged goal row.
- `tests/test_wiki_player_log.gd` — `1 OWN GOAL` beside his own goals.
- `tests/test_league_save.gd` — the flag survives a reopen, and an older save
  gains the columns.

### Formal verification

- Registry: `data/match_report_constraints.json` holds `C-MATCH-27` (A, B, C);
  the prose mirror is `data/match_report_constraints.md`.
- Oracle: `MatchReportEventChecks._own_goal`.
- Fuzz: `tests/test_match_report_fuzz.gd`.
- Alloy: `tools/formal/match_report/model.als` with broken variants
  `own_goal_by_gaining_side` and `own_goal_on_penalty`.

## Notes

The tag is presentation only — the scoreline is still the Poisson sample's — so
a watched night and an auto night show the same kinds of line, which is what the
player dashboard promises.
