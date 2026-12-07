# Evidence — issue #1309

- Issue: https://github.com/waigore/footballsim/issues/1309
- PRs: https://github.com/waigore/footballsim/pull/1330 (merged as `aafc8472`)
- Sub-issues: #1310 (the sheet), #1311 (overflow + confirms), #1312 (flags and
  doors), #1313 (the CI lint)
- Platform(s) exercised: macOS desktop renderer at 1600×900 (desktop pose and a
  phone pose at 730×411 with `ui_scale` 2.19), plus the CI `ux-vlm` capture for
  the same commit on the Linux renderer.

## Expected

The war sheet reads as **TRANSFER NEGOTIATIONS**: the seller is a card on the
left with its country flag and asking price, the top three live bids are bubbles
whose width carries fee and seller score, only the biggest live fee says
`HIGHEST`, the tail folds behind `ALL <n> BIDS`, and the timeline runs under
both. Tapping a bid selects it. Every god verb lives under one header `···`
control and every verb raises a confirm that names the club, the fee and the
player before the sim runs. Every club name carries a country flag and opens the
club page; every player identity opens the player page. `tools/lint_entity_doors.py`
fails a registered surface that regresses to a bare name.

## Proof

### The negotiation sheet, desktop

Four live bids on Saka: the seller card reads `Arsenal / SELLING · ASKING PRICE`
with a St George flag, the bubbles order £14.0M, £12.0M, £10.0M with `HIGHEST` on
the £14.0M, `SELLER 28` on each note line, and `ALL 4 BIDS` folds the fourth. The
instruction line reads `TAP A BID TO SELECT · USE ··· TO FORCE OR BLOCK`. The menu
door sits at `(1532, 12)` in the header lane.

![The TRANSFER NEGOTIATIONS sheet on desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-negotiation-desktop.png)

### The `···` menu

`FORCE WINNER` is dimmed until a bid is picked; `BLOCK WINDOW` is live. Both drop
from the header control, none of them is painted inline on the sheet.

![The overflow menu](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-negotiation-menu.png)

### The confirm

Picking the lead bubble and choosing `FORCE WINNER` raises
`FORCE THE TRANSFER?` — "B. Saka joins Brentford for £14.0M. The seller accepts and
the war closes." — with `FORCE` / `CANCEL` and the `ENTER` / `ESC` hints.

![The force confirm](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-negotiation-confirm.png)

### The deal inspector's menu

`FORCE THE DEAL` / `BLOCK THE DEAL` / `REWRITE TERMS` under the same header
control; the `FROM` and `TO` term rows carry their club's flag.

![The deal inspector menu](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-deal-menu.png)

### The phone pose

One column: seller card, then the three bubbles, then the instruction line; the
timeline scrolls under them. Nothing clips horizontally at 730 design units.

![The phone pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-negotiation-phone.png)

### The hub

`LIVE INTEREST` rows keep their live war door and now carry the seller's flag.

![The transfer hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1309-hub.png)

## CI

- `static-lints` runs `tools/lint_entity_doors.py --self-test` and the lint
  itself; the registry is `data/entity_surfaces.json` with shrink-only budgets
  for the pending inventory and the two locked exceptions (HUD abbreviations,
  market-news prose).
- `tests`: the impacted set proves the sheet's shape, the pick → `···` → confirm
  flow for Force, Block and Recall/Exercise, the deal inspector's flag paint, and
  the flag set itself.
- `ux-vlm` grades the four catalogue screens the market chrome touches.
