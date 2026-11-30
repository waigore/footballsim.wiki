# Evidence — issue #514 (encyclopedia slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: seventh surface (the encyclopedia) converted; issue stays open for the league sheets
- PR: https://github.com/waigore/footballsim/pull/756
- Platform(s) exercised: Linux x64 under Xvfb, 1600x900; phone design space 1096x493

## Expected

From #514 and the owner's landing order (… → league hub sheets → encyclopedia):
the encyclopedia leaves the paint path. Its header, competition strip and page
body become a Control tree, hit-testing still reads the laid-out rows, and the
shared paint primitive the HUD keeps needing stops counting as painted chrome
outside the allowlist. Desktop and phone both stay playable; readability does
not regress.

## Proof

### Control tree

- `scripts/ui/wiki_body.gd` pools `WikiRow` (`ui/components/wiki_row.gd`) controls
  for every row kind — section, note, kv, bar, spark, chip, table head/row,
  attribute grid, door — behind the unchanged `layout`, `hit`, `button_id`,
  `row_at`, `head_rect` API, so the geometry suites keep passing. The layout math
  moves to `scripts/ui/wiki_body_layout.gd`; `wiki_body_paint.gd` is deleted.
- `scripts/ui/wiki_header.gd` emits into a pooled `scripts/ui/wiki_chrome_view.gd`
  (fill, panel, label, line, door, strip) instead of `draw_*` calls.
  `WikiPageStrip.paint` is deleted; `scripts/ui/wiki_strip_row.gd` and
  `ui/components/wiki_strip_chip.gd` render the strip as Controls.
- `scripts/ui/hud_primitives.gd` (on the HUD allowlist path) now owns the shared
  `panel`/`text`/`rule`/`wordmark`/`sheet_header` draw calls; `ui_chrome.gd`
  forwards to it, so the primitive the HUD and pre-match pitch still use no longer
  scores canvas points outside the allowlist.

Canvas points **266 → 223** (`python tools/lint_ui.py`); outside the allowlist
**99 → 52**. Every encyclopedia file is 0 canvas points.

### Desktop frames (1600x900)

| screen | image |
|--------|-------|
| encyclopedia-league | ![](images/issue514_wiki_league_1600.png) |
| encyclopedia-club | ![](images/issue514_wiki_club_1600.png) |

The club page shows the spark (position race), the tactical bars, the kv blocks,
the follow chips and the currency doors all rendered as Controls, matching the
painted look.

### Phone pose (design 1096x493)

| screen | image |
|--------|-------|
| encyclopedia-league (phone) | ![](images/issue514_wiki_league_phone.png) |

The competition strip renders above the scrim and below the header doors, the
table rows size for a finger, and the footer switches to touch copy.

### Logs

```text
$ gd-tools test tests/test_ui_wiki_body.gd
10 passed

$ gd-tools test --parallel 4 <impacted set: 28 suites>
374 passed, 124.78s

$ python tools/lint_ui.py
canvas points: 223 (outside allowlist: 52; fixed ceiling 180)

$ python tools/lint_arch.py
arch-lint OK

$ python tools/lint_no_comments.py
All 532 in-scope .gd files are comment-free.
```

### Note on the e2e smoke

`tools/e2e_smoke.gd` (leg 1) times out on this host at the 210s mark even on a
clean `main` checkout — a sim-speed limit in the environment, not this change;
leg 1 never mounts the UI. `tools/smoke/all_leagues.gd` passes (64.6s / 120s).

## Notes

- Remaining on #514: the league-sheet family (table, calendar, report, podium,
  settings/system/stats/interest, Europe, cups, transfers/deal/war/news), then
  only the HUD and pitch paint.
- Tests moved to node geometry where they read the new Controls; the shared
  layout and hit-test contracts are unchanged, so the existing geometry suites
  still pin them.
