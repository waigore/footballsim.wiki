# Live tactics

The Football Manager–style board a side carries into a match, and the levers its manager can change during it. Parent: [Match](match). Established by [DR-20261122-05](dr-20261122-05). The pitch brain consumes it ([Match AI](match-ai)); the dugout changes it ([AI](ai)).

## Fields

| Group | Field | Values | Pitch effect |
|-------|-------|--------|--------------|
| Mentality | `mentality` | `very_defensive` … `very_attacking` | shifts line, press, tempo, directness, width, possession |
| Shape | `formation` | one of the closed catalogue | base shirt slots for the same eleven |
| Shape | `width` | 0–1 | lateral stretch in possession |
| Shape | `line` | 0–1 | defensive line height: `8 + 34 × line` m |
| Shape | `press` | 0–1 | how far the press travels (`5 + 13 × press` m) and the press budget (one below 0.35, two above 0.65 away from the own third) |
| Possession | `tempo` | 0–1 | ball circulation speed (pass pace) |
| Possession | `directness` | 0–1 | forward-pass bias vs retention |
| Possession | `crossing` | 0–1 | cross preference and cross accuracy |
| Game management | `time_wasting` | 0–1 | how long a leading side holds dead balls from the 70th minute |
| Roles | `roles` | role → `defend` / `support` / `attack` | push offset for that role |
| Out of possession | `press_trigger` (alias `opposition.press`) | `standard` / `high` | `high` adds 4 m press travel, a two-presser budget away from the own third, and cover shading in the opponent's build-up third |
| Out of possession | `marking` (alias `opposition.marking`) | `zonal` / `man` | man-marking pickup radius 30 m vs zonal 26 m, read off the defending side |
| Set pieces | `set_pieces.corner` | `near_post` / `far_post` / `short` | corner aim toward the flag taken from, or a short restart |
| Set pieces | `set_pieces.free_kick` | `direct` / `worked` | shoot vs work the free kick |

`marking` is the defending side's own instruction: it sizes the radius that
*that* side's defenders reach out to pick a man up, and a defender handed a mark
covers that man, still goal-side of the ball and inside the block's defensive
line ([DR-20261127-01](dr-20261127-01)). Outside the defending penalty area a
marked back is clamped to `held ± 3` m; when his man leaves that band the mark
passes to the nearest holder or midfielder and the back holds the line
([DR-20261203-12](dr-20261203-12)).

## Out of possession

The board names the two defending instructions once: **press trigger**
(`press_trigger`, stored as `opposition.press`) and **marking** (`marking`, stored
as `opposition.marking`). The snapshot keys `opposition.press` and
`opposition.marking` stay compatible with older saves. The accepted values are
closed: `standard` / `high` and `zonal` / `man`. A missing or unknown value reads
as `standard` / `zonal`, an attempt to write anything else is ignored, and the
old inert `trigger` value is gone ([DR-20261210-04](dr-20261210-04)).

`high` press trigger changes three things:
- **Travel.** It adds `4 m` to the press travel (`5 + 13 × press`, plus the bonus).
- **Budget.** Away from the own third (ball depth at least `35 m`) it sends two
  pressers instead of one; inside the own third it stays at one.
- **Cover.** In the opponent's build-up third (ball depth above `60 m`) it lets
  the cover shade a lateral outlet, still at least `2 m` off the carrier.

`standard` plays exactly like an absent value. The separate live wide-ball or
pass-chain escalation is the **in-play press cue**, not the tactical
`press_trigger` ([Match AI](match-ai)).

**Kickoff defaults.** A high-pressing club opens on `high`; a tight-marking,
high-aggression identity opens on `man`; every other club opens on `standard` /
`zonal`. An explicit club or manager preference wins. In the current snapshot
Leeds opens `high` / `zonal`; Arsenal and Crystal Palace open `man`;
Bournemouth, Liverpool, Newcastle and Tottenham open on both.

**Dugout calls.** A manager with the `press_trigger` lever pushes to `high` when
chasing, trailing late or playing against ten; he returns to `standard` when
protecting a lead, tiring, or down to ten. A manager with the `marking` lever
switches to `man` to lock down a lead, answer an opponent change or defend
compactly; he returns to `zonal` when chasing or tiring. Both calls spend the
same three-change tactics budget as every other lever.

`crossing` is read twice: the carrier's choice of a cross at all
(`MatchAIPlanning.cross_pull`: `0.5` is the league default and reproduces the old
flat pull exactly), and the ball's own aim error in `pass_ball`
([DR-20261126-22](dr-20261126-22)).

`aggression` is the club's own bar rather than a lever the dugout pulls: no
manager profile lists it and the board has no delta for it. It is read twice in
the same challenge — the tackle chance leans toward the more aggressive side and
the foul risk of a lost challenge leans with it — and the league's mean
(`0.535`) is the neutral point, so the shipped sides play on aggregate the
football they always played ([DR-20261126-24](dr-20261126-24)).

## Shape catalogue

The closed v1 list, each an ordered set of eleven shirts:

| Line | Shapes |
|------|--------|
| Four at the back | `4-2-3-1`, `4-3-3`, `4-4-2`, `4-1-4-1`, `4-2-2-2`, `4-3-2-1`, `4-3-1-2` |
| Three at the back | `3-5-2`, `3-4-2-1`, `3-4-3`, `3-4-1-2`, `5-3-2` |

Shirt identity is the index, not the job: `4-4-2` fields two strikers and
`5-3-2` three centre-backs. A shape the side fields is always one of these ids;
an external label maps to the nearest by line counts ([DR-20261202-01](dr-20261202-01)).

## Seating by shirt

Every starter stands in his own shirt's slot of the live shape
([DR-20261220-01](dr-20261220-01)):

- Saved starter rows carry their `1..N` slot order as the shirt; the engine uses explicit unique `shirt` values when present and otherwise assigns `1..N` from row order. The nominated keeper always holds shirt `1`. A short side of seven to ten fills shirts `1..N` contiguously and leaves the trailing slots empty — never a generic fallback coordinate.
- A formation change reseats the `N` active players into the new shape's slots `1..N` (trailing slots stay empty for a short side). Slot 1 takes the active keeper; outfielders fill slots `2..N` in three passes over open slots in published order — exact job, then same role family (`GK`; `FB` = `RB/LB/RWB/LWB`; `CB` = `RCB/CB/LCB`; `PIVOT` = `RDM/LDM/CDM/CM`; `WING` = `RW/LW/RM/LM`; `CAM`; `ST`), then any remaining body — highest overall first, ties by lower squad number then player id. Each man updates his shirt and his slot; the card's role stays unchanged.
- Shirts survive substitutions (the incoming body inherits the outgoing shirt), stand-in keepers (shirt `1`), removals (the shirt stays empty until the next shape change) and snapshots. The seating law is `C-LINEUP-07`, audited in the engine at kick-off, every change, every substitution and every promotion.

## Defaults

- Kick-off values come from the club `style` in squad data; **balanced** mentality applies a zero shift, so a match with no manager input plays exactly the documented club style.
- Effective style = club style + mentality shift + manager deltas, each clamped to 0–1.
- A formation change reseats the active players by shirt into contiguous `1..N` slots of the new shape; it never invents or removes a player ([Seating by shirt](tactics#seating-by-shirt), [DR-20261220-01](dr-20261220-01)).

## Live state and snapshots

- Each side has one `Tactics` object; the engine caches its effective style and MatchAI reads the cache, not the static club data.
- `to_dict` / `from_dict` round-trip both boards plus the manager's counters (changes made, last change, windows).
- All manager rolls use the match RNG, so a seed reproduces the same board.

## The live dugout window

The live match HUD carries a non-blocking **DUGOUT** window. Open it from the
control bar (`DUGOUT`, key `D`), from the manager toast card, or from the same
bar when it reads `CLOSE`; `HIDE HUD` closes it. The window never pauses the
match and never covers the control bar.

It shows both boards side by side on desktop and as one scrollable column on a
phone:
- the manager, formation and mentality;
- the active defending setup (`marking`, press trigger);
- the active shifts from `Tactics.describe()`, including line, press, tempo,
  width, directness and time-wasting;
- changes used (`X/3`) and substitutions / windows used;
- a newest-first **Manager calls** feed built from `MatchManager.decisions`,
  naming the minute, club, manager, reason and plain-English change labels.

The feed refreshes during play, half-time and extra time without taking input
away from the pitch. Wheel over the window on desktop and drag on a phone scroll
the overflow. The manager card keeps its short announcement and now opens this
window.

## Consumption map

| Path | Fields read |
|------|-------------|
| `MatchAI` shape / press / marks | `width`, `line`, `press`, `press_trigger`, `marking`, `roles` |
| `MatchAI` on-ball decisions | `possession`, `directness`, `roles`, `crossing` (how much the cross is wanted) |
| `MatchAIRuns` typed runs | `directness` (gates `behind`), `roles` (eligibility vs the rest-defence floor), `width` (attacking span) |
| Passing (`pass_ball`) | `tempo` (pace), `crossing` (cross error) |
| Goal kicks, corners, free kicks | `possession`, `set_pieces.corner`, `set_pieces.free_kick` |
| Challenge (`_attempt_tackle`) | `aggression` (tackle chance and foul risk) |
| Dead-ball patience | `time_wasting` |

`MatchAIRuns` commits typed off-ball runs (`behind`, `check`, `overlap`,
`box_crash`) that the carrier's pass rewards, so a higher `directness` leans the
movement toward runs in behind while `roles` and the rest-defence floor keep the
shape safe ([Match AI](match-ai), [DR-20261205-01](dr-20261205-01)).
