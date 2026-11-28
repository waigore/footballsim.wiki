# Evidence — issue #411 (container; covers #413, #414, #415, #416)

- Issue: https://github.com/waigore/footballsim/issues/411
- Platform(s) exercised: macOS desktop at 1600 × 900, and the handset design
  space at 730 × 411 (the same layout a phone lays out in)
- Capture: `tools/attr_view_shots.gd` (real game scene, real seed, focuses
  Casemiro and opens B. Fernandes)

## Expected

- Every player carries the full 34-stat FC sheet, scraped or synthesized.
- Face bars and overall are derived from that sheet, never copied from it.
- Simplified is the default reading; Full is one press away on the player page,
  the squad table and the in-match card, behind one shared preference.
- Full is a compact multi-column grid and stays readable on a desk and a phone.
- The match sim still reads face bars only.

## Proof

| Check | Where |
|-------|-------|
| Player page, Simplified: the six face bars as shipped | [player simplified](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_player_simplified.png) |
| Player page, Full: six bands in three columns, then the card extras | [player full](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_player_full.png) |
| Player page, Full on a phone: the same six bands in two columns | [player full phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_player_full_phone.png) |
| Club squad table, Full: `PAC SHO PAS DRI DEF PHY` after `OVR` | [club full](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_club_full.png) |
| Club squad table, Full on a phone | [club full phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_club_full_compact.png) |
| In-match card, Simplified: six bars, `SIMPLE` / `FULL` pair above `PROFILE ›` | [card simplified](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_match_simplified.png) |
| In-match card, Full: the whole sheet in a four-column grid | [card full](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_match_full.png) |
| In-match card on a phone: `FULL SHEET ›` beside `PROFILE ›`, bars intact | [card phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_match_full_phone.png) |
| Hide HUD, paused: `PAUSED` beside a real `RESUME` door; the pitch keeps its tokens and names | [hidden](https://raw.githubusercontent.com/wiki/waigore/footballsim/images/issue411_match_hud_hidden.png) |

### Geometry, as printed by the capture tool

```text
player page 1280×720  door SIMPLIFIED/FULL 572×34 each, grid 3 cols × 1160 wide
player page  730×411  door SIMPLIFIED/FULL 333×34 each, grid 2 cols × 683 wide
club page   1280×720  thead # PLAYER POS OVR PAC SHO PAS DRI DEF PHY
match card  1600×900  rect (1302,198) 286×452, door (1316,594) 258×18
match card   730×411  rect 340×114, door (400,210) 206×16, PROFILE (618,210) 86×16
```

### The derivation, on the shipped seed (4 309 players)

```text
verify: OK — every player carries all 34 sub-stats, and every stored card
re-derives from its own sheet
ratings PL: XI 212/220 (96.4%), squad 350/366 (95.6%)
ratings LL: XI 200/220 (90.9%), squad 451/520 (86.7%)
ratings BL: XI 185/198 (93.4%), squad 423/468 (90.4%)
```

Derived overall against the sheet's own printed overall, on the 293 matched PL
players whose name and birthday resolve: 214 exact, mean −0.21, worst −6.
