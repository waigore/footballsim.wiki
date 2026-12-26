# Evidence — issue #2426

- Issue: https://github.com/waigore/footballsim/issues/2426
- Parent container: https://github.com/waigore/footballsim/issues/2422
- PRs: https://github.com/waigore/footballsim/pull/2650 (merged), https://github.com/waigore/footballsim/pull/2654 (revision, merged)
- Platform(s) exercised: Linux headless Godot 4.7.2 tests at desktop 1280×760 and phone 411×914 layout widths; Linux Xvfb Godot 4.7.2 `scotland_shots` captures at 1600×900 desktop and 411×914 phone design; CI Linux/xvfb Godot 4.7.2 live UX catalogue captures at 1600×900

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

### Revision (PR #2654)

The review of #2650 found two gaps: League Two (`SL2`) lost the SPFL lower play-off
rules callouts even though its 2nd–4th enter that bracket, and the evidence captures
did not show the Scottish surfaces.

- `CompetitionProjectionDomestic.notes` now names the lower play-off on `SCH`, `SL1`
  and `SL2`, and the Scotland UX and pyramid suites assert both callouts on `SL2`.
- `tools/shots/scenarios/league.gd` adds the `scotland_shots` scenario (catalogue and
  shot names updated) which builds a real four-tier Scottish season and captures the
  setup cascade, switcher codes, tables, inactive-tier provisional labels, rules
  sheets, `SCUP`/`SLC` cup views, lower play-off podium brackets and encyclopedia
  pages at desktop and phone widths.

```text
$ gd-tools test --parallel 3 --timeout 400 tests/test_scotland_ux.gd tests/test_scotland_pyramid.gd tests/test_shots_catalogue.gd tests/test_competition_projection.gd tests/test_league_rules.gd
Total 117, Passed 117, Failed 0
[OK] All 117 test(s) passed.

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

$ xvfb-run -a --server-args="-screen 0 1920x1080x24" godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=scotland_shots
WIZARD floors=["SPL", "SCH", "SL1", "SL2"]
HUB competitions=["SPL", "SCH", "SL1", "SL2"]
TABLE tab=SCH bands=["promotion", "playoff", "barrage", "relegation"] labels=["UP", "PLO", "BARR", "REL"] switcher=SCH
TABLE tab=SL1 bands=["promotion", "playoff", "barrage", "relegation"] labels=["UP", "PLO", "BARR", "REL"] switcher=SL1
TABLE tab=SL2 bands=["promotion", "playoff", "relegation"] labels=["UP", "PLO", "REL"] switcher=SL2
RULES target=SCH/SCH notes=["SPFL PLAY-OFF LADDER · 2ND–4TH · FINAL VS PREMIERSHIP 11TH", "SPFL LOWER PLAY-OFF · UPPER 9TH v LOWER 2ND–4TH · TWO LEGS", "SPFL LOWER PLAY-OFF · LOWER WINNER SWAPS WITH UPPER 9TH", "RELEGATION HANDS THE BOTTOM PLACES TO SL1"]
RULES target=SL1/SL1 notes=["SPFL LOWER PLAY-OFF · UPPER 9TH v LOWER 2ND–4TH · TWO LEGS", "SPFL LOWER PLAY-OFF · LOWER WINNER SWAPS WITH UPPER 9TH", "RELEGATION HANDS THE BOTTOM PLACES TO SL2"]
RULES target=SL2/SL2 notes=["SPFL LOWER PLAY-OFF · UPPER 9TH v LOWER 2ND–4TH · TWO LEGS", "SPFL LOWER PLAY-OFF · LOWER WINNER SWAPS WITH UPPER 9TH", "SPFL LEAGUE TWO · CLOSED FLOOR OF 1"]
CUPS ["SCUP", "SLC"]
INACTIVE actives=["SPL", "SCH"]
PROJECT SCH pos=9 band=barrage provisional=true label=RELEGATION BARRAGE reason=1-PLACE BARRAGE · LINKED TIER INACTIVE
PROJECT SCH pos=10 band=relegation provisional=true label=RELEGATED · LINKED TIER INACTIVE reason=SL1 INACTIVE, NO SWAP
SPLIT installed=true
PODIUM status=complete mode=podium brackets=["SCH", "SL1", "SL2"] max_scroll=754
PODIUM SL1 format=scottish_lower_playoff text=Partick Thistle beat Annan Athletic in the final winner=Partick Thistle
PODIUM SL2 format=scottish_lower_playoff text=Cove Rangers beat Peterhead in the final winner=Cove Rangers
EXIT season=scotland-evidence
EXIT
```

### Desktop screenshots (`scotland_shots`)

![New League setup with the four-tier Scotland cascade](images/issue-2426-scotland-wizard.png)
![Scotland hub with four active tiers](images/issue-2426-scotland-hub.png)
![Premiership table](images/issue-2426-scotland-table-spl.png)
![Championship table](images/issue-2426-scotland-table-sch.png)
![League One table](images/issue-2426-scotland-table-sl1.png)
![League Two table](images/issue-2426-scotland-table-sl2.png)
![Championship rules sheet with the lower play-off callouts](images/issue-2426-scotland-rules-sch.png)
![League One rules sheet with the lower play-off callouts](images/issue-2426-scotland-rules-sl1.png)
![League Two rules sheet with the lower play-off callouts](images/issue-2426-scotland-rules-sl2.png)
![Championship inactive-tier table without League One](images/issue-2426-scotland-table-sch-inactive.png)
![Championship rules with provisional linked-tier labels](images/issue-2426-scotland-rules-sch-inactive.png)
![Domestic cups hub](images/issue-2426-scotland-cups.png)
![Scottish Cup first round](images/issue-2426-scotland-cup-scup.png)
![Scottish Cup bracket](images/issue-2426-scotland-cup-scup-bracket.png)
![Scottish League Cup first round](images/issue-2426-scotland-cup-slc.png)
![Season podium with all four Scottish tiers](images/issue-2426-scotland-podium.png)
![League One lower play-off bracket on the podium](images/issue-2426-scotland-podium-playoff-sl1.png)
![League Two lower play-off bracket on the podium](images/issue-2426-scotland-podium-playoff-sl2.png)
![Scottish League One encyclopedia page](images/issue-2426-scotland-wiki-sl1.png)
![Scottish League Two encyclopedia page](images/issue-2426-scotland-wiki-sl2.png)

### Mobile screenshots (`scotland_shots`)

![Phone New League setup cascade](images/issue-2426-scotland-phone-wizard.png)
![Phone Championship table](images/issue-2426-scotland-phone-table-sch.png)
![Phone League One table](images/issue-2426-scotland-phone-table-sl1.png)
![Phone League Two table](images/issue-2426-scotland-phone-table-sl2.png)
![Phone Championship inactive-tier table](images/issue-2426-scotland-phone-table-sch-inactive.png)
![Phone League Two rules sheet](images/issue-2426-scotland-phone-rules-sl2.png)
![Phone Championship provisional rules](images/issue-2426-scotland-phone-rules-sch-inactive.png)
![Phone Scottish Cup first round](images/issue-2426-scotland-phone-cup-scup.png)
![Phone League Two lower play-off bracket](images/issue-2426-scotland-phone-podium-sl2.png)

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

These are the PR #2650 `ux-vlm` catalogue captures (the generic catalogue season is
England-based); the Scottish surfaces are proven by the `scotland_shots` captures above.

![League table](images/issue-2426-league-table.png)
![Season podium](images/issue-2426-league-podium.png)

## Notes

Code changes: `LeagueTableChrome.bands_for` now keeps the barrage band for tiers with
promotion bands; `CompetitionProjectionDomestic.notes` adds the SPFL lower play-off
callout to the Championship and (PR #2654) League Two; `LeaguePodiumModel.playoff_lines`
renders the `scottish_lower_playoff` bracket headers, semi-final/final ties and swap
result, with `LeaguePodiumBody.fit_line` keeping podium note lines inside the phone
width.

Wiki follow-up for the Scottish lower tiers is already covered by the resolved Wiki
sub-issue #2423 (`DR-20261225-20`), so this UX pass leaves no wiki task open.
