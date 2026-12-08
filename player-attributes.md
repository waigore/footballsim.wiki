# Player attributes

Fitness is the player's own `STA` (stamina) sub-stat: the condition law scales it `STA/100` into `[0, 1]` and `PHY` is the fallback when `STA` is absent ([Match](match#stamina), [Stamina constraints](stamina-constraints)). The player page shows a `CONDITION` row beside PHY.

What a player is made of, and how the game's six face bars and its overall are
read off that. Source of truth for ratings (P2). Established by
[DR-20261128-20](dr-20261128-20). Parent: [Simulation rules](simulation-rules).

## Model

| Layer | Holds | Who reads it |
|-------|-------|--------------|
| **Sub-stats** (34) | The full EA FC ability sheet: attacking, skill, movement, power, mentality, defending, goalkeeping | The watched match, through locked blends |
| **Face bars** (6) | `PAC SHO PAS DRI DEF PHY`, plus the keeper's `DIV HAN KIC REF SPD` | The Poisson model and the Simplified cards |
| **Overall** | One number for the player's own position | Cards, tables, the outcome model |
| **Card extras** | Potential, weak foot, skill moves, work rates, play styles, traits, international reputation | The encyclopedia only |

Sub-stats are stored; the face bars and the overall are **derived from them
every time**, never copied from the source sheet. A sheet that prints an
overall of 88 still has to earn it through these formulas.

Sub-stats **evolve** on a seeded monthly development curve, and the face bars
and `ovr` re-derive through these formulas after every tick. A player's
`potential` is now a live sim ceiling, not just an encyclopedia extra
([Player development](player-development), [DR-20261208-07](dr-20261208-07)).

## Face bars

Weights are integer percentages, summed then rounded half-up.

| Bar | Formula |
|-----|---------|
| PAC | sprint 55 · acceleration 45 |
| SHO | finishing 45 · long shots 20 · shot power 20 · positioning 5 · penalties 5 · volleys 5 |
| PAS | short passing 35 · vision 20 · crossing 20 · long passing 15 · free kicks 5 · curve 5 |
| DRI | dribbling 45 · ball control 30 · agility 10 · balance 5 · reactions 5 · composure 5 |
| DEF | marking 30 · standing tackle 30 · interceptions 20 · heading 10 · sliding tackle 10 |
| PHY | strength 50 · stamina 25 · aggression 20 · jumping 5 |

Keeper: `DIV HAN KIC POS` are the glove sub-stats, `REF` is reflexes, and keeper
`SPD` is the pace formula above. Every outfield bar also appears on a keeper's
card — a keeper can still be quick or strong — and every card carries its glove
bars, so a stand-in keeper's saves are priced from his own card
([DR-20261201-06](dr-20261201-06)).

## Overall

`overall = round(Σ weight·sub / 100 + position bias + reputation bonus)`

Each of the thirteen positions carries its own weight row that sums to 100 and a
small bias (GK +1, CB 0, RB/LB +2, CDM +1, CM/CAM 0, LM/RM +1, RW/LW 0, ST/CF +1).
The position is the player's **own** slot, so a centre-back is judged on
defending and a striker on finishing; a role the seed uses but the table missed
would silently borrow another row, which is why a test walks every mapped
position. A reputation of 4 or 5 adds exactly one
point; nothing else does.

The pinned tables live in `data/fc_ratings.json` and are read by both the build
tool and the game (`scripts/data/fc_ratings.gd`), so a formula change cannot
mean two different cards.

## Unmatched players

The shipped sheet is a September 2025 card release; a squad can carry a transfer
or an academy call-up it has never seen. Those players get **synthesized**
sub-stats from their club's strength band and their role, then run through the
exact same derivation. They are marked `ratings_matched = 0`; the encyclopedia
says `SOURCE · SYNTHESIZED` rather than naming the sheet.

Matching, strongest key first: squad birthday → birthday anywhere (name or card
corroborates) → squad name → name anywhere → squad surname. Any candidate whose
birthday disagrees, whose positions cannot be read as this player's line, or
whose card derives a dozen points from the sheet's own overall, is someone else.
The ratings run gates the **PL, La Liga and Bundesliga XIs** at 90 % matched and
fails the build below it; whole-squad cover is reported, not gated, because a
sheet genuinely trails a season's new faces.

## In the UI

One shared preference, defaulting to **Simplified**:

- **Simplified** — the six face bars (or the glove set). The Poisson model and
  the Simplified cards read these.
- **Full** — the whole sub-stat sheet in a compact multi-column layout, plus the
  card extras.

The toggle sits on the player page, on a club's squad table (which gains the six
face columns), and on the in-match player card, which swaps its bars for the
sheet. The preference persists across screens in `prefs.cfg`.

## What the sim sees

The watched match reads the full 34-sub-stat sheet through **locked blends** —
the pinned weights in `scripts/sim/attrs/live_attrs.gd`. A live face bar is that
blend of the sheet; a shot's close and long quality follow the finishing and
long-shot sub-stats, and a miss sprays by the shooting blend. The **Poisson**
model and the **Simplified** cards keep the derived face bars, so the two paths
diverge exactly where the sheet is finer than the six bars. The `live-attrs`
domain (C-ATTR-01..04) proves the wiring ([DR-20261205-04](dr-20261205-04)).
