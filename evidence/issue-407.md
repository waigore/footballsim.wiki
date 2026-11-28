# Evidence — issue #407

- Issue: https://github.com/waigore/footballsim/issues/407
- PR: [#419](https://github.com/waigore/footballsim/pull/419) (squash-merged as b2e9b44)
- Platform(s) exercised: macOS desktop at 1600 × 900, and the handset design space at 914 × 411
- Capture: `tools/club_name_shots.gd` (generated season, seed 4070, eight matchdays played)

## Expected

- Every table that labels a club shows the full club name, in compact and full readings alike.
- A name wider than its column is shortened with an ellipsis; a clear majority of seed clubs fit uncut.
- Automated tests fail if a table surface paints a club abbreviation instead of the name.
- Nothing moves on a club chip, a crumb, the HUD or a player label.

## Proof

| Check | Where |
|-------|-------|
| League table, full reading: full names through the OVERALL column | [table full](images/issue407_table_full.png) |
| League table, compact reading: full names in the same column budget | [table compact](images/issue407_table_compact.png) |
| League table on the handset: no ellipsis, nothing crossing into `P` | [table phone](images/issue407_table_phone.png) |
| Hub planner: both clubs by full name (unchanged contract) | [hub](images/issue407_hub.png) |
| Calendar day list: full names on every row | [calendar](images/issue407_calendar.png) |
| Encyclopedia league page: full names in the league table | [encyclopedia](images/issue407_encyclopedia.png) |
| Encyclopedia latest results + club index | [encyclopedia results](images/issue407_encyclopedia_results.png) |
| Encyclopedia on the handset | [encyclopedia phone](images/issue407_encyclopedia_phone.png) |

### Widths (172 seed club names, Barlow Condensed SemiBold at size 12)

```text
MEASURE n=172 median=59 p90=81 p95=91 max=120
MEASURE main (1600, 900) club_w=460 uncut=172/172
MEASURE main (913, 411)  club_w=346 uncut=172/172
MEASURE side            club_w=142 uncut=172/172     (CLUB_MIN was 46)
MEASURE wiki            room=306   uncut=172/172     (club cell was 275)
```

### Logs

```text
SHOT issue407_hub                  (1600, 900)
SHOT issue407_table_full           (1600, 900)
SHOT issue407_table_compact        (1600, 900)
SHOT issue407_calendar             (1600, 900)
SHOT issue407_encyclopedia         (1600, 900)
SHOT issue407_encyclopedia_results (1600, 900)
SHOT issue407_table_phone          (914, 410)
SHOT issue407_encyclopedia_phone   (914, 410)
```

## Tests

- `tests/test_league_sheets.gd` — `club_label` returns the name and falls back to
  the code only for a nameless row; the side table's club column fits three of
  four probe names and ellipsises the fourth inside its column; and a source scan
  fails if any table surface names `club_abbr` / `home_abbr` / `away_abbr`.
- `tests/test_wiki_model.gd` — every club cell in the league table and in every
  `CLUB` column on the league page is a name the seed carries.
- `tests/test_wiki_season.gd`, `tests/test_wiki_player_log.gd` — the in-sim scorer
  chart and the player log name the club in full.

Tier-1 selection: 656 tests, all pass, 22 s.

## Notes

Rule recorded in [DR-20261128-13](dr-20261128-13), which supersedes the
"abbreviations stay on the league table only" clause of
[DR-20261125-17](dr-20261125-17). Club chips, the crumb, the HUD codes and player
labels are untouched: this is about tables that label a club.
