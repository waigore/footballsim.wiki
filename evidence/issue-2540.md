# Evidence — issue #2540

- Issue: https://github.com/waigore/footballsim/issues/2540
- PR: https://github.com/waigore/footballsim/pull/2590
- Platform(s) exercised: desktop 1600×900 and 960×900 plus phone 411×914 and 913×411 (Godot UI wizard suite, UI robot route and live rendered captures)

## Expected

Step 5 (Squad) is a master–detail roster editor: a compact `REGENERATE` / `+ ADD PLAYER` toolbar with no `Seed` or `SHUFFLE`, `ALL / GK / DEF / MID / FWD` filter chips, clickable `# / PLAYER / POS / OVR / AGE` sort headers, a scrollable roster table, and a dedicated Squad Overview / Player Inspector on desktop or a `‹ BACK TO SQUAD` inspector sub-view on phones.

## Proof

### Screenshots

Desktop 1600×900 — Step 5 idle: compact toolbar, filters, clickable headers, roster table and Squad Overview in the right pane (crest/kit preview hidden on this step):

![Desktop Squad Overview](images/issue-2540-squad-desktop-overview.png)

Desktop 1600×900 — selected player: pinned `#1 D. Brooks` / `CLOSE` header and Player Inspector fields in the right pane:

![Desktop Player Inspector](images/issue-2540-squad-desktop-inspector.png)

Desktop 1600×900 — `DEF` filter and `OVR` descending sort with the active `OVR ▼` header and filtered squad:

![Desktop filtered and sorted squad](images/issue-2540-squad-desktop-filter-sort.png)

Phone 411×914 — roster table with toolbar, filter chips, sortable columns and full-width scrolling rows:

![Phone squad roster](images/issue-2540-squad-phone-roster.png)

Phone 411×914 — Player Inspector sub-view with pinned `‹ BACK TO SQUAD` top bar and inspector fields:

![Phone Player Inspector](images/issue-2540-squad-phone-inspector.png)

### Logs

```text
gd-tools test tests/test_ui_custom_club_wizard.gd tests/test_ui_custom_competition_wizard.gd
38 passed, 0 failed (5.39s)

godot --headless --path . --script res://tools/e2e/ui_playtest.gd
UI_ROBOT OK visited=31/37 findings=0 wall=29.4s (desktop + phone landscape + phone portrait)

godot --headless --path . --script res://tools/e2e/custom_clubs_e2e.gd
CUSTOM_CLUBS_E2E OK wall=10.0s

python3 tools/lint/lint_arch.py -> arch-lint OK
python3 tools/lint/lint_no_comments.py -> all in-scope .gd files comment-free
python3 tools/lint/lint_ui.py -> ui-lint OK
python3 tools/lint/lint_scroll_pad.py -> clean
python3 tools/ux_vlm/test_catalogue.py -> test_catalogue: OK
gd-tools coverage diff --patch --base origin/main --patch-fail-under 80 -> 91% PASS
```

UX VLM live captures from CI for the three affected catalogue screens:

![Custom club editor live capture](images/issue-2540-ux-custom-club-editor.png)

![Custom competition editor live capture](images/issue-2540-ux-custom-competition-editor.png)

![Main menu live capture](images/issue-2540-ux-main-menu.png)

## Notes

- Tests cover toolbar labels (no `Seed` / `SHUFFLE`), `REGENERATE` rolling a fresh whole-number seed different from the previous one while keeping filter/sort, reopened untouched-squad detection, `+ ADD PLAYER` clearing hiding filters and revealing the new row under the active sort, filter counts and empty-filter note, non-mutating sort order/stable ties/position order (`CAM` before `RW`), disabled `REMOVE PLAYER` at 18 with its note, role edits keeping the inspector open, independent wheel/pan/drag/key scrolling, sub-stat scroll preservation, phone back/Esc scroll restoration and soft-keyboard targeting, and 960-width resize transitions.
- Wiki follow-ups updated: [Custom clubs](https://github.com/waigore/footballsim/wiki/custom-clubs), [DR-20261225-03](https://github.com/waigore/footballsim/wiki/dr-20261225-03), new [DR-20261225-11](https://github.com/waigore/footballsim/wiki/dr-20261225-11), Design Records and Design Changelog.
- Formal verification: N/A (pure UI/layout and non-mutating projection; `C-SETUP-06` and `C-SETUP-07` unchanged).
