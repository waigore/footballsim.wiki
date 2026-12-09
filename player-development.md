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
- **Mentoring:** a senior at the club (age 26+, at least 75 overall or 3 above
  the youth) lifts `mentor` for a developing teammate.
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
([UX — Transfer hub](transfer-hub)). The club page gains an `ACADEMY` hub below
`SQUAD` with the three grades and a youth table carrying a `PROMOTE` action.

### Player form

The season also shows a `FORM` block on the Player Wiki while a save is open:
the rolling average and the last five ratings from `player_form`, on the same
`[4.0, 10.0]` scale as the match rating, coloured green (`≥ 7.5`), neutral
(`6.0–7.4`) or red (`< 6.0`), and `—` with no appearances. The block is omitted
from the `PLAYERS OF INTEREST` shortlist rows, which stay concise. The exact
write/skip/clear lifecycle is on [Season](season#players-of-interest).

## For agents

- Code: `scripts/sim/development/` (the curve, families, seed, bootstrap, tick),
  `scripts/sim/market/academy_promotion.gd`, `scripts/sim/market/youth_intake.gd`,
  `scripts/sim/shared/player_roster.gd`, `data/development_constraints.json`.
- `SCHEMA_VERSION` bumped `24 → 25`; new saves only
  ([Multi-season](multi-season) §New saves only).
- Constraints: [Development constraints](development-constraints).
- Rules and code by #1356 (container), #1357, #1358, #1359, #1360, #1361, #1362.
