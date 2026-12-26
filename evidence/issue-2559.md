# Evidence — issue #2559

- Issue: https://github.com/waigore/footballsim/issues/2559
- Parent container: https://github.com/waigore/footballsim/issues/2555
- PRs: https://github.com/waigore/footballsim/pull/2665 (merged), https://github.com/waigore/footballsim/pull/2667 (merged, review fixes)
- Platform(s) exercised: Linux headless Godot 4.7.2 tests at desktop 1280×760 and phone 411×914 layout widths; Linux Xvfb Godot 4.7.2 captures at 1600×900 desktop and touch-layout phone; CI Linux/xvfb live UX catalogue captures at 1600×900

## Expected

Expose Switzerland (`SSL`, `SCL`, `SC`) cleanly across every player-facing surface on
desktop and mobile:

- Nation picker, hub, competition index, search labels and floor setup
- `SSL` MD 33 Championship/Relegation split divider, `UCL`/`UECL`/`BARRAGE`/`REL` bands
- `SCL` `PROM`/`BARRAGE`/`REL` bands and phone legends
- FC Vaduz ineligible/pass-down indicator readable without hover-only tooltips
- Swiss Cup round rail, draw, Wankdorf final billing, pool notes and qualification line
- Swiss rules-sheet notes (33+5 split, Barrage, 64-club cup with no Super Cup, Vaduz rules)
- Europe entrants and Transfer Hub Vaduz notes
- End-of-season podium with Swiss UEFA qualifiers and the Barrage result

## Proof

### Tests

```text
$ gd-tools test tests/test_switzerland_ux.gd tests/test_ui_league_drawer.gd
Total 33, Passed 33, Failed 0, Duration 29.88s
[OK] All 33 test(s) passed.

CI tier-1 impacted + 80% patch: 64 suites across 6 shards, all green.
CI ux-vlm: Evidence SHA-256 matched live captures for 8 screens; VLM pass.
```

The new Swiss UX suite asserts the Swiss labels and setup floors, `SSL`/`SCL` table
bands and legends, the MD 33 split divider before and after lock, `SwissProjection` zones,
markers and notices (including FC Vaduz ineligible and the fourth-placed Swiss club receiving
the pass-down band), rules-sheet notes at desktop and phone widths, the Swiss Cup pool and
Wankdorf final billing, the Europe entrants and Transfer Hub notes, Barrage podium lines,
and a Swiss podium section with UEFA qualifiers and the Barrage result.

### Review fix checks (PR #2667)

```text
$ gd-tools test tests/test_switzerland_ux.gd
Total 7, Passed 7, Failed 0, Duration 19.70s
[OK] All 7 test(s) passed.

$ gd-tools test tests/test_league_ui_table.gd tests/test_league_ui.gd
Total 34, Passed 34, Failed 0, Duration 128.93s
[OK] All 34 test(s) passed.

$ gd-tools test tests/test_league_cup_ui.gd
Total 13, Passed 13, Failed 0, Duration 57.53s
[OK] All 13 test(s) passed.

CI-impacted tier-1 suites (14): all green locally.
python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 4 files (max 64), 81 churn (max 2880), 14 suites (max 80)
estimate: under cap — OK to open one PR for this diff
PR #2667 CI: static-lints, constraints-lint, tests (2 shards + 80% patch), tests-plan, build, e2e-smoke, ux-vlm, ai-bench-report all green.
```

### Repository gates

```text
python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python3 tools/lint/lint_no_comments.py
All 1418 in-scope .gd files are comment-free.

python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 26 files (max 64), 1000 churn (max 2880), 64 suites (max 80)
estimate: under cap — OK to open one PR for this diff

python3 tools/lint/lint_entity_doors.py
entity-doors: 52 surfaces clean

python3 tools/lint/lint_data_ids.py
data ids: OK (1070 scripts)

python3 tools/lint/lint_market_rows.py
market rows: OK (112 seeded competitions)

python3 tools/lint/lint_docs_words.py
All 41 docs ≤ 500 words.

python3 tools/lint/lint_sticky_heads.py
sticky-heads: 4 table layouts clean

python3 tools/lint/lint_bottom_band.py
bottom-band: 26 surfaces, 11 exemptions clean

python3 tools/lint/lint_scroll_pad.py
scroll-pad: 4 page bodies, 3 exemptions clean

python3 tools/lint/lint_tools_hygiene.py
All 61 tools/**/*.gd filenames are clean.

python3 tools/lint/lint_no_logo_assets.py
no-logo-assets-lint OK (zero SVG/raw logo assets; all logos code-drawn).
```

### Swiss season capture log

```text
WIZARD floors=["SSL", "SCL"]
SPLIT ssl installed=true
HUB competitions=["SSL", "SCL"]
TABLE tab=SSL bands=["ucl", "uecl", "barrage", "relegation"] labels=["UCL", "UECL", "BARR", "REL"] divider=CHAMPIONSHIP (1–6) / RELEGATION (7–12)
TABLE tab=SCL bands=["promotion", "barrage", "relegation"] labels=["PROM", "BARR", "REL"] divider=
RULES target=SSL chain=["POINTS", "GOAL DIFFERENCE", "GOALS FOR", "HEAD-TO-HEAD POINTS", "HEAD-TO-HEAD GOAL DIFFERENCE", "HEAD-TO-HEAD GOALS FOR", "AWAY GAMES IN DIRECT ENCOUNTERS", "CLUB NAME"]
CUPS ["SC"]
CUP SC rounds=R1, R32, R16, QF, SF, F
WINDOWS day=2026-07-01 SUI={"open": true, "country": "SUI", "code": "SFV", ...}
PODIUM status=complete mode=podium bracket=FC Lugano uefa=4 max_scroll=120
```

### Swiss surface screenshots (working-tree capture, 1600×900)

![New League setup with the Switzerland two-tier floor picker](images/issue-2559-swiss_wizard.png)
![Swiss hub with both tiers active](images/issue-2559-swiss_hub.png)
![Swiss Super League table with MD 33 split divider and bands](images/issue-2559-swiss_table_dsl.png)
![Swiss Challenge League table with PROM/BARRAGE/REL bands](images/issue-2559-swiss_table_dsl2.png)
![Swiss Challenge League rules sheet](images/issue-2559-swiss_rules.png)
![Swiss rules sheet with the focus/playoff chip](images/issue-2559-swiss_rules_playoff.png)
![Swiss Cup hub](images/issue-2559-swiss_cups.png)
![Swiss Cup round rail with Wankdorf final](images/issue-2559-swiss_cup_round.png)
![Swiss Cup bracket](images/issue-2559-swiss_cup_bracket.png)
![Europe surface](images/issue-2559-swiss_europe.png)
![Transfer Hub summer windows](images/issue-2559-swiss_transfers_summer.png)
![Transfer Hub winter windows](images/issue-2559-swiss_transfers_winter.png)
![Season podium with Swiss UEFA qualifiers](images/issue-2559-swiss_podium.png)
![Podium Barrage result and legs](images/issue-2559-swiss_podium_playoff.png)
![Swiss Super League encyclopedia league table](images/issue-2559-swiss_wiki_league.png)

### Mobile screenshots (touch layout)

![Phone Swiss Challenge League table with PROM/BARRAGE/REL phone legend and Barrage notice clear of rows and MORE BELOW](images/issue-2559-swiss_phone_table.png)
![Phone Swiss rules sheet](images/issue-2559-swiss_phone_rules.png)
![Phone podium](images/issue-2559-swiss_phone_podium.png)

### Review follow-up fixes (PR #2667)

The review found FC Vaduz's row marker named the wrong cup, the phone notice covered rows
and `MORE BELOW`, and the pass-down named an unchanged 3rd instead of the club gaining the
shifted slot. PR #2667 fixes all three:

- Marker now reads `LIE · CUP ONLY` (Vaduz qualifies via the Liechtenstein Cup, never the Swiss Cup).
- The pass-down notice and `(PASS-DOWN)` tag name the club that actually gains the slot (4th when Vaduz is 2nd).
- The table body reserves the notice band on narrow layouts, so rows and `MORE BELOW` sit above it.

![Swiss Super League table with FC Vaduz 2nd: LIE · CUP ONLY marker, ineligible band, and pass-down notice naming 4th](images/issue-2559-swiss_ssl_passdown.png)
![Swiss Super League rules sheet marking FC Lausanne-Sport SSL 4TH (PASS-DOWN) and UECL Q2](images/issue-2559-swiss_ssl_rules_passdown.png)
![Swiss Challenge League desktop table with FC Vaduz LIE · CUP ONLY marker and Barrage notice](images/issue-2559-swiss_scl_desktop.png)
![Phone Swiss Super League table with Vaduz pass-down notice above the mode bar](images/issue-2559-swiss_phone_ssl.png)

```text
SSL notice=FC VADUZ (LIE) CANNOT TAKE A SWISS UEFA PLACE · SLOT PASSES TO FC LAUSANNE-SPORT (4TH)
SSL zones: SUI-BAS1=ucl, LIE-VAD2=ineligible, SUI-GCZ1(3rd)=uecl, SUI-LS1(4th)=uecl
```

### UX catalogue screens (live captures, 1600×900)

| screen | evidence URL |
|---|---|
| league-hub | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-hub.png |
| league-cups | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-cups.png |
| league-europe | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-europe.png |
| league-transfers | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-transfers.png |
| league-podium | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-podium.png |
| league-table | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-table.png |
| league-rules | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-league-rules.png |
| encyclopedia | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-2559-encyclopedia.png |

```text
$ xvfb-run -a --server-args="-screen 0 1920x1080x24" godot --path . --resolution 1600x900 \
    --script res://tools/shots/run.gd -- \
    --theme=ux_catalogue_shots --screens=league-hub,league-cups,league-europe,league-transfers,league-podium,league-table,league-rules,encyclopedia --audit-geometry
SHOT league-hub         (1600, 900) density=1.25 path=res://shots/ux_vlm/league-hub.png
SHOT league-table       (1600, 900) density=1.25 path=res://shots/ux_vlm/league-table.png
SHOT league-rules       (1600, 900) density=1.25 path=res://shots/ux_vlm/league-rules.png
SHOT league-podium      (1600, 900) density=1.25 path=res://shots/ux_vlm/league-podium.png
SHOT league-europe      (1600, 900) density=1.25 path=res://shots/ux_vlm/league-europe.png
SHOT league-cups        (1600, 900) density=1.25 path=res://shots/ux_vlm/league-cups.png
SHOT league-transfers   (1600, 900) density=1.25 path=res://shots/ux_vlm/league-transfers.png
SHOT encyclopedia       (1600, 900) density=1.25 path=res://shots/ux_vlm/encyclopedia.png
EXIT density=1.25 window=(1600, 900) want=8
GEOMETRY_AUDIT OK screens=8 findings=0
```

![League hub](images/issue-2559-league-hub.png)
![Cups hub](images/issue-2559-league-cups.png)
![Europe hub](images/issue-2559-league-europe.png)
![Transfer hub](images/issue-2559-league-transfers.png)
![Season podium](images/issue-2559-league-podium.png)
![League table](images/issue-2559-league-table.png)
![League rules sheet](images/issue-2559-league-rules.png)
![Encyclopedia](images/issue-2559-encyclopedia.png)

## Notes

- Sim projections supply the Swiss table zones, row markers, pass-down notice, podium
  UEFA rows, cup pool lines and Europe entrants notes; UI scripts only render them.
- `LeagueChromePicker.NARROW_LABELS` carries `SSL`→`SUI`, `SCL`→`SUI2`, `SC`→`SC`, and
  `SVC`→`SVC` so the shipped competition codes stay unique; the stale drawer count
  assertion moved from 109 to 112 for the three Swiss competitions.
- Formal verification for Swiss rules and cross-border invariants lives in the Sim
  sub-issue (`#2558`); this UX issue is presentation-only (`Status: N/A`).
- The UECL cross-border entrants notes live on `SwissCrossBorder` and the Swiss UEFA
  podium rows attach in `LeagueSeasonState`, keeping `league_europe_entries.gd` and
  `league_season_summary.gd` off the diff and the heavy rollover suites out of tier 1.
- UX catalogue screenshots above were refreshed from the CI live captures so the
  Published Evidence SHA-256 matches the PR gate's capture.
- PR #2665 merged 2026-12-26; review returned it to `todo` for the three fixes above.
- PR #2667 merged 2026-12-26 (squash f7f181fe); review fixes verified, ready for review.
