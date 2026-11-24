# Evidence — issue #89

- Issue: https://github.com/waigore/footballsim/issues/89 (with #90, #91, #92, #93, #94)
- PR: [#97](https://github.com/waigore/footballsim/pull/97) (squash auto-merge)
- Design record: [DR-20261124-04](dr-20261124-04)
- Rules: [Season — Goal clips](season) · [ux/league-season](ux/league-season)
- Platform(s) exercised: macOS desktop (windowed 1600×900 capture); generation
  and storage are platform-blind, and the ▶ door is a design-unit tap target.

## Expected

Every goal on a league match report carries one commentary line and a playable
pitch clip; ▶ plays that goal through the normal broadcast viewer; scorer,
assist and minute on the clip match the report; reopening a save replays the
same clip and the same words; watched fixtures keep the goal that actually
happened.

## Proof

`tools/goal_clip_shots.gd` (a real windowed run, not headless) built a generated
season, settled one matchday, opened `gw01-ARS-BOU` and shot the report, then
pressed the first `▶`:

```
REPORT fixture=gw01-ARS-BOU goals=8 mode=report
  goal 0 35' T. Adams · GOAL! T. Adams scores — BOU 1-0 ARS.
  goal 1 47' M. Ødegaard · GOAL! M. Ødegaard scores — ARS 1-1 BOU. Level!
  ...
CLIP started door=goal:0 replay=true home=ARS away=BOU
CLIP clock=34:57 score=[0, 1]
DONE back to report mode=report layer=true
```

![Match report with a commentary line and ▶ per goal](images/issue-89-report.jpg)

![The stored clip playing on the broadcast, REPLAY banner up](images/issue-89-clip.jpg)

`tests/test_goal_highlights.gd` (19 cases) covers the pack itself:

- pack/unpack round trip, and a refused codec version;
- the same save seed + fixture + goal index reproduces byte-identical clips,
  while a different seed does not;
- the clip ends with the report's goal (score and clock), and an away goal is
  mirrored toward the away side's net;
- one commentary line, deterministic, naming the scorer and reading the
  scoreline from the scoring side;
- a settled matchday stores one clip per reported goal, and the clip's scorer,
  assist and minute agree with its row;
- closing and reopening the save returns the same clip bytes and words;
- a live goal is cut from the snapshot ring (and is not cut from an empty one);
- opening a save whose `goal_highlight` table was dropped re-creates it.

`tests/test_league_ui.gd` drives the report door through the real scene: ▶ starts
a clip, the report comes back on skip, the number keys do the same, and an empty
report offers no ▶. `tests/test_league_sheets.gd` asserts the ▶ door is at least
24×24 design units, sits inside its goal row, and is absent on cards and roundup
rows.

## Cost measured

- One clip: ~8 KB packed (121 poses × 22 players, gzipped); a season of ~1000
  goals adds roughly 8 MB to its save.
- Generation: pure arithmetic, no engine ticks — a matchday of clips is
  milliseconds on the Continue path, so no chunking was needed.
