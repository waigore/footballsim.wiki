# Evidence — #459: the cups destination

| Field | Value |
|-------|-------|
| **Issue** | [#459](https://github.com/waigore/footballsim/issues/459) |
| **Record** | [DR-20261128-17](dr-20261128-17); the watched-tie rule of [DR-20261128-22](dr-20261128-22) is still ahead of code (#475) |
| **PR** | [#477](https://github.com/waigore/footballsim/pull/477) (merged) |
| **Capture** | `godot --path . --resolution 1600x900 --script res://tools/cups_shots.gd` |

A generated Premier League season with England's cups on, played to 26 December
2026 so the FA Cup stands in the third round and the Community Shield is settled.
Each shot is the real scene at 1600×900, not a mock.

| Pose | What it shows |
|------|---------------|
| Panel | The left drawer with the `CUPS` row between Calendar and Teams of Interest, its own trophy icon |
| Cups hub | One card per cup: FA Cup `THIRD ROUND · 64 CLUBS IN`, Carabao `SEMI-FINALS · 4 CLUBS IN`, Community Shield `COMPLETE · Arsenal BEAT Manchester City · 1–0` |
| Cup page | The FA Cup's page, its caption reading the live stage, and the round rail with played rounds at `40 OF 40` and the open round at `0 OF 32` |
| Round rail | The third round selected, its eight fixtures listed with both clubs and a kick-off |
| Supercup | The Community Shield's own page, one round, one tie |

## Screenshots

The catalogue's own eleven screens were re-shot on this branch for the ux-vlm
gate; they are unchanged by the cups work except where the panel gained a row.

![The panel with its CUPS row](evidence/images/dr-20261128-22-panel-1600.png)

![The cups hub: one card per cup](evidence/images/dr-20261128-22-hub-1600.png)

![The FA Cup page and its round rail](evidence/images/dr-20261128-22-cup_page-1600.png)

![The third round selected](evidence/images/dr-20261128-22-round_rail-1600.png)

![The Community Shield's own page](evidence/images/dr-20261128-22-supercup-1600.png)

## What the capture caught

Two defects were found by reading these frames and fixed before the PR:

1. A settled cup still read `2 CLUBS IN` under `COMPLETE` — the count of the
   final's two entrants is not a live figure. It now reads the result line.
2. The result line named the winner and the runner-up but the score's order was
   the tie's home side, so a card could read `Arsenal BEAT Manchester City 0–1`.
   The score now reads from the winner's side, with any shootout appended.

## The rest of the surface (this branch)

The bracket, the draw ceremony, the calendar cup night, the wizard's cup
switches and the encyclopedia cup page were captured on the same season:

![New League with a country's domestic-cups switch](images/ux-20261128-cup-wizard.png)

![Cups hub from this branch](images/ux-20261128-cup-hub.png)

![Cup bracket with both clubs and TO PLAY or the score](images/ux-20261128-cup-bracket.png)

![Draw ceremony, settled before it opens](images/ux-20261128-cup-draw.png)

![A cup night on the calendar](images/ux-20261128-cup-calendar.png)

![Domestic honours on the podium](images/ux-20261128-cup-podium.png)

![The cup page in the encyclopedia](images/ux-20261128-cup-encyclopedia.png)
