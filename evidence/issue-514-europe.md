# Evidence — issue #514 (Europe hub slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: league-sheet slice; the Europe hub on Controls, and its TONIGHT rows draw again
- PRs: [#759](https://github.com/waigore/footballsim/pull/759) (merged)
- Platform(s) exercised: 1600x900 window and a 913x411 phone window

## Expected

From #514 and the owner's landing order (… → league hub sheets → encyclopedia,
the league-sheet family last): the EUROPE hub leaves the paint path. The
competition cards, the DRAW CEREMONY caption and its pill, the carried-over and
more-draws notes, and the TONIGHT fixture rows become Controls laid out from the
same geometry `LeagueEuropeSheet.layout` already computes, so the doors, the
rows and the long-press zones keep their rects. Desktop and phone both stay
readable.

This slice also fixes a regression from #684: that PR deleted
`LeaguePlanSheet.draw` when the hub rows became Controls, but the Europe hub
still called it. Every draw raised `Invalid call. Nonexistent function 'draw'`,
and the TONIGHT rows came out blank.

## Proof

### Before

The TONIGHT heading and its club columns are there, but every fixture row is
missing — the paint pass aborted on the first `plan.draw(...)` call:

![the Europe hub before this slice, tonight rows blank at 1600x900](images/issue514-europe-hub-before-1600.png)

### After

![the Europe hub on Controls at 1600x900](images/issue514-europe-hub-1600.png)

![the same hub at a 913x411 phone window, 2x](images/issue514-europe-hub-phone-913.png)

### New widgets

- `ui/components/europe_card.gd` — one competition card: accent stripe in the
  competition's band colour, name, stage, next night, field count and entry line.
- `ui/components/section_caption.gd` — the gold section heading with its hairline
  rule.
- `ui/components/accent_chip.gd` — the gold-outlined pill the draw and cup sheets
  already painted by hand, kept so the RUN THE DRAW door keeps its gold edge.

### Wiring

`LeagueEuropeBody` pools those widgets plus a `PlanRowStrip`, settles them in
`settle(items)` and republishes the club name zones the long-press menu reads.
`LeagueEuropeSheet` exposes the body as its `europe_layer`, settles it from
`refresh`, and loses `draw_body`; the Europe pose in `LeagueView.sheets()` carries
an empty painter. `LeagueScreenPages` now settles any page-owned layer that
exposes `settle(items)`, so the Europe body, the cups list, the podium and the
plan strip all ride one door.

Canvas points outside the allowlist fall **34 → 32**; `league_europe_sheet.gd`
itself is 0.

### Logs

```text
MODE europe
DOORS europe:comp:UCL, europe:comp:UEL, europe:comp:UECL, europe:draw:UCL:Q1,
fixture:uefa-UCL-Q1-02-1, toggle:uefa-UCL-Q1-02-1, ..., back, continue
BODY cards=3 captions=2 chips=1 notes=1 rows=40
NAMES zones=80
SHOT issue514_europe_hub_desktop (1600, 900)
EXIT ok
```

```text
BODY cards=3 captions=2 chips=1 notes=1 rows=40
NAMES zones=80
SHOT issue514_europe_hub_phone (1826, 822)
EXIT ok
```

```text
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
canvas points: 203 (outside allowlist: 32; fixed ceiling 180)
patch coverage vs base: scripts/ui/league_europe_body.gd 64/64 (100%),
ui/components/europe_card.gd 69/69 (100%),
ui/components/accent_chip.gd 25/25 (100%),
ui/components/section_caption.gd 28/28 (100%),
scripts/ui/league_europe_sheet.gd 38/38 (100%)
```

## Notes

Shot with `tools/europe_hub_shots.gd` from a generated season with the UEFA
competitions on, so the hub carries all three cards, a pending UCL draw and two
UEFA nights. Hit-testing still reads the layout rects, so the card doors, the
draw door, the fixture rows, the toggles and BACK answer exactly as before; the
new `test_ui_europe_hub.gd` suite pins each pool's node geometry against its
layout rect at both window sizes, including hidden-row reuse, an empty night, a
domestic-only save and the unknown-competition fallback.

Remaining on #514 after this slice: the table, calendar, report, start/system,
interest and Europe stage/draw screens, the shared marks/blocks/chrome helpers,
and the pinned bar.
