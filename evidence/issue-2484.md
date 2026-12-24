# Evidence — issue #2484

- Issue: https://github.com/waigore/footballsim/issues/2484
- PR: https://github.com/waigore/footballsim/pull/2496
- Platform(s) exercised: desktop 1600×900, tablet 1024×600, phone landscape 913×411 and phone portrait 411×914 design space; Godot 4.7.2; generated season seed 4421; real game scene via `scenes/main.tscn`; gd-tools headless test suite; UI playtest robot on desktop, phone landscape and phone portrait.

## Expected

The display-currency switch leaves every club encyclopedia page and becomes a fourth `CURRENCY` row under `MATCH VIEW` in `Main menu → Settings`. The row lists the four configured codes in default-first order (`£ GBP`, `€ EUR`, `$ USD`, `A$ AUD`), generated from `data/market_rules.json`, with the saved code gold. Picking a currency updates the highlight at once, writes only `ui/currency`, leaves the other preferences untouched, survives a restart, ignores unknown codes and falls back to `GBP` on a missing or corrupt value. Every money surface formats at render time in the chosen currency while stored pounds, deal conversion and rules stay unchanged; A-League salary-cap lines stay in `AUD`. The club `FINANCES` block carries no currency row. The layout fits all four viewports with 44-unit controls, no overlap or clipped labels, and the narrow portrait card stacks the `CURRENCY` title above its buttons.

## Proof

| Acceptance item | Proof |
|------------------|-------|
| Design Record page + Design Records index + Design Changelog | [DR-20261224-06](../dr-20261224-06), [Design Records](../design-records), [Design Changelog](../design-changelog) |
| Wiki follow-up updated | [Finances](../finances), [UX — Settings](../ux/settings), [UX](../ux), [UX — Transfer hub](../ux/transfer-hub) |
| Club pages lose the currency row; no `currency:*` door, route or setter | Screenshots below; `tests/test_market_finance.gd` (`test_the_club_page_offers_no_currency_setting_door`), `tests/test_wiki_screen.gd` (`test_the_peeled_sync_keeps_page_doors_and_interest`) |
| Settings fourth `CURRENCY` row, order, labels, highlight, persistence isolation, unknown ignored, fallback `GBP` | `tests/test_ui_settings_screen.gd` (row order and labels, chosen highlight, saving only currency, missing/corrupt fallback), `tests/test_menu_nav.gd` (`test_settings_currency_click_saves_only_the_currency`) |
| Layout passes on `1600x900`, `1024x600`, `913x411` and `411x914` | Screenshots below; `tests/test_ui_settings_screen.gd` (`test_the_card_fits_below_the_title_on_every_viewport`, tap floor, card enclosure, no overlap); `GEOMETRY_AUDIT OK screens=8 findings=0` |
| All money surfaces format in the chosen currency; stored amounts and rules unchanged; A-League stays `AUD` | `tests/test_market_finance.gd` (AUD formatting, currency switch changes only the symbol, `C-MONEY-05` unchanged) and the existing market suites |
| UX visual check and UI playtest robot pass for Settings and club pages | `python3 tools/ux_vlm/test_catalogue.py` OK; `GEOMETRY_AUDIT OK screens=8 findings=0`; `UI_ROBOT OK visited=31/37 findings=0 wall=29.7s` on desktop, phone landscape and phone portrait |
| Existing Settings, match-mode, HUD, menu-nav, league-sheet and club-page tests pass | Logs below |

### Logs

```text
$ gd-tools test --coverage --parallel 4 --timeout 240 \
    tests/test_ui_settings_screen.gd tests/test_menu_nav.gd \
    tests/test_market_finance.gd tests/test_wiki_screen.gd \
    tests/test_match_mode.gd tests/test_hud_toggle.gd \
    tests/test_league_sheets.gd tests/test_ui_menu_screen.gd \
    tests/test_wiki_season.gd tests/test_ui_playtest_robot.gd
Total: 381  Passed: 381  Failed: 0  Skipped: 0  Duration: 74.27s
[OK] All 381 test(s) passed.

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
TOTAL: 159 changed lines, 158 covered, 1 uncovered (99%)
Patch coverage gate: PASS (99% vs 80% required)

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

$ godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- \
    --theme=ux_catalogue_shots \
    --screens=main-menu,settings,quit-confirm,custom-clubs,custom-club-editor,custom-competitions,custom-competition-editor,encyclopedia \
    --audit-geometry
SHOT main-menu          (1600, 900)
SHOT settings           (1600, 900)
SHOT quit-confirm       (1600, 900)
SHOT custom-clubs       (1600, 900)
SHOT custom-club-editor (1600, 900)
SHOT custom-competitions (1600, 900)
SHOT custom-competition-editor (1600, 900)
SHOT encyclopedia       (1600, 900)
GEOMETRY_AUDIT OK screens=8 findings=0

$ godot --headless --path . --script res://tools/e2e/ui_playtest.gd
UI_ROBOT viewport=desktop seed=1400 visited=31 findings=0 wall=9.7s
UI_ROBOT viewport=phone_landscape seed=1401 visited=31 findings=0 wall=19.9s
UI_ROBOT viewport=phone_portrait seed=1402 visited=31 findings=0 wall=29.7s
UI_ROBOT OK visited=31/37 findings=0 wall=29.7s

$ python3 tools/lint/lint_arch.py --require-rules-tests
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

$ python3 tools/lint/lint_no_comments.py
All 1334 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 22 files (max 64), 532 churn (max 2880), 33 suites (max 80)
estimate: under cap — OK to open one PR for this diff
```

### Screenshots

Settings — desktop `1600x900` (full pose, four rows, `£ GBP` gold):

![Settings desktop 1600x900](images/issue-2484-settings-desktop-1600x900.png)

Settings — tablet `1024x600` (compact pose, captions and scale hidden, four rows fit):

![Settings tablet 1024x600](images/issue-2484-settings-tablet-1024x600.png)

Settings — phone landscape `913x411` (compact pose, `CURRENCY` inline):

![Settings phone landscape 913x411](images/issue-2484-settings-phone-landscape-913x411.png)

Settings — phone portrait `411x914` (narrow card, `CURRENCY` title stacked above the four buttons):

![Settings phone portrait 411x914](images/issue-2484-settings-phone-portrait-411x914.png)

Settings — desktop `1600x900` after picking `€ EUR` (highlight moves at once):

![Settings desktop EUR](images/issue-2484-settings-desktop-eur.png)

Club encyclopedia — desktop `1600x900` (`FINANCES` block, no currency row):

![Club FINANCES desktop 1600x900](images/issue-2484-club-desktop-1600x900.png)

Club encyclopedia — phone landscape `913x411` (`FINANCES` block, no currency row):

![Club FINANCES phone landscape 913x411](images/issue-2484-club-phone-landscape-913x411.png)

Club encyclopedia — desktop `1600x900` with `€ EUR` selected (money re-renders in euros, stored pounds unchanged):

![Club FINANCES desktop EUR](images/issue-2484-club-desktop-eur.png)

## Notes

Formal verification is N/A per the issue: this is a pure UI relocation of the existing global display preference. Stored integer pounds, the fixed rates in `data/market_rules.json`, the pound-only rules and `C-MONEY-05` are unchanged. The UI playtest robot route now dismisses the custom-competition editor's discard confirm so it can reach the Settings and club pages; the two AFC screens are listed off the default Europe main path. The UX VLM grading itself runs in CI with the repository's inference key; the local catalogue check and geometry audit passed.
