# Evidence — issue #199

- Issue: https://github.com/waigore/footballsim/issues/199
- Playtest finding: F1 on [ux-playtest-20261126](ux-playtest-20261126)
- Change: [DR-20261126-04](dr-20261126-04) — the main menu's title block and its
  door column are placed by one layout
- Platform(s) exercised: the design-space layout read headless at every handset
  size the suite covers (desktop 1600×900, tablet 1024×600, the playtest's
  landscape handset 913×411, a short 640×360, a 640×300 stress pose and two
  portrait phones), with five and six doors. Suites headless.

## Expected

- The wordmark block (and its tagline, where it is drawn) never reaches the
  first door; `START SIM` never covers the title.
- A landscape handset keeps the tagline — the playtest's phone lost it entirely.
- Every door stays on screen at tap size, whatever the title does.
- The wordmark never paints past the sheet's right edge.

## Proof

`MenuScreen.layout` now returns both regions. The readings below are the title
block's foot (the wordmark baseline, or the tagline rule's foot) against the
first door's top, before and after.

| Design space | Doors | Before | After |
|--------------|-------|--------|-------|
| 1600×900 | 6 | clear (foot 340.5, doors 450) | unchanged |
| 913×411 (playtest phone) | 6 | **cross** — foot 154.1 over doors at 79.0 | clear — title lifted to y 82.0, tagline reads, foot 121.0, doors 129.0 |
| 913×411 | 5 | **cross** — foot 154.1 over doors at 133.0 | clear — natural pose kept, foot 154.1, doors 164.4 |
| 800×480 | 6 | **cross** — foot 173.4 over doors at 148.0 | clear — foot 173.4, doors 192.0 |
| 640×360 | 6 | **cross** — wordmark baseline 79.2 under doors at 28.0 | clear — tagline dropped, wordmark 48 at y 70.0, doors 78.0 |
| 640×300 | 6 | **cross** — baseline 66.0 over doors at 22.0 | wordmark leaves; six doors keep 44 units, 18.0 → 282.0 |
| 640×300 | 5 | **cross** — baseline 66.0 over doors at 22.0 | clear — wordmark 40, doors 62.0 |
| 411×914 (portrait) | 6 | wordmark 475 wide over a 353 room | wordmark falls to 64 (317 wide) |

The door column is unchanged where the playtest found it correct: a landscape
phone keeps 44-unit doors and the column still ends 18 units above the edge.
