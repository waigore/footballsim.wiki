# Evidence — issue #944

- Issue: https://github.com/waigore/footballsim/issues/944
- Sub-issues: [#945](https://github.com/waigore/footballsim/issues/945) (layout),
  [#946](https://github.com/waigore/footballsim/issues/946) (UX VLM gate)
- PRs: https://github.com/waigore/footballsim/pull/960 (layout),
  https://github.com/waigore/footballsim/pull/959 (VLM gate)
- Platform(s) exercised: desktop macOS arm64 / Godot 4.7.2 for the local suite;
  CI's xvfb captures (1600×900) for the visual gate

## Expected

One shared vertical rhythm and text-in-bounds rule across every non-match
surface, and a machine visual gate that fails a screen which violates it. The
match HUD/overlay is out of scope in both halves. Rule:
[DR-20261202-02](dr-20261202-02).

## The two workstreams

| Sub-issue | Deliverable | Where the proof lives |
|-----------|-------------|-----------------------|
| #945 | `ChromeRhythm` + every non-match board/sheet consuming it | [issue-945](issue-945) |
| #946 | tightened `spacing` + new `density` UX VLM rubric, pinned by unit checks | [issue-946](issue-946) |

## What the floors actually caught

The three numeric floors were **not** met before this work, on three different
surfaces, which is why the theme was worth a container:

| Surface | Measured before | Floor |
|---------|-----------------|-------|
| Match report — date over scoreline | clear **5.0** | 8 |
| Match report — club captions over date | clear **6.0** | 8 |
| System sheet — hint over its own label | clear **3.0** | 8 |
| Play door — `▶ PLAY` in a 44-wide plate | needs **29**, had **28** | label + inset |
| League table bar — legend over sort hint | shared one row | 8 |

And because the new floors are also the VLM wording, the tightened `spacing`
rubric immediately failed `league-transfers` and then `league-table` on the live
catalogue — the table one named a defect the suite did not pin (the bar's
legend and hint were both anchored off `BAR_H`, so they moved together and
could collide at a lifted density). That is the feedback loop the two PRs were
split for.

## Acceptance

- [x] Player-visible rhythm/fit works on desktop and mobile for non-match chrome
      — asserted at 1600×900, 913×411, 2560×1440 (`tests/test_chrome_rhythm.gd`)
- [x] Sub-issues cover the agreed workstreams — #945 and #946, one PR each
- [x] Wiki Design Record published for the principle — [DR-20261202-02](dr-20261202-02)
- [x] Match HUD/overlay sizing unchanged — `tests/test_chrome_density.gd` still
      pins `hud_scale` and `chrome_scale` as two numbers
