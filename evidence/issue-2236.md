# Evidence — issue #2236

- Issue: https://github.com/waigore/footballsim/issues/2236
- PRs: https://github.com/waigore/footballsim/pull/2264 (merged) · debug APK build https://github.com/waigore/footballsim/pull/2266 (not merged)
- Debug APK: [android-debug 2026-12-22 696c99146aa0](https://github.com/waigore/footballsim/releases/tag/android-debug/2026-12-22/696c99146aa0284ba361032fa669ce379595bc66) (`footballsim-696c99146aa0-debug.apk`, sha256 `1f5411bfdd05…`)
- Platform(s) exercised: Android 16 / API 36.1 arm64 emulator (`Medium_Phone_API_36.1`, 2400×1080 @ 420 dpi), loopback bridge over `adb forward tcp:8765 tcp:8765`
- Part of: [#2177](evidence/issue-2177) (debug mode container) · [#2181](evidence/issue-2181) (bridge forwarding now exercised on Android)

## Expected

The Android Debug export shows the bottom-right `DEBUG :8765` badge clear of safe
insets while a release export shows no debug UI and opens no port. The touch
`DBG` pill (≥44×44) drags, keeps its session position and opens capture on a tap
(<10 px). Drag-select, Annotate (SoftKeyboard opens and submits a non-empty
comment; Redraw and Cancel work) and Copy work on menu, league, wiki and live
match screens. `adb forward tcp:8765 tcp:8765` serves every read-only bridge
endpoint with responses matching the stored artifacts.

## Proof

### Screenshots

Menu: `DEBUG :8765` badge bottom-right, 48×48 `DBG` pill on the left.

![Menu with DEBUG badge and DBG pill](images/issue-2236-menu-badge-pill.png)

Annotate sheet fully above the Android soft keyboard (menu), filled comment with
Enhancement selected, and the saved key dialog after Submit was tapped while the
keyboard was still open.

![Menu annotate above keyboard](images/issue-2236-menu-annotate-keyboard.png)

![Filled comment and Submit above keyboard](images/issue-2236-menu-annotate-ready.png)

![Saved key dialog](images/issue-2236-menu-key-dialog.png)

![Copy reads Copied](images/issue-2236-menu-copied.png)

Redraw returns to selection (capture banner, no sheet); the pill dragged over
NEW LEAGUE without activating the menu button.

![Redraw back to selection](images/issue-2236-redraw-selection.png)

![DBG pill dragged over NEW LEAGUE](images/issue-2236-pill-dragged.png)

League wizard, live match and wiki capture flows at the pill's saved position:

![League wizard with pill and badge](images/issue-2236-league-wizard.png)

![League annotate above keyboard](images/issue-2236-league-annotate.png)

![League saved key](images/issue-2236-league-key.png)

![Live match HUD with pill and badge](images/issue-2236-match-live.png)

![Live match annotate above keyboard](images/issue-2236-match-annotate.png)

![Live match saved key with match trace](images/issue-2236-match-key.png)

![Wiki with pill and badge](images/issue-2236-wiki.png)

![Wiki annotate above keyboard](images/issue-2236-wiki-annotate.png)

![Wiki saved key](images/issue-2236-wiki-key.png)

### Logs

Host bridge through `adb forward` (debug APK):

```text
== /health
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 49
Access-Control-Allow-Origin: *
Connection: close

{"debug":true,"ok":true,"port":8765,"version":""}
== /state
{"frozen":true,"has_match":true,"has_season":false,"league_nav":["hub"],"paused":false,"screen":"match","viewport":[2000.0,900.0],"wiki_nav":[]}
== /ui-tree
screen=match nodes=21
== /breadcrumbs?limit=5
newest seq 21 screen match (no breadcrumbs recorded for pill/capture taps)
== /incidents (five incidents created on device)
DBG-JXD43  shell:menu      bug          has_match_trace=false  "Android fixed keyboard capture"
DBG-PTU7G  shell:menu      enhancement  has_match_trace=false  "Direct submit while keyboard shown"
DBG-N5BXX  league:wizard  bug          has_match_trace=false  "DBG-PTU7G"
DBG-QKDPS  match          bug          has_match_trace=true   "Match android fixed flow"
DBG-5WR4Q  wiki           bug          has_match_trace=false  "Wiki android fixed flow"
== /match/state while capture frozen: 200
home=ENG-MUN1 away=ENG-MCI1 clock=94.93 phase=restart paused=false players=22
== /match/trace?limit=2 while capture frozen: 200
{"actions": 2, "meta": 9, "since_clock": 79.93, "timeline": 2, "until_clock": 94.93}
== /match/trace?include=frames,actions&limit=2: 200
{"actions": 2, "frames": 150, "meta": 9, "since_clock": 79.93, "until_clock": 94.93}
== /incidents/DBG-QKDPS/match-trace
actions=67 frames=150 meta=9 roster=22 timeline=67
== unknown path / unknown key / POST
{"error":"not_found"} [404]
{"error":"unknown_incident"} [404]
{"error":"method_not_allowed"} [405]
```

Stored-artifact comparison (files pulled from
`files/debug/incidents/DBG-QKDPS/` with `run-as`, versus bridge responses):

```text
match-trace JSON equal: True   keys: actions, frames, meta, roster, since_clock, snapshot_at_capture, timeline, until_clock
stored-crop.png == crop-via-bridge.png   sha256 match, 58069 bytes
stored-full.png == full-via-bridge.png   sha256 match, 416474 bytes
```

Input and layout checks (device):

```text
wm size: Physical size 1080x2400 (app landscape 2400x1080), density 420
mDisplayCutout=DisplayCutout{insets=Rect(0, 0 - 0, 0)} -> no cutout on this AVD
tap with 5 px wiggle opened capture (state frozen=true)
pill moved from left edge to (500,300) and stayed there on shell:menu, league:wizard, match and wiki
tap on DBG pill drawn over NEW LEAGUE: frozen=true, screen stayed shell:menu
tap on START SIM while capture open: screen stayed shell:menu
tap on DBG pill over a wiki row: frozen=true, wiki_nav stayed [league]
redraw tap while keyboard shown: frozen=true, keyboard hidden, selection stage returned
cancel tap while keyboard shown: frozen=false, back on the screen
submit tap while keyboard shown: incident saved, key dialog opened
copy tap: button read "Copied"; Ctrl+V in the league comment pasted DBG-PTU7G
```

Tests and lints for the fixes in PR #2264:

- `gd-tools test --coverage --parallel 4` over the 22 impacted suites: **570/570 passed**.
- `lint_arch.py --require-rules-tests`, `lint_no_comments.py`, `lint_ui.py`,
  `lint_docs_words.py`, `select_impacted_tests.py --check-complete` passed;
  `lint_pr_size.py --estimate` under cap (9 files, 300 churn).

## Notes

Two Android-only defects found on the emulator were fixed in PR #2264:

1. The Annotate sheet was centred over the screen, so the Android soft keyboard
   covered its tag buttons, comment field and Redraw/Cancel/Submit. The sheet now
   reflows into the area above the keyboard (using
   `DisplayServer.virtual_keyboard_get_height()`), shrinks its comment field and
   compacts when space is tight.
2. Touches on the `DBG` pill (and touches inside the open capture overlay) fell
   through to the screen underneath: a pill tap over a NEW LEAGUE button also
   navigated, and a pill tap over a wiki row opened a team page. The pill now owns
   its pointer trail and the open capture blocks scene input.

Safe insets: `DebugBadge` and `DebugPill` now use `DisplayCaps.safe_area_margins()`
(mobile only) and keep the badge and pill inside
`DisplayServer.get_display_safe_area()`. This AVD reports no display cutout, so the
safe area equals the display and the badge keeps its 8-unit inset (9.6 px) clear of
the system gesture pill; unit tests cover non-zero cutout mapping (2400×1080 →
2000×900 viewport yields 80/25/80/0 margins and clamped pill bounds).

Release export: `export_presets.cfg` has only `Android Debug` and `iOS Debug`, both
carrying the `debug_mode` feature tag; `test_only_debug_presets_carry_the_debug_feature`
and `test_mount_creates_nothing_when_debug_is_off` prove a non-debug build mounts no
`DebugHost`, creates no badge and binds no port. Formal verification is N/A per the
issue (no simulation rules invariants).
