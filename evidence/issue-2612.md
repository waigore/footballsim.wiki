# Evidence — issue #2612

- Issue: https://github.com/waigore/footballsim/issues/2612
- Parent container: https://github.com/waigore/footballsim/issues/2611
- PRs: https://github.com/waigore/footballsim/pull/2615 (merged palette helper, Option B theming, screen mapping and unit tests), https://github.com/waigore/footballsim/pull/2631 (Player/Manager palette cases and live-refresh tests)
- Design Record: [DR-20261225-17](dr-20261225-17)
- Platform(s) exercised: Linux headless Godot 4.7.2 (`gd-tools test`, `lint_no_comments.py`, `lint_ui.py`, `lint_arch.py`, `make_ui_palette.py --check`, `test_catalogue.py`) and rendered captures at 1600x900 desktop, 411x914 phone portrait and 913x411 compact phone landscape

## Expected

`WikiClubPalette` deterministically derives a contrast-safe club accent palette (`{bar, ink, wash, surface, secondary, active}`) for all 2,387 seeded clubs and custom clubs, and Club wiki pages (`WikiTeam`) render Option B club-colour theming on desktop and compact phone: 4px top ribbon, hero wash, two-tone primary/secondary swatch, country flag as secondary metadata, tinted KPI summary card, club-accented section ticks/rules, bars, doors, sticky table headers and scrollbar. `scripts/ui/wiki_club_palette.gd` is mapped to `encyclopedia` in `tools/ux_vlm/screens.yaml`, and static lints plus `ux-vlm` pass.

## Proof

### Screenshots

Captures come from the real encyclopedia Club page over a generated save with the Premier League and La Liga active. In every capture the themed page paints the 4px top ribbon, the club-tinted hero wash, the two-tone swatch next to the flag and title, the tinted KPI summary card with club top edge and highlighted headline figures, club-accented section ticks and rules, and the club-coloured scrollbar thumb. Contrast holds for the dark and bright edge clubs.

#### Red — Arsenal (`ENG-ARS1`, primary `#ef0107`, shorts `#ffffff`)

![Arsenal club page on desktop](images/issue-2612-red-desktop.png)

![Arsenal club page on phone portrait](images/issue-2612-red-phone-portrait.png)

![Arsenal club page on compact phone landscape](images/issue-2612-red-phone-landscape.png)

#### Navy — Chelsea (`ENG-CHE1`, primary `#034694`, shorts `#ffffff`)

![Chelsea club page on desktop](images/issue-2612-navy-desktop.png)

![Chelsea club page on phone portrait](images/issue-2612-navy-phone-portrait.png)

![Chelsea club page on compact phone landscape](images/issue-2612-navy-phone-landscape.png)

#### Black/dark — Newcastle United (`ENG-NEW1`, primary `#241f20`, shorts `#ffffff`)

![Newcastle United club page on desktop](images/issue-2612-dark-desktop.png)

![Newcastle United club page on phone portrait](images/issue-2612-dark-phone-portrait.png)

![Newcastle United club page on compact phone landscape](images/issue-2612-dark-phone-landscape.png)

#### White — Fulham (`ENG-FUL1`, primary `#ffffff`, shorts `#000000`)

![Fulham club page on desktop](images/issue-2612-white-desktop.png)

![Fulham club page on phone portrait](images/issue-2612-white-phone-portrait.png)

![Fulham club page on compact phone landscape](images/issue-2612-white-phone-landscape.png)

#### Yellow — Villarreal (`ESP-VIL1`, primary `#ffff00`, shorts `#ffffff`)

![Villarreal club page on desktop](images/issue-2612-yellow-desktop.png)

![Villarreal club page on phone portrait](images/issue-2612-yellow-phone-portrait.png)

![Villarreal club page on compact phone landscape](images/issue-2612-yellow-phone-landscape.png)

### Logs

```text
gd-tools test tests/test_wiki_club_palette.gd tests/test_wiki_model.gd -> PASS (22/22 tests, 4.48s)
  neutral fallback for empty/transparent colours; themed WikiRow card surface/top edge, section tick, bar fill, neutral 2-arg default
  all 2,387 seeded clubs: themed, deterministic, clamped bar [0.32, 0.90], ink [0.48, 0.85], secondary [0.28, 0.92], active [0.48, 0.88], wash 0.08/0.16 blend, surface 0.08 blend
  counts: 139 clubs L < 0.12 and 68 clubs L > 0.80 under Color.get_luminance()
  edge clubs ARG-ACA1, GER-BOC1, ESP-RMA1, ESP-VIL1, ENG-FUL1, ENG-ARS1 and a custom club clear 4.5:1 ink contrast
  WikiTeam page payload carries a themed palette and exactly one summary card kv block; League page stays neutral
python3 tools/lint/lint_no_comments.py -> OK (1400 in-scope .gd files comment-free)
python3 tools/lint/lint_ui.py -> OK (canvas points 180, outside allowlist 0)
python3 tools/lint/lint_arch.py -> OK
python3 tools/ui/make_ui_palette.py --check -> OK
python3 tools/ux_vlm/test_catalogue.py -> OK
tools/ux_vlm/screens.yaml -> scripts/ui/wiki_club_palette.gd mapped under encyclopedia
```

Capture poses (rendered with `tools/shots/run.gd` under Xvfb):

```text
desktop 1600x900 -> design=(1280, 720) compact=false
phone portrait 411x914 -> design=(323.7637, 720) compact=false
compact phone landscape 913x411 -> design=(913, 411) compact=true
```

## Notes

The palette helper, Option B header/body theming, `screens.yaml` mapping and unit tests merged in PR #2615; the Player/Manager palette cases and live-refresh tests in PR #2631. Design Record DR-20261225-17 and the `ux-visual-rubrics` wiki follow-up are pushed on the wiki.

Acceptance mapping: palette determinism/clamping and all 2,387 seeded clubs plus custom clubs are covered by `tests/test_wiki_model.gd` (merged in #2631) and `tests/test_wiki_club_palette.gd`; Option B theming on desktop and compact phone is shown in the screenshots above; `screens.yaml` maps the helper to `encyclopedia`; the PR #2615 gate (including `ux-vlm` encyclopedia screenshots) passed on merge.

At the 411x914 portrait pose the page uses the existing non-compact body layout, whose competition/manager chip row is sized for eight chips per row; that layout is unchanged by #2612. The compact phone layout (913x411, `compact=true`) renders the full chip labels.
