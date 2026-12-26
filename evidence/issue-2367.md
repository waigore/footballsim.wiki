# Evidence — issue #2367

- Issue: https://github.com/waigore/footballsim/issues/2367
- Parent container: https://github.com/waigore/footballsim/issues/2364
- PRs: https://github.com/waigore/footballsim/pull/2683 (merged)
- Platform(s) exercised: Linux headless Godot 4.7.2 tests at desktop 1280×760 and phone 411×914 layout widths; Linux Xvfb Godot 4.7.2 captures at 1600×900 desktop and touch-layout phone; CI Linux/xvfb live UX catalogue captures at 1600×900

## Expected

Show Sweden on every nation, calendar-year league, play-off, cup, Europe,
transfer, and matchday/squad surface on desktop and mobile:

- New League wizard: Sweden with `ASV` / `SUP` cascade and `SVC` under cups
- League/table hubs: calendar-year label, `UCL` / `UECL` / promotion / play-off / relegation bands
- Rules sheet: SvFF tiebreak order, calendar-year season, two-stage play-off and homegrown notes, cross-cycle UEFA source
- Two-stage play-off podium lines and the `ASV`-only skip note when `SUP` is inactive
- 64-club `SVC` bracket, single-leg rounds, Strawberry Arena final venue, no Super Cup
- Europe and encyclopedia: cross-cycle source caption and calendar-year Swedish pages
- Transfer Hub: `SWE` windows (`01-29..03-25`, `07-07..08-31`)
- Matchday/squad cue for the SvFF *hemmafostrade* rule (≥50% homegrown, max 9 non-homegrown)

## Proof

### Tests

```text
$ gd-tools test tests/test_sweden_ux.gd
=> All 8 test(s) passed.

$ gd-tools test tests/test_shots_catalogue.gd
=> All 4 test(s) passed.

Local impacted tier-1 run (54 suites): 859 + 313 tests passed, 0 failed.
CI tier-1 impacted + 80% patch: all six shards and the gate passed.
CI ux-vlm: Evidence SHA-256 matched live captures for 6 screens; VLM pass.
```

The new Swedish UX suite asserts the Swedish labels and switcher codes, the two-floor
setup cascade, `ASV`/`SUP` table bands and phone/wide legends, the SvFF rules notes,
tiebreak chain and `SOURCE · ASV 2026 FINAL TABLE + SVC … WINNER` caption, the
calendar-year hub state and encyclopedia eyebrows, the `MIN 50% HOMEGROWN · MAX 9
NON-HOMEGROWN` registration cue and pre-match SvFF notice, the two-stage play-off podium
lines and `ASV`-only skip note, the Svenska Cupen round rail, final venue and `UEL Q2`
billing, and the `SWE` Transfer Hub windows.

### Repository gates

```text
python3 tools/lint/lint_arch.py --require-rules-tests
=> arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python3 tools/lint/lint_no_comments.py
=> All 1425 in-scope .gd files are comment-free.

python3 tools/lint/lint_docs_words.py
=> All 41 docs ≤ 500 words.

python3 tools/lint/lint_ui.py
=> ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

python3 tools/lint/lint_tools_hygiene.py
=> All 61 tools/**/*.gd filenames are clean and no caller cites a retired tool path.

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
=> under cap — OK to open one PR for this diff

python3 tools/ci/select_impacted_tests.py --check-complete
=> graph impact complete (1131 .gd files, 4 hubs)
```

### Sweden season capture log

```text
WIZARD floors=["ASV", "SUP"]
HUB competitions=["ASV", "SUP"] label=2026
TABLE tab=ASV bands=["ucl", "uecl", "barrage", "relegation"] labels=["UCL", "UECL", "PLO", "REL"] switcher=SWE
TABLE tab=SUP bands=["promotion", "playoff", "relegation"] labels=["UP", "PLO", "REL"] switcher=SWE2
RULES target=SUP/SUP chain=["POINTS", "GOAL DIFFERENCE", "GOALS FOR", "HEAD-TO-HEAD POINTS", "HEAD-TO-HEAD GOAL DIFFERENCE", "HEAD-TO-HEAD GOALS FOR", "CLUB NAME"]
CUPS ["SVC"]
CUP SVC rounds=R1, R32, R16, QF, SF, F
EUROPE source_notes=["SOURCE · ASV 2026 FINAL TABLE + SVC 2026-27 WINNER"]
WINDOW SWE {"open": true, "country": "SWE", "code": "SvFF", "opens_on": "2026-07-07", "closes_on": "2026-08-31"}
PODIUM status=complete mode=podium brackets=["SUP"]
```

### Sweden surface screenshots (working-tree capture, 1600×900)

![New League setup with the Sweden two-tier floor picker](images/issue-2367-sweden_wizard.png)
![Swedish hub with both tiers active and the 2026 calendar-year label](images/issue-2367-sweden_hub.png)
![Allsvenskan table with SWE/SWE2 switcher and UCL/UECL/PLAY-OFF/RELEGATION bands](images/issue-2367-sweden_table_asv.png)
![Superettan table with UP/PLAY-OFF/RELEGATION bands](images/issue-2367-sweden_table_sup.png)
![Allsvenskan rules sheet with SvFF tiebreak order, calendar-year, homegrown, play-off and source notes](images/issue-2367-sweden_rules_asv.png)
![Superettan rules sheet with the two-stage play-off and homegrown notes](images/issue-2367-sweden_rules_sup.png)
![Svenska Cupen hub with no Super Cup](images/issue-2367-sweden_cups.png)
![Svenska Cupen final round with Strawberry Arena, Solna and UEL Q2 billing](images/issue-2367-sweden_cup_final.png)
![Europe hub on a Swedish save](images/issue-2367-sweden_europe.png)
![Transfer Hub SWE summer window](images/issue-2367-sweden_transfers.png)
![Season podium](images/issue-2367-sweden_podium.png)
![Superettan two-stage play-off podium lines and legs](images/issue-2367-sweden_podium_playoff.png)
![Allsvenskan encyclopedia page with 2026 calendar-year label](images/issue-2367-sweden_wiki_asv.png)
![Superettan encyclopedia page](images/issue-2367-sweden_wiki_sup.png)
![AIK registration block with the SvFF matchday homegrown cue](images/issue-2367-sweden_wiki_team.png)

### Mobile screenshots (touch layout)

![Phone Sweden setup wizard](images/issue-2367-sweden_phone_wizard.png)
![Phone Allsvenskan table with PLAY-OFF legend](images/issue-2367-sweden_phone_table_asv.png)
![Phone Superettan table with UP/PLAY-OFF/RELEGATION legend](images/issue-2367-sweden_phone_table_sup.png)
![Phone Superettan rules sheet](images/issue-2367-sweden_phone_rules_sup.png)
![Phone Svenska Cupen final](images/issue-2367-sweden_phone_cup.png)
![Phone season podium](images/issue-2367-sweden_phone_podium.png)

### UX catalogue screens (live captures, 1600×900)

| screen | evidence URL |
|---|---|
| league-hub | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-league-hub.png |
| league-cups | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-league-cups.png |
| league-podium | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-league-podium.png |
| league-table | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-league-table.png |
| pre-match | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-pre-match.png |
| encyclopedia | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2367-encyclopedia.png |

```text
$ xvfb-run -a --server-args="-screen 0 1920x1080x24" godot --path . --resolution 1600x900 \
    --script res://tools/shots/run.gd -- \
    --theme=ux_catalogue_shots --screens=league-hub,league-table,league-cups,league-podium,pre-match,encyclopedia --audit-geometry
SHOT pre-match          (1600, 900) density=1.25 path=res://shots/ux_vlm/pre-match.png
SHOT league-hub         (1600, 900) density=1.25 path=res://shots/ux_vlm/league-hub.png
SHOT league-table       (1600, 900) density=1.25 path=res://shots/ux_vlm/league-table.png
SHOT league-podium      (1600, 900) density=1.25 path=res://shots/ux_vlm/league-podium.png
SHOT league-cups        (1600, 900) density=1.25 path=res://shots/ux_vlm/league-cups.png
SHOT encyclopedia       (1600, 900) density=1.25 path=res://shots/ux_vlm/encyclopedia.png
EXIT density=1.25 window=(1600, 900) want=6
GEOMETRY_AUDIT OK screens=6 findings=0
```

## Notes

- UI reads the sim/data helpers already shipped by the Swedish Data (#2366), Sim (#2365),
  and Wiki (#2368) sub-issues: `LeagueTableChrome` labels the Swedish play-off band,
  `CompetitionProjectionDomestic` adds the homegrown and `ASV` play-off notes,
  `CompetitionProjectionRules` adds the `ASV`-only skip note, `LeaguePodiumModel` renders
  the `sweden_playoff` lines, `WikiLeague` reads the Swedish calendar year, and
  `WikiRegistration`/`PreMatchModel` carry the SvFF matchday cue.
- The `SVC` cup view adds the existing qualification-line helper for Sweden; no Super Cup
  exists for Sweden, and the seeded Strawberry Arena final venue flows through
  `CupHosting`.
- The UX catalogue screenshots are the CI `ux-vlm-shots` artifact from the PR run so
  their SHA-256 matches the PR gate's live captures.
- PR #2683 merged 2026-12-26 (squash 5d4bd2d1); all required checks green.
