# Evidence — issue #2426

- Issue: https://github.com/waigore/footballsim/issues/2426
- Parent container: https://github.com/waigore/footballsim/issues/2422
- PRs: https://github.com/waigore/footballsim/pull/2650 (merged)
- Platform(s) exercised: Linux headless Godot 4.7.2 tests at desktop 1280×760 and phone 411×914 layout widths; CI Linux/xvfb Godot 4.7.2 live UX catalogue captures at 1600×900

## Expected

Surface SPFL League One (`SL1`) and League Two (`SL2`) across the New League setup,
league switcher, standings tables, play-off brackets, domestic cups (`SCUP`, `SLC`)
and the encyclopedia on desktop and mobile:

- New League setup cascades Scotland toggles `SPL` → `SCH` → `SL1` → `SL2`
- League switcher displays `SL1` and `SL2` codes cleanly
- `SCH`, `SL1` and `SL2` tables show accurate bands, rules notes, and provisional labels when lower tiers are inactive
- Lower play-off brackets, `SCUP`/`SLC` cup views, and encyclopedia pages display `SL1`/`SL2` clubs cleanly at desktop and phone widths

## Proof

### Tests

```text
$ gd-tools test tests/test_scotland_ux.gd
Total 9, Passed 9, Failed 0, Duration 2.45s
[OK] All 9 test(s) passed.

$ gd-tools test --parallel 2 --timeout 600 tests/test_japan_ux.gd tests/test_italian_pyramid.gd tests/test_korea_ux.gd tests/test_korea_caps_ux.gd tests/test_league_rules_ui.gd tests/test_norway_ux.gd tests/test_ui_cups.gd tests/test_league_cup_ui.gd tests/test_league_ui_table.gd
Total 94, Passed 94, Failed 0
[OK] All 94 test(s) passed.

$ gd-tools test tests/test_german_relegation.gd
Total 15, Passed 15, Failed 0
[OK] All 15 test(s) passed.

$ python3 tools/lint/lint_no_comments.py
All 1406 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 6 files (max 64), 429 churn (max 2880), 19 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

The suite asserts the four-tier setup cascade and labels, `SL1`/`SL2` narrow switcher
codes, `SCH`/`SL1`/`SL2` bands and phone legends (promotion, play-off, barrage,
relegation/floor), rules notes and inactive-tier provisional labels (`SCH` without
`SL1`, `SL1` without `SL2`), the four-club lower play-off ties and swap line on the
podium, `SCUP`/`SLC` cup round views and pool membership, and every Scottish
encyclopedia page and club index.

### UX catalogue screens (live captures)

| screen | evidence URL |
|---|---|
| league-table | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2426-league-table.png |
| league-podium | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2426-league-podium.png |

```text
$ xvfb-run -a --server-args="-screen 0 1920x1080x24" godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens="league-table,league-podium" --audit-geometry
SHOT league-table       (1600, 900) density=1.25 path=res://shots/ux_vlm/league-table.png
SHOT league-podium      (1600, 900) density=1.25 path=res://shots/ux_vlm/league-podium.png
GEOMETRY_AUDIT OK screens=2 findings=0
```

![League table](images/issue-2426-league-table.png)
![Season podium](images/issue-2426-league-podium.png)

## Notes

Code changes: `LeagueTableChrome.bands_for` now keeps the barrage band for tiers with
promotion bands; `CompetitionProjectionDomestic.notes` adds the SPFL lower play-off
callout to the Championship; `LeaguePodiumModel.playoff_lines` renders the
`scottish_lower_playoff` bracket headers, semi-final/final ties and swap result, with
`LeaguePodiumBody.fit_line` keeping podium note lines inside the phone width.

Wiki follow-up for the Scottish lower tiers is already covered by the resolved Wiki
sub-issue #2423 (`DR-20261225-20`), so this UX pass leaves no wiki task open.
