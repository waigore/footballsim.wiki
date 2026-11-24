# Evidence — issue #55

- Issue: https://github.com/waigore/footballsim/issues/55
- PR: [pull/56](https://github.com/waigore/footballsim/pull/56) (merged 2026-11-24, squash `06f65aa`)
- Platform(s) exercised: Linux x86_64 window 1600×900 (Mesa llvmpipe under Xvfb), headless suites

## Expected

A club page scrolls so the full squad and every later section are reachable. The same
scroll body works on every encyclopedia page. Wheel, trackpad scroll, drag and the
arrow keys all move the body, and a tap after scrolling opens the row that is drawn
under the pointer.

## Cause

The body only moved on wheel buttons. macOS reports a two-finger trackpad scroll as
`InputEventPanGesture`, so on the reporter's machine nothing arrived that the sheet
understood; drag-scrolling was gated behind a touch build, and taps fired on press,
so a drag could not be separated from a click. `WikiBody.hit` also ignored the scroll
offset, so any tap after a scroll opened the wrong row.

## Proof

### Club page, before and after input

| Shot | What it shows |
|------|---------------|
| ![before](images/issue-55-before.png) | Top of the Manchester United page: squad starts at S. Lammens and is cut off mid-table |
| ![trackpad pan](images/issue-55-trackpad-pan.png) | After six trackpad pan gestures: body at the bottom (scroll 550 of 550), RESULTS section on screen |
| ![drag](images/issue-55-drag.png) | After a 180-unit mouse drag from the top: mid-page, squad runs down to M. Ugarte |
| ![end](images/issue-55-end-of-scroll.png) | After END: last squad row (13 P. Dorgu) and the whole RESULTS snapshot visible |

`scroll` read directly from the body during the same run:

```text
max_scroll 550.0 scroll 0.0
after pan gestures scroll 550.0
after drag scroll 180.0 stack 1        # the drag opened no page
after END scroll 550.0 of 550.0
```

### Tests

`gd-tools test` on the wiki domain — 71 passed, 0 failed:

```text
tests/test_wiki_model.gd tests/test_wiki_screen.gd tests/test_wiki_entry.gd
tests/test_wiki_render.gd tests/test_hud_layout.gd tests/test_hud_chrome.gd
tests/test_touch_flow.gd
Coverage: 46.2% lines, 42.2% branches
```

Patch coverage on the change: **97%** (84/87 changed lines; 80% required).

## Acceptance

| Issue bullet | Evidence |
|--------------|----------|
| Team/club page scrolls so the full squad and other sections are reachable | END shot: last squad row and RESULTS on screen; `scroll 550 of 550` |
| Other encyclopedia pages that share the scroll body also scroll | Same `WikiBody` path; `test_wiki_render.test_every_page_kind_draws` drives league, team and two player pages |
| Wheel, touch drag, and Up/Down keys move the body | Wheel up/down and DOWN asserted in `test_wheel_up_and_down_both_move_the_body` and `test_keys_scroll_and_the_last_squad_row_is_reachable`; drag and pan shots above |
