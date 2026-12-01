# Evidence — issue #800

- Issue: https://github.com/waigore/footballsim/issues/800
- PRs: https://github.com/waigore/footballsim/pull/821 (merged `073b88f`)
- Platform(s) exercised: Android 16 emulator (1080x2400, 411 dp, landscape) for the
  defect; desktop 1600x900 for the shared wiki body's regression suite.

## Expected

After a drag-scroll on the phone league table (the encyclopedia league page), the
table keeps every club exactly once and tapping a row opens the club painted under
the finger — no duplicated places, no club that maps elsewhere.

## Proof

### Before (Android 16 emulator, main @ c6c544f)

- Fresh open: ranks 1–6 clean.
- After one drag: ranks read `5, 6, 6, 6` — Brentford painted three times, ranks 3–4
  gone.
- Tapping the third Brentford row opens Leeds United.

![fresh open](images/ux-20261130-and-f1-a.png)
![after one drag](images/ux-20261130-and-f1-b.png)
![wrong club opened](images/ux-20261130-and-f1-c.png)

### Root cause

`WikiBody` pools `WikiRow` Controls and reassigns them to whichever rows are
visible. `_place()` decided a node was already correct by comparing its content
epoch, hover flag and size — but never **which row** the node had been given.
Scrolling hands a different row to the same pool slot, so the node kept painting
the row it first showed. `WikiBody.hit()` walks the live row list with the current
scroll, so the painted row and the hit row diverged and the tap opened the club
actually at that screen position. The same hole produced the sibling club-page
snapshot duplication and blank chart (#801).

### Fix

The node now remembers the row it rendered and `_place()` re-shows it when that
identity changes. Rows published by one `set_page()` are stable references reused
across scrolls, so the no-op fast path is preserved while scrolling within the
same rows.

Regression: `tests/test_ui_wiki_body.gd::test_a_scrolled_body_reassigns_pooled_rows_without_stale_content`
builds a 24-row table on the phone viewport, scrolls to the bottom, and asserts
every visible pooled node paints exactly the row the layout places at its slot. It
fails on the pre-fix code and passes after.

### Logs

```text
gd-tools test tests/test_ui_wiki_body.gd
14 passed, 0 failed

gd-tools test <impacted tier-1 set> (197 tests)
197 passed, 0 failed
```

## Notes

Bug fix only; no rules change and no Design Record. The wiki Simulation rules are
silent on chrome, as filed. Ready for verification.
