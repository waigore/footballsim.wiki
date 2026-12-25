# Evidence — issue #2527

- Issue: https://github.com/waigore/footballsim/issues/2527
- PRs: https://github.com/waigore/footballsim/pull/2561
- Platform(s) exercised: headless Godot desktop capture (1600×900) and phone portrait (411×914); wizard suite on desktop, phone portrait (411×914) and phone landscape (913×411)

## Expected

Every Nation field in the custom club editor — Identity, Manager, the Squad inline player editor and Review — shows `Full Name (CODE)` (for example `Bosnia and Herzegovina (BIH)`), lists countries alphabetically by full name, shows the raw editable value while focused and returns to `Full Name (CODE)` on blur, falls back to `Stateless` or the trimmed raw text when there is no code, and keeps saving 3-letter codes for `identity.nation` / `manager.nation` and known nationality names for `players[].nationality`.

## Proof

### Screenshots

Desktop (1600×900), after the fix:

![Identity nation](images/issue-2527-identity-desktop.png)

![Manager nation](images/issue-2527-manager-desktop.png)

![Squad inline editor nation](images/issue-2527-squad-desktop.png)

![Review nation](images/issue-2527-review-desktop.png)

Phone portrait (411×914), after the fix:

![Identity nation on phone](images/issue-2527-identity-phone.png)

![Manager nation on phone](images/issue-2527-manager-phone.png)

![Squad inline editor nation on phone](images/issue-2527-squad-phone.png)

![Review nation on phone](images/issue-2527-review-phone.png)

### Tests

`gd-tools test tests/test_ui_custom_club_wizard.gd` — 17 passed. New checks cover `Full Name (CODE)` on Identity, Manager, the Squad inline editor and Review; `Stateless`, blank and raw unknown/partial fallbacks with no empty brackets; full-name cycling order (`Germany (GER)` → `Ghana (GHA)`, first `Afghanistan (AFG)`, last `Zimbabwe (ZIM)`, `Stateless` kept between `St Lucia` and `Sudan` only in the player list); raw-on-focus typing and backspace with every blur path (`Enter`, `Esc`, `Tab`, second tap, stepping away, `‹`/`›`); saved JSON keeps raw codes/names with no display suffix; and desktop/phone rows keep the value trimmed with an ellipsis and `‹`/`›` at least 44 units.

Impacted suites (`test_japan_seed.gd`, `test_korea_seed.gd`, `test_market_permit.gd`, `test_ui_custom_club_wizard.gd`, `test_ui_custom_competition_wizard.gd`) — 67 passed.

`python3 tools/lint/lint_arch.py --require-rules-tests`, `lint_ui.py`, `lint_no_comments.py`, `lint_dupes.py --base origin/main` — clean.

## Notes

- Wiki pages updated: [Custom clubs](custom-clubs), Design Records (`DR-20261225-07`) and Design Changelog.
- Formal verification: N/A (pure UI display formatting and picker ordering; file schema and `C-SETUP-06` unchanged).
