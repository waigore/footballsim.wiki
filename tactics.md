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
| Opposition | `opposition.press` | `standard` / `high` / `trigger` | adds 4 m to the press travel on `high` |
| Opposition | `opposition.marking` | `zonal` / `man` | man-marking radius (30 m vs 26 m) |
| Set pieces | `set_pieces.corner` | `near_post` / `far_post` / `short` | corner aim toward the flag taken from, or a short restart |
| Set pieces | `set_pieces.free_kick` | `direct` / `worked` | shoot vs work the free kick |

`marking` is the defending side's own instruction: it sizes the radius that
*that* side's defenders reach out to pick a man up, and a defender handed a mark
covers that man, still goal-side of the ball and inside the block's defensive
line ([DR-20261127-01](dr-20261127-01)). Outside the defending penalty area a
marked back is clamped to `held ± 3` m; when his man leaves that band the mark
passes to the nearest holder or midfielder and the back holds the line
([DR-20261203-12](dr-20261203-12)).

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

## Defaults

- Kick-off values come from the club `style` in squad data; **balanced** mentality applies a zero shift, so a match with no manager input plays exactly the documented club style.
- Effective style = club style + mentality shift + manager deltas, each clamped to 0–1.
- A formation change re-slots the same eleven players by role; it never invents or removes a player.

## Live state and snapshots

- Each side has one `Tactics` object; the engine caches its effective style and MatchAI reads the cache, not the static club data.
- `to_dict` / `from_dict` round-trip both boards plus the manager's counters (changes made, last change, windows).
- All manager rolls use the match RNG, so a seed reproduces the same board.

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
