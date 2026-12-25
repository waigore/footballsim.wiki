# Player development

Every card grows and declines on a **deterministic, seeded monthly curve**. A
club's facilities, coaching and mentoring grades shape the pace, and youth live
in a separate academy roster until the senior squad calls them up. Player
mechanics source of truth (P2). Established by
[DR-20261208-07](dr-20261208-07), which supersedes
[DR-20261128-25](dr-20261128-25). Parent: [Simulation rules](simulation-rules).

## Peak age and the five families

Each player carries one **peak age**, drawn once by a deterministic Box-Muller
over the save seed:

| Role | Distribution | Clamp |
|------|--------------|-------|
| Outfield | `N(27.0, 2.5)` | `[23.0, 33.0]` |
| Keeper | `N(29.5, 2.5)` | `[25.0, 35.0]` |

The 34 sub-stats partition into five **families**, each with a fixed peak
offset from the player's peak:

| Family | Offset | Sub-stats |
|--------|--------|-----------|
| Pace & Physical | `-2.0` | acceleration, sprint speed, agility, balance, stamina, strength, jumping |
| Finishing & Dribbling | `0.0` | finishing, shot power, long shots, volleys, penalties, dribbling, ball control |
| Passing & Vision | `+1.0` | short passing, long passing, crossing, curve, free-kick accuracy, vision |
| Defending & Mentality | `+1.5` | marking, standing tackle, sliding tackle, interceptions, heading, aggression, positioning, reactions, composure |
| Keeper Gloves | `+1.0` | diving, handling, kicking, positioning, reflexes |

Outfield gloves are **frozen** — they never develop. A keeper develops every
family.

## The monthly tick

On the first day of each month (`…-01`), after the monthly finance and wage
checks, every player on an active non-stub club develops. Each sub-stat moves a
fraction toward or away from its value along a logistic curve:

- **Phase:** growing before `peak − 1.0`, a plateau inside
  `[peak − 1.0, peak + 1.5]`, declining after.
- **Grow:** `base_up × phase × env_up × mentor × noise × damper`, capped by the
  remaining room to the stored ceiling.
- **Decline:** `base_down × phase × env_down × noise × floor damper`, floored at
  1.
- **Environment:** `env_up` rises with `facilities + coaching`; `env_down` falls
  as the same grades rise, so a strong club declines more slowly.
- **Mentoring:** a different senior teammate at the club (age 26+, at least 75
  overall or 3 above the player) in the same position group lifts `mentor` for
  a developing player. Free agents never mentor or receive mentoring, and a
  player never mentors himself. See [Club grades](#club-grades) for the seven
  position groups and the exact boost.
- **Noise:** a per-month, per-family multiplier seeds from the save seed, the
  player id and the month key, so a fixed seed walks the same path twice.

The sub-stat stays a **float** in `player_development.sub_exact`, so a monthly
delta under 0.5 does not round to zero forever. After every tick the integer
`player.subs`, the face bars and `ovr` are re-derived through
`FCRatings.card(subs, role, intl_rep)` ([Player attributes](player-attributes)).

**Free agents** stagnate before their peak (`0` growth) and decline normally
after it at `env_decline = 1.15`, `mentor = 1.0`.

Monthly OVR history is recorded in `player_development_history` whenever the
overall moves, plus a snapshot every January and July, so the encyclopedia can
draw the curve without replaying the sim.

## Club grades

Each active non-stub club holds three integer grades `1..5` — `facilities`,
`coaching`, `mentoring` — seeded once from its `reputation` and never
overwritten on reload or rollover:

| Reputation | Base grade |
|------------|------------|
| `< 25` | 1 |
| `25–44` | 2 |
| `45–64` | 3 |
| `65–82` | 4 |
| `≥ 83` | 5 |

Each axis takes a `{-1, 0, +1}` jitter from the seed, clamped to `1..5`.

### Grade words and player-facing effects

Every grade is clamped to `1..5` (default `3` when missing) and has one canonical
word:

| Grade | Word |
|------:|------|
| 1 | Poor |
| 2 | Basic |
| 3 | Average |
| 4 | Good |
| 5 | Elite |

The Custom Club Wizard shows `n · Word` (for example `3 · Average`); the Team
Dashboard shows `n / 5 · WORD` (for example `4 / 5 · GOOD`). Each grade carries
one always-visible meaning:

- **Facilities:** "Training ground quality. Adds to Coaching to set how fast
  every player improves and how slowly they decline."
- **Coaching:** "Coaching staff quality. Counts equally with Facilities; the two
  grades are added together."
- **Mentoring:** "How much a senior mentor speeds up a developing teammate.
  Only helps players who have a mentor."

Let `F` = Facilities, `C` = Coaching, `M` = Mentoring and `S = F + C`. The
average baseline is `3 + 3` (`S = 6`). Both screens show the live figures:

| Row | Formula | Reading |
|-----|---------|---------|
| Growth speed | `(env_up(F, C) − env_up(3, 3)) × 100% = (S − 6) × 7.5%` | `Average` at `S = 6`, else `<pct>% faster than average` or `<pct>% slower than average` |
| Decline after peak | `(env_down(F, C) − env_down(3, 3)) × 100% = (6 − S) × 3.75%` | `Average` at `S = 6`, else `<pct>% slower than average` (higher grades) or `<pct>% faster than average` (lower grades) |
| New youth potential | `room = clamp((S − 2) / 8, 0, 1)`, `low = round(8 + 14 × room)`, `high = low + 4` | `+<low> to +<high> above starting rating (cap 99); 1 in 25 gets +6 more` — `+8 to +12` at `1+1`, `+15 to +19` at `3+3`, `+22 to +26` at `5+5` |
| Mentor boost | `(mentor(M, true) − MENTOR_BASE) × 100% = 4% × M` | `Mentored players improve <pct>% faster` — `4%`, `8%`, `12%`, `16%`, `20%` |
| Players with a mentor now | Live save: seeded `peak_age` + current-date age across senior and academy players. Wizard: mean peak ages until a save starts | `<mentored> of <developing> developing players`, with `(est.)` in the wizard; `0 developing players` when none are growing |

Percentages show **up to two decimal places**, trimming trailing zeros and a
trailing decimal point (`3.75%`, `7.5%`, `11.25%`, `15%`, `30%`).

**Position groups and mentor eligibility.** A mentor is a **different teammate**
in the same club and the same position group among the seven `MarketValuation.FAMILY`
groups:

| Group | Roles |
|-------|-------|
| GK | GK |
| FB | RB, LB |
| CB | RCB, CB, LCB |
| CM/DM | RDM, LDM, CDM, CM |
| Wing | RW, LW, RM, LM |
| CAM | CAM |
| ST | ST |

The mentor must be aged `26+` with `ovr ≥ 75` or `ovr ≥ player.ovr + 3`. Free
agents never mentor or receive mentoring. The monthly tick tracks the top two
senior ratings per `(club_id, family)` so a 26+ player can never count himself as
his own mentor while the tick stays `O(N)`.

**Developing players.** A player is developing when
`DevelopmentCurve.band(age, peak_age) == "GROWING"` (`age < peak_age − 1.0`,
matching the `GROW` phase badge).

- **Team Dashboard (live save):** uses each player's seeded `peak_age` from
  `player_development` and current-date age across the club's senior and academy
  players, and shows `<mentored> of <developing> developing players`.
- **Custom Club Wizard Academy step (no save seed yet):** falls back to each role's
  mean peak age — `27.0` outfield (`age < 26`) and `29.5` for a goalkeeper
  (`age < 29`) — over the draft squad, and shows
  `<mentored> of <developing> developing players (est.)`.
- **Zero developing players:** reads `0 developing players`, never
  `0 of 0 developing players`.

Both screens also show the mentor rule and the note: "Facilities and Coaching
affect the whole squad, not only youth. How many youth arrive each season and
how good they start depend on club reputation, not these grades." Decision:
[DR-20261225-08](dr-20261225-08).

## The academy

Youth intake lands in a **separate academy roster** (`player.roster =
'academy'`), not on the senior books. While in the academy a player:

- holds `squad = 'academy'` and no senior shirt number;
- draws **no senior contract** and **no registration**, so he never touches the
  25-man list, the wage bill or the FFP budget;
- is excluded from the match XI, the senior squad queries, the AI shortlist and
  the free-agent pool;
- cannot be bought or loaned until he is promoted.

**Season 0 cohort:** a new save opens with **2–8 academy youth per active
non-stub club**, so academies are populated on Day 1. **Rollover intake** adds a
new class each season, scoped to the finishing hemisphere on two-continent
saves (fixing the two-continent intake bug). A youth's potential scales with his
club's facilities and coaching, with a rare wonderkid tail.

## Promotion and graduation

- **AI promotion** runs every month after the development tick, at the rollover
  before the new intake, and as a matchday emergency before signing free agents.
  A youth aged **17+** is promoted when his overall is within 4 of the senior
  median, or within 10 when the senior squad is short (fewer than 22, or a group
  below its required depth). Capped at **2 per club per month** on normal ticks.
- **God `PROMOTE`** is allowed at **16+**, on any day, even under an FFP embargo
  or arrears, from the club Academy hub or the academy player page. An over-21
  promotion consumes a 25 slot and refuses with `LIST FULL` when 25 are taken; a
  U21-exempt call-up uses 0 slots.
- **Promotion** flips the roster atomically: a senior shirt, a three-year
  contract, domestic and UEFA registration, a `promoted` news line, and
  `homegrown_club_id` kept.
- **Graduation:** an academy player still unpromoted at **21** gets one AI merit
  check at rollover; if he is still not promoted he graduates to **free agency**,
  keeping academies realistically sized.

Retirement (35–40+) is unchanged and applies to both rosters
([Multi-season](multi-season)).

## What the player reads

The encyclopedia player page shows a `DEVELOPMENT` section: current and
potential overall, growth phase, peak age, and a growth curve with a
`OVERVIEW | BY FAMILY` toggle, plus a `PROMOTE` door for an academy player
([UX — Player dashboard](ux/player-dashboard)). The club page gains an `ACADEMY`
hub below `SQUAD`: the three grades with their words, meanings and live effects,
the mentor count and notes, and a youth table carrying a `PROMOTE` action. The club page's position race is covered by
[UX — Team dashboard](ux/team-dashboard).

### Reading the development curve

Every wiki curve is readable without hovering:

- **Lines:** recorded history is one solid line in the club accent. The
  expected projection is one continuous dashed line (6 units drawn, 4 units
  gap) in the same accent at 72% opacity. History is extended to the gold `NOW`
  dot when an older snapshot exists, and the projection starts at that dot. On
  Day 1 there is no solid history line, just the dot and the dashed projection.
- **Legend and axes:** an always-visible legend shows a solid `HISTORY` swatch,
  a dashed `PROJECTION` swatch, a gold dot `NOW` and a vertical `PEAK` tick.
  The y-axis reads `OVR` with the top and bottom tick values, and the x-axis
  reads `AGE` between the integer start and end ages. On narrow phone widths the
  legend wraps cleanly into two rows. Every chart caption, tick and legend label
  is at least 10 design units.
- **Bounds and edge-safe labels:** the y-axis covers the current overall, the
  potential, every history point and every projection point, with 3 OVR padding
  and a minimum span of 6 OVR, clamped to 1..99, so a declining projection is
  never clipped flat. The `PEAK` label flips left of its tick near the right
  edge, and the gold `NOW` value flips left of its dot near that edge.
- **Notices:** a curve note such as `NO CLUB ENVIRONMENT — PROJECTION ASSUMES NO
  GROWTH` for a free agent sits in its own note row below the chart, never over
  the curve or the `PEAK` label.

### Career-stage examples

On `OVERVIEW` only, an `EXAMPLE CURVES` section follows the curve (and, for an
academy youth, follows the `PROMOTE` door and its note) with the line
`HOW FOUR TYPICAL PLAYERS DEVELOP UNDER THE SAME MODEL` and four compact
example cards: **Wonderkid · Early Rise**, **Average Starter · Prime**, **Late
Bloomer · Late Peak** and **Declining Veteran · Past Peak**.

Each example is generated by the real development pipeline
(`DevelopmentCurve.project` then `FCRatings.card`) from a fixed outfield (`CM`)
preset: fixed sub-stats, ceiling, standard floor, peak age (`23..33`), club
grades (`1..5`), mentoring flag and seed. The points are split at each example's
current age: ages up to now paint as solid history, the current age is the gold
`NOW` dot, and ages from now paint as the continuous dashed projection with its
`PEAK` tick and `OVR` / `AGE` bounds. Examples are computed once and cached, so
they are identical every session. Desktop shows a 2×2 grid; a compact phone
stacks them 1×4 and shares the main curve's legend.

### Player form

The season also shows a `FORM` block on the Player Wiki while a save is open:
the rolling average and the last five ratings from `player_form`, on the same
`[4.0, 10.0]` scale as the match rating, coloured green (`≥ 7.5`), neutral
(`6.0–7.4`) or red (`< 6.0`), and `—` with no appearances. The block is omitted
from the `PLAYERS OF INTEREST` shortlist rows, which stay concise. The exact
write/skip/clear lifecycle is on [Season](season#players-of-interest).

## For agents

- Code: `scripts/sim/development/` (the curve, archetypes, families, seed,
  bootstrap, tick), `scripts/sim/market/academy_promotion.gd`,
  `scripts/sim/market/youth_intake.gd`, `scripts/sim/shared/player_roster.gd`,
  `data/development_constraints.json`.
- `SCHEMA_VERSION` bumped `24 → 25`; new saves only
  ([Multi-season](multi-season) §New saves only).
- Constraints: [Development constraints](development-constraints) (`C-DEV-08`
  covers the deterministic example generator).
- Rules and code by #1356 (container), #1357, #1358, #1359, #1360, #1361, #1362.
