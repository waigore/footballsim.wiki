# Evidence — issue #945

- Issue: https://github.com/waigore/footballsim/issues/945
- Parent: https://github.com/waigore/footballsim/issues/944
- PRs: https://github.com/waigore/footballsim/pull/948 (layout)
- Platform(s) exercised: desktop macOS arm64 / Godot 4.7.2 live capture at
  1600×900 (the 1280×720 desktop canvas, density 1.0), phone canvas 913×411 in
  the suite, 2560×1440 in the suite

## Expected

One shared vertical rhythm and one text-in-bounds rule across every non-match
surface: stacked bands clear each other, a row is at least as tall as the label
it paints, a label sits inside its control, and the density/`read_size` stays one
scale per screen. Numeric floors: clear ≥ 8 design units between two stacked
glyph boxes, row pitch ≥ label box + 4, inset ≥ 8 L/R and ≥ 4 T/B. The match HUD
is out of scope. Rule: [DR-20261202-02](dr-20261202-01).

## Proof — the three floors, measured

`tests/test_chrome_rhythm.gd` (13 cases, all green) asserts the floors on the
real boards at 1600×900, 913×411 and 2560×1440. Before the change:

```
report head base=92.0 box=70.00..97.00
report date base=112.0 box=102.00..114.00   clear = 5.0   (floor 8)
report cap  base=130.0 box=120.00..132.00   clear = 6.0   (floor 8)
system row  label 6.00..23.00, hint 26.00..38.00  clear = 3.0  (floor 8)
play plate  44 wide, room inside = 28.0, "▶ PLAY" needs 29.0  -> overflows
```

After: the date and caption baselines come from `ChromeRhythm.stack_y`, so the
clear is the font's own descent+ascent plus 8; the System row centres a
two-tier stack with its clear; the play door is
`ChromeRhythm.plate_w(label)`, which is the wider of `PLAY` and `… LOADING`.

## Proof — a label that used to overflow its own plate

The play door on a match report reserved `PLAY_W = 44` for a 10-unit `▶ PLAY`
that measures 29 wide with 16 units of inset — 45. On a window where the reading
floor lifts the type, or when `▶` falls back to a wider system font, the label
ran past the plate edge. The plate is now measured around the label it paints.

## Proof — no fallback glyph anywhere in the chrome

Barlow Condensed carries neither `▶` nor `◌`, so those marks fell back to a
system font (wider, wrong metrics). The busy labels read `… WAITING` and the play
door reads `› PLAY`; a source scan in the suite fails if any chrome script paints
a glyph the chrome font does not carry.

## Screens

The PNGs below are the **CI `ux-vlm-shots` artifact** for PR #960 (the capture
the gate itself hashes), not a local re-shoot: CI's own software renderer produces
different bytes from a local one, so re-uploading a local capture would fail the
Evidence SHA-256 check even where the pose is identical. Downloaded with
`gh run download <run> -n ux-vlm-shots` and re-verified byte-for-byte against
`shots/ux_vlm/<id>.png` from that job:

| Screen | Capture |
|--------|---------|
| match-report | [issue-945-match-report.png](images/issue-945-match-report.png) |
| league-table | [issue-945-league-table.png](images/issue-945-league-table.png) |
| league-system | [issue-945-league-system.png](images/issue-945-league-system.png) |
| league-hub | [issue-945-league-hub.png](images/issue-945-league-hub.png) |
| league-transfers | [issue-945-league-transfers.png](images/issue-945-league-transfers.png) |
| league-europe | [issue-945-league-europe.png](images/issue-945-league-europe.png) |
| new-league | [issue-945-new-league.png](images/issue-945-new-league.png) |

## Tests

- `gd-tools test --coverage --parallel 4` over the impacted selection: **804
  passed, 0 failed, 151.63 s**.
- `gd-tools coverage diff --patch --base origin/main`: **140/154 lines (91%)**,
  gate PASS (80% required).
- `python tools/lint_arch.py`, `lint_ui.py`, `lint_docs_words.py`,
  `lint_no_comments.py`: OK.
- `python tools/ux_vlm/test_catalogue.py`: OK.

The match HUD is unchanged: `tests/test_chrome_density.gd` still pins the
overlay's own scale (`hud_scale`) and the chrome scale as two numbers.
