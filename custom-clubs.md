# Custom clubs

Players can build their own clubs and swap them into a new save in place of an
existing league club. Each custom club lives in its own file in the player's
profile, separate from league saves, so the same club can be used in many saves
and edited by hand. Decision: [DR-20261222-04](dr-20261222-04).

## Where clubs are stored

- One file per club: `user://custom_clubs/<club id>.json`. The club id is a
  random lowercase UUID v4 that never changes and must match the file name.
- Saving is atomic: the game writes a hidden temp file in the same folder,
  flushes it, then renames it over the real file. A crash mid-save never leaves
  half a file.
- Keys the game does not know are kept when the club is saved again, at the top
  level and inside sections, so hand-made additions survive.
- A broken file never hides good ones. The club list shows valid clubs normally
  and lists each broken file separately, with its name and the exact problem.
- **Duplicate** copies a club with a new club id, new player ids and
  "(copy)" added to the name.

## File format (version 1)

| Field | Rule |
|-------|------|
| `format` | always `footballsim.custom_club` |
| `version` | `1`. A file with a higher version, or another `format`, is refused with a clear message |
| `id` | lowercase UUID v4 matching the file name |
| `identity` | `name`, `short` (both required), `abbr` (2–4 capital letters), `nickname`, `city`, `nation` (a known 3-letter country code) |
| `colours` | `primary`, `shorts`, `gk` (hex colours), `pattern` (`solid`, `halves`, `stripes`, `hoops`, `sash`); optional `dark`, `light`, `text`, worked out from `primary` when left out |
| `stadium` | `name` (required), `capacity` 400–120,000 |
| `stature` | `minnow`, `modest`, `established`, `contender` or `giant` |
| `finance_overrides` | optional; `cash`, `revenue_base`, `wage_budget` (whole pounds, or empty) and `reputation` (1–99 or empty) |
| `tactics` | `formation` and optional `second_formation` from the formation list, plus 8 style values from 0.0 to 1.0: possession, tempo, press, line, width, directness, crossing, aggression |
| `manager` | `name`, `nation`, `date_of_birth` (`YYYY-MM-DD`), `mentality` (`cautious`, `balanced`, `positive`), `levers`, `trait`, five personality values 0.0–1.0 (`reactive`, `stubborn`, `risk`, `patience`, `sub_style`), optional `press_trigger` (`standard`, `high`) and `marking` (`zonal`, `man`) |
| `academy` | `facilities`, `coaching`, `mentoring`, each 1–5 |
| `squad_seed` | whole number used for the last generated squad |
| `players` | 18–35 senior players, using the same fields as seeded players |

### Squad rules

- 18 to 35 players, with at least **2 goalkeepers**.
- Shirt numbers are unique and run 1–99. Player ids are unique.
- Every role is one of the standard roles (GK, RB, RCB, CB, LCB, LB, RDM, LDM,
  RW, CAM, LW, ST). Ages are 16–42, heights 160–210 cm, and nationality must be
  a known nationality.
- **Sub-stats come first.** The six face bars, the keeper stats and the overall
  are always worked out from the 34 sub-stats with the same formula as seeded
  players ([Player attributes](player-attributes)). If a hand-made file gives a
  role and overall but no sub-stats, the game builds sub-stats that land on that
  overall.
- Every error names the field, for example `players[3].age: must be 16 to 42`.

### Edit fingerprint

Each club has a fingerprint: a SHA-256 of its contents written with sorted keys.
Changing spacing or key order does not change it; changing any value does.
Saves use it to notice when a club file was edited after the save started.

## Stature

Stature gives sensible defaults so a club can be finished quickly. Every default
can be changed.

| Stature | Stadium | Suggested squad strength | Academy (facilities / coaching / mentoring) | Revenue scale |
|---------|--------:|-------------------------:|----------------------------------------------|--------------:|
| Minnow | 6,000 | 62 | 1 / 1 / 1 | 0.65× |
| Modest | 15,000 | 68 | 2 / 2 / 2 | 0.85× |
| Established | 28,000 | 74 | 3 / 3 / 3 | 1.00× |
| Contender | 45,000 | 80 | 4 / 4 / 4 | 1.15× |
| Giant | 65,000 | 85 | 5 / 5 / 5 | 1.35× |

The table is data (`data/custom_club_statures.json`).

### Finances

Starting finances use the same formulas as seeded clubs ([Finances](finances)),
worked out for the league the club is placed in:

1. Revenue base = the league's normal revenue for the club's stadium size ×
   the stature's revenue scale.
2. Wage budget = revenue base × the league's wage share.
3. Opening cash = the normal opening cash for that revenue and league size.
4. Reputation = the normal starting reputation for that revenue and league size.

Any finance override that is filled in replaces its figure exactly, after the
sums above. Before a club is placed, the editor previews these figures against
the Premier League (20 clubs) and says so. From the first rollover onward, the
club's finances move by the normal season rules.

### Academy

Stature fills in the three academy grades; any grade the player sets wins.
Those grades drive the club's first youth intake and development like any other
club ([Youth intake](youth-intake)).

## Squad generator

The generator builds a full squad from four inputs: strength (45–92), nation,
formation and seed. The same inputs always give the same squad, and it takes
well under 100 ms.

- **24 players:** 3 goalkeepers, 8 defenders, 8 midfielders and 5 attackers.
  This meets the squad-need minimums and covers every starting position of the
  formation, with backups.
- **Nationality:** about 70% share the club's nation, using its youth name pool
  (or the default pool). The rest come from other nations' pools.
- **Ages** run 18–34: 11 starters, mostly in their prime with a few veterans;
  9 bench players aged 21–34; 4 youngsters aged 18–21 with extra potential.
- **Overall:** starters strength −2 to +4, bench −8 to −1, youngsters −12 to −4,
  always within 40–94. Sub-stats are built to land on each target overall.
- Every generated squad passes the file rules above.

## Manager presets

Steady Hand uses the default manager profile. The other presets are High Press,
Possession Control, Low Block, Wing Overloads and Set-Piece Specialist. Each one
sets mentality, levers, trait, the five personality values and a matching set of
style values. Every field can still be edited.

## Invariants

[C-SETUP-06](League-setup-constraints) covers valid club files and
[C-SETUP-07](League-setup-constraints) covers stature defaults and overrides.

## For agents

- Code: `CustomClubSchema`, `CustomClubPlayers`, `CustomClubStore`
  (`scripts/data/`); `CustomClubStature`, `CustomClubSquad`, `CustomClubPresets`,
  `CustomClubDefaults` (`scripts/sim/custom_clubs/`).
- Example file: `data/custom_club_example.json`.
- Issues: #2267 (container), #2268, #2269, #2270, #2271.
