# Evidence — issue #2611

- Issue: https://github.com/waigore/footballsim/issues/2611 (sub-issues #2612, #2613)
- PRs: https://github.com/waigore/footballsim/pull/2615 (merged club-colour accenting), https://github.com/waigore/footballsim/pull/2631 (tests)
- Design Record: [DR-20261225-17](dr-20261225-17)
- Platform(s) exercised: Linux headless Godot 4.7.2 (`gd-tools test`, `lint_no_comments.py`, `lint_ui.py`, `lint_arch.py`, `make_ui_palette.py --check`, `test_catalogue.py`) and rendered captures at 1600x900 desktop, 411x914 phone portrait and 913x411 compact phone landscape

## Expected

Club, Player, and Manager encyclopedia pages display a contrast-safe club-colour identity derived from the entity's live current club across header and body chrome, while League/Cup pages and unattached players or managers keep the neutral wiki look.

## Proof

### Screenshots

#### Club pages — red, navy, black, white and yellow clubs (issue #2612)

Full pose set with captions: [evidence/issue-2612](issue-2612).

| Club | Class | Desktop (1600x900) | Portrait (411x914) | Compact phone (913x411) |
|------|-------|--------------------|--------------------|-------------------------|
| Arsenal (`ENG-ARS1`) | red `#ef0107` | [desktop](images/issue-2612-red-desktop.png) | [portrait](images/issue-2612-red-phone-portrait.png) | [compact](images/issue-2612-red-phone-landscape.png) |
| Chelsea (`ENG-CHE1`) | navy `#034694` | [desktop](images/issue-2612-navy-desktop.png) | [portrait](images/issue-2612-navy-phone-portrait.png) | [compact](images/issue-2612-navy-phone-landscape.png) |
| Newcastle United (`ENG-NEW1`) | black/dark `#241f20` | [desktop](images/issue-2612-dark-desktop.png) | [portrait](images/issue-2612-dark-phone-portrait.png) | [compact](images/issue-2612-dark-phone-landscape.png) |
| Fulham (`ENG-FUL1`) | white `#ffffff` | [desktop](images/issue-2612-white-desktop.png) | [portrait](images/issue-2612-white-phone-portrait.png) | [compact](images/issue-2612-white-phone-landscape.png) |
| Villarreal (`ESP-VIL1`) | yellow `#ffff00` | [desktop](images/issue-2612-yellow-desktop.png) | [portrait](images/issue-2612-yellow-phone-portrait.png) | [compact](images/issue-2612-yellow-phone-landscape.png) |

#### Player and Manager pages — live current club and neutral fallback (issue #2613)

Full pose set (attached, loaned, transferred, caretaker, seed fallback, free agent and unemployed) on [evidence/issue-2613](issue-2613).

![Attached player page on desktop](images/issue-2613-player-attached-desktop.png)

![Free-agent player page (neutral chrome) on desktop](images/issue-2613-player-free-agent-desktop.png)

![Seated manager page on desktop](images/issue-2613-manager-attached-desktop.png)

![Unemployed manager page (neutral chrome) on desktop](images/issue-2613-manager-unemployed-desktop.png)

### Logs

```text
gd-tools test tests/test_wiki_club_palette.gd tests/test_wiki_model.gd -> PASS (22/22 tests)
  all 2,387 seeded clubs verified (139 dark L < 0.12, 68 bright L > 0.80), WCAG >= 4.5:1 on edge/custom clubs, payloads, row painting
gd-tools test tests/test_wiki_model.gd, tests/test_jobs_ui.gd, tests/test_wiki_screen.gd, tests/test_wiki_season.gd -> PASS (issue #2613 live-club cases)
python3 tools/ui/make_ui_palette.py --check -> OK
python3 tools/ux_vlm/test_catalogue.py -> OK
python3 tools/lint/lint_no_comments.py -> OK
python3 tools/lint/lint_ui.py -> OK
python3 tools/lint/lint_arch.py -> OK
```

## Notes

PR #2615 merged 2026-12-25 with squash auto-merge after the full gate (including the `ux-vlm` encyclopedia screenshot check); PR #2631 merged the Player/Manager palette and live-refresh tests. Wiki follow-up (`ux-visual-rubrics`), Design Record (`DR-20261225-17`), and Design Changelog are pushed.

Both sub-issues are complete: #2612 (palette helper, Club page Option B theming, screens mapping, screenshots) and #2613 (Player/Manager alignment to the live current club and neutral fallback). Formal verification is N/A per the issue (pure presentation colouring).
