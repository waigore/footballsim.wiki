# Evidence — issue #2611

- Issue: https://github.com/waigore/footballsim/issues/2611 (sub-issues #2612, #2613)
- PRs: https://github.com/waigore/footballsim/pull/2615 (open, auto-merge armed)
- Design Record: [DR-20261225-17](https://github.com/waigore/footballsim/wiki/dr-20261225-17)
- Platform(s) exercised: Linux headless Godot 4.7.2 (`gd-tools test`, `lint_no_comments.py`, `lint_ui.py`, `lint_arch.py`, `make_ui_palette.py --check`, `test_catalogue.py`)

## Expected
Club, Player, and Manager encyclopedia pages display a contrast-safe club-colour identity derived from the entity's live current club across header and body chrome, while League/Cup pages and unattached players or managers keep the neutral wiki look.

## Proof
### Logs
```text
gd-tools test tests/test_wiki_club_palette.gd -> PASS (all 2,387 seeded clubs verified: 139 dark L < 0.12, 68 bright L > 0.80, WCAG >= 4.5:1 on edge/custom clubs, payloads & row painting)
python3 tools/ui/make_ui_palette.py --check -> OK
python3 tools/ux_vlm/test_catalogue.py -> OK
python3 tools/lint/lint_no_comments.py -> OK
python3 tools/lint/lint_ui.py -> OK
python3 tools/lint/lint_arch.py -> OK
```

## Notes
PR #2615 is open with squash auto-merge armed. Wiki follow-up (`ux-visual-rubrics`), Design Record (`DR-20261225-17`), and Design Changelog are pushed. Waiting for PR #2615 CI (including `ux-vlm` encyclopedia screenshot gate) and merge before flipping #2611 to `resolved`.
