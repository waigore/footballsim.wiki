# Evidence — issue #368

- Issue: https://github.com/waigore/footballsim/issues/368
- PRs: https://github.com/waigore/footballsim/pull/376 (merged, squash `1af7fa5`)
- Platform(s) exercised: Android 16 (API 36) emulator `Medium_Phone_API_36.1`,
  arm64, 1080x2400 at 420 dpi — 2400x1080 landscape, 411x914 dp — running the
  debug APK from release `android-debug/2026-11-28/dc64617a8dc1`
  (`footballsim-dc64617a8dc1-debug.apk`, which carries
  `assets/scripts/back_press.gdc`), installed with
  `adb install -r --no-incremental` and driven with
  `adb shell input tap` and `adb shell input keyevent 4`.
- Wiki follow-ups for this issue: [DR-20261128-01](dr-20261128-01) and
  [`ux`](ux) §The phone's back key — pushed with the fix.

## Expected

From the issue acceptance:

- Back on the main menu raises the quit confirmation (or is inert), never a
  silent exit.
- Back on a sheet (picker, briefing, settings, encyclopedia, league sheets)
  closes that sheet and leaves the session intact.
- Back during a match opens the match menu (or pauses) without losing the match.
- A single press performs one step (no double-delivery quit).

## Proof

### The main menu

One press on the menu raises `QUIT FOOTBALL SIM? / The game will close.` — the
same confirm the `QUIT` door shows — and the process is still the one that
launched (`pidof com.waigore.footballsim.debug` = 4782 before and after).

![Main menu: one back press raises the quit confirm](images/issue-368-menu-back-confirm.png)

Back on the confirm is its `CANCEL` step, so the menu comes back and the session
stays.

![Back on the confirm cancels to the menu](images/issue-368-confirm-cancelled.png)

### Sheets

The picker, opened from `START SIM`: back returns to the menu with `START SIM`
highlighted.

![Fixture picker](images/issue-368-picker.png)

![Back on the picker: the menu underneath](images/issue-368-picker-back.png)

`SETTINGS`: back returns to the menu.

![Settings sheet](images/issue-368-settings.png)

![Back on settings: the menu underneath](images/issue-368-settings-back.png)

The encyclopedia's league table, opened over the picker: back closes the table
and leaves the picker standing.

![League table sheet over the picker](images/issue-368-league-table.png)

![Back on the league table: the picker underneath](images/issue-368-league-back.png)

The pre-match briefing: back returns to the picker without kicking off.

![Pre-match briefing](images/issue-368-briefing.png)

![Back on the briefing: the picker, no kick-off](images/issue-368-briefing-back.png)

### A running match

A live friendly at 00:04, 1st half.

![Live match at 00:04](images/issue-368-match-live.png)

One back press opens the in-match menu with `RESUME MATCH` first — no quit
confirm, no exit.

![One back press in a match: the menu with RESUME MATCH](images/issue-368-match-menu.png)

Seven seconds of play later the clock read 00:15; the menu was then held for
five seconds and the match resumed at 00:17 on the same fixture and score, so
the match was paused, not lost.

![RESUME MATCH: the same fixture, clock at 00:17](images/issue-368-match-resumed.png)

### Logs

A scripted pass over the same APK (`backcheck.sh`, screenshots `01`–`15`), one
press at a time:

```text
== fresh launch ==
  pidof com.waigore.footballsim.debug -> 4782
== A: back on the main menu ==
  pidof com.waigore.footballsim.debug -> 4782
== back again cancels the confirm ==
  pidof com.waigore.footballsim.debug -> 4782
== B: sheet, picker ==
  pidof com.waigore.footballsim.debug -> 4782
== B: sheet, settings ==
  pidof com.waigore.footballsim.debug -> 4782
== B: sheet, encyclopedia league table (over the picker) ==
  pidof com.waigore.footballsim.debug -> 4782
== B: sheet, pre-match briefing ==
  pidof com.waigore.footballsim.debug -> 4782
== C: back during a live match ==
  pidof com.waigore.footballsim.debug -> 4782
  pidof com.waigore.footballsim.debug -> 4782
== resume the match from that menu ==
  pidof com.waigore.footballsim.debug -> 4782
== D: one press, one step ==
  pidof com.waigore.footballsim.debug -> 4782
== focus ==
  mCurrentFocus=Window{5dff4fd u0 com.waigore.footballsim.debug/com.godot.game.GodotAppLauncher}
```

Every step left the process and its focused window in place; the old build
emptied `pidof` and handed focus to `NexusLauncherActivity` on the first press.

## Notes

- One press, one step: every single press in both passes did exactly one thing —
  sheet closes, or menu opens, or menu raises its confirm — and the app never
  left the foreground. From a live match a single press lands on the menu, not
  on the quit confirm, which is where a double delivery would have shown.
- The 300 ms guard is pinned by
  `tests/test_back_request.gd::test_the_guard_takes_one_step_per_press`. Its
  window could not be hit from `adb`: `input keyevent 4 4` places the pair more
  than 300 ms apart, so that pair correctly walks two steps (menu, then confirm)
  rather than proving the guard.
- The back swipe could not be exercised through `adb` either: the emulator runs
  gesture navigation, but a synthetic `adb shell input swipe` reaches the game as
  a pitch drag (it selected a player card instead), so only the key press was
  driven. Swipe and key raise the same `NOTIFICATION_WM_GO_BACK_REQUEST`, which
  is what `main.gd::_notification` answers.
- Unit proof for the routing itself: `tests/test_back_request.gd`, 8 cases
  through the real `main.gd` (menu confirm, every sheet, a live match, the
  guard), green on tier 1 with the fix.
