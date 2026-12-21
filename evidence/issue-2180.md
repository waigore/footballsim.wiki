# Evidence — issue #2180

- Issue: https://github.com/waigore/footballsim/issues/2180
- PRs: https://github.com/waigore/footballsim/pull/2191 (merged), https://github.com/waigore/footballsim/pull/2200 (merged, bridge)
- Part of: [issue #2177](evidence/issue-2177) · Design: [DR-20261221-03](dr-20261221-03)
- Platform(s) exercised: macOS desktop 1600×900 (windowed drive); touch pill and soft keyboard covered by unit tests.

## Expected
F1 (desktop) or a draggable DBG pill (touch) freezes the screen without
touching the match's own pause flag. The player drags a box, tags Bug or
Enhancement, writes a required comment and gets a copyable `DBG-XXXXX` key.
Esc / F1 / Cancel / Back leave without saving. Each incident stores the
screenshots, affected UI and breadcrumbs, and on the match screen also the
pitch entities in the box, HUD regions and a trace window.

## Proof
### Screenshots
Select stage: one-line banner with Cancel, light scrim.

![Capture banner](images/issue-2180-select.png)

Drag: gold box and a size readout.

![Drag select](images/issue-2180-drag.png)

Annotate: Bug / Enhancement, required comment, Redraw / Cancel / Submit.

![Annotate sheet](images/issue-2180-annotate.png)

Key: selectable key, Copy door, and what was saved.

![Key dialog](images/issue-2180-key.png)

Live match: the readout counts players in the box; the key dialog lists the
saved 30 s trace.

![Match drag](images/issue-2180-match-drag.png)

![Match key](images/issue-2180-match-key.png)

League wizard and wiki team page (wiki opened from the match HUD):

![League capture](images/issue-2180-league.png)

![Wiki capture](images/issue-2180-wiki.png)

Settings, pre-match and the full-time result:

![Settings capture](images/issue-2180-settings.png)

![Pre-match capture](images/issue-2180-prematch.png)

![Result capture](images/issue-2180-result.png)

During a live goal highlight replay (REPLAY tag at the top):

![Replay capture](images/issue-2180-replay.png)

![Replay key](images/issue-2180-replay-key.png)

### Logs
```text
incident DBG-AT8DB  screen=match  tag=bug  comment="Midfield shape looks too flat"
rect=[500,250,600,400]  files: incident.json full.png crop.png match_trace.json
affected_pitch: players=18 ball referee  affected_ui=4  trace: actions=54 frames=150
first player: {"id":2,"name":"L. Yoro","pos":[49.0,41.89],"state":"shape","run_kind":"receive"}

cap_settings DBG-YRBSP screen=shell:settings affected_ui=37 crop=true
cap_prematch DBG-KKCXC screen=prematch       affected_ui=35 crop=true
cap_result   DBG-EJYNY screen=match (full time 2-1) crop=true
cap_league DBG-GQMC3 screen=league:wizard affected_ui=127
cap_wiki   DBG-QDZBN screen=wiki          affected_ui=107
cap_replay DBG-Q2DN3 screen=match pitch=true actions=39 frames=160
  replay={"active":true,"source":"live_highlight","display_clock":"38:16","t":0.38,"length":7.47,"live_head_clock":2304.78}
  match_trace.json since_clock=2266.93 until_clock=2298.93   (display clock 2296.93 −30 s / +2 s, not the live head)
```

Tests: `tests/test_debug_capture.gd` (frame crop, key format and collisions,
store round trip, affected UI, overlay stages, Esc, mouse drag, pill tap vs
drag, Copy) and `tests/test_debug_breadcrumbs.gd` (F1 freezes and leaves
`game.paused` alone, Esc saves nothing, Back closes the capture, menu and
match incidents; `sim_tick` does not move across real frames while frozen).
355 impacted tests pass; patch coverage 92%.

## Notes
The freeze is a scene-tree pause (the issue suggested a playback hook) and the
chrome lives in `scripts/debug/`, so no catalogue screen changes.
