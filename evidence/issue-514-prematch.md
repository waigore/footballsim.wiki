# Evidence — issue #514 (pre-match chrome slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: fifth screen converted and merged; issue stays open for the remaining surfaces
- PRs: https://github.com/waigore/footballsim/pull/664 (merged)
- Platform(s) exercised: macOS arm64, 1600x900 window; phone pose forced at
  `--ui-scale=2.0` (design space 800x450) and checked by eye

## Expected

From #514 and the owner's landing order (quit confirm → settings → menu →
fixture picker → **pre-match chrome** → league hub sheets → encyclopedia): the
briefing leaves the paint path. The header, both team columns, the OUT lists,
the manager quotes, the news strip and the three doors become a Control tree
built from Theme styles, sharing the existing door widget. Hit-testing reads
node geometry instead of a painted button array. Desktop and phone both stay
playable, the tap floor holds on touch, and readability does not regress.

## Proof

### Reusable widgets

`scripts/ui/pre_match_view.gd` lays out the whole surface: the opaque backdrop,
the PRE-MATCH header with its competition caption, the news strip, the bottom
bar, and the three doors (BACK, KICK OFF / CONTINUE, SKIP) as `PickerDoor`s.
`scripts/ui/pre_match_side.gd` is the per-team column — accent stripe, abbr,
name, form strip, the OUT list and the manager quote panel — so the two columns
share one widget rather than mirrored code.

`PreMatchPitch.Pitch` is the one painted leaf. It lives in the allowlisted
`scripts/ui/pre_match_pitch.gd`, so custom painting stays HUD + pitch only, as
the issue requires.

`PreMatchScreen` stays the thin controller and keeps its public contract —
`view`, `mouse`, `touch`, `ui_scale`, `held`, `auto_left`, `buttons`, `setup`,
`is_open`, `design_vp`, `layout`, `button_at`, `rect_for`, `click`, `hold`,
`key`, `settle`, static `kick_width` and `strip_line` — so the host, the five
call sites, `tests/support/briefing.gd` and every shot tool work unchanged.

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| pre-match (league briefing) | ![](images/issue-514-prematch-desktop-1600.png) |

BACK is top-left in the header lane, CONTINUE is gold top-right, both team
columns show their abbr / full name / formation + place + form strip over the
mini-pitch, the OUT list names each absence with its tag and length, the two
manager quotes sit in bordered panels, the MATCHDAY BRIEFING strip runs across
the bottom, and SKIP closes the bar with the countdown and the ENTER / ESC
hints beside it.

### Phone pose

At design ~800x450 the columns narrow but keep their own pitch / OUT / quote
stack; every door grows to the 44-unit tap floor, the key hints drop from the
bar, and the countdown reads "CONTINUE IN 10 s · SKIP HOLDS THE BRIEFING".
![](images/issue-514-prematch-phone-1600.png)

### A single-match briefing

The friendly caption, KICK OFF instead of CONTINUE, and both OUT lists reading
"NO ABSENCES" — the same Control tree, driven entirely by the view dict.
![](images/issue-514-prematch-friendly-1600.png)

### Logs

```text
$ gd-tools test tests/test_ui_pre_match.gd
15 passed

$ gd-tools test --coverage --parallel 4 tests/test_pre_match.gd \
    tests/test_ui_pre_match.gd tests/test_league_sheets.gd \
    tests/test_season_availability.gd tests/test_league_season.gd \
    tests/test_hud_layout.gd
187 passed

$ gd-tools test <18 pre-match consumer suites>
402 passed

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (97% vs 80% required)

$ python3 tools/lint_ui.py
canvas points: 274 (outside allowlist: 107; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views)

$ python3 tools/lint_arch.py
arch-lint OK

$ python3 tools/lint_no_comments.py
All 473 in-scope .gd files are comment-free.

$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (485 paths)
```

## Notes

- `scripts/ui/pre_match.gd` drops from 300 lines of paint to a 149-line
  controller: no `_draw`, no `draw_*`, no hand-built rect registry and no font
  loads. The canvas total does not rise; only the allowlisted pitch leaf keeps
  its paint.
- The view re-lays out on a viewport change or a second turning on the
  countdown, not per frame — the same "dirty + last-vp" idiom the picker uses.
- Tests moved from painted rects to node geometry. The new
  `tests/test_ui_pre_match.gd` pins doors on four viewports, containment and
  non-overlap, the tap floor, hover, the countdown and held bar copy, the OUT
  rows, quote wrapping, and the rule that neither the screen nor the view owns
  a `_draw`.
- The `pre_match` impact domain gains the new suite; the UX catalogue's
  `pre-match` entry gains the two new scripts. Impacted selection stays at six
  suites, so tier 1 stays inside its five-minute budget.
- Still open on #514: league hub sheets and the encyclopedia.
