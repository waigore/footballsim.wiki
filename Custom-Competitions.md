# Custom competitions

Players can design their own leagues, cups and supercups. Each one lives in its
own file in the player's profile, separate from league saves, so it can be used
in many saves, copied, and edited by hand. A custom league can stand on its own,
sit under the bottom tier of a real pyramid (or under another custom league), or
replace a real tier. Decision: [DR-20261224-01](dr-20261224-01). Custom clubs
used as participants are described in [Custom clubs](custom-clubs).

This page covers the file format, validation, templates and storage (issue
#2415). Using custom competitions in a new save follows in the later sub-issues
of #2414.

## Where competitions are stored

- One file per competition: `user://custom_competitions/<competition id>.json`.
  The id is a random lowercase UUID v4 that never changes and must match the
  file name.
- Saving is atomic, exactly like custom clubs: a hidden temp file in the same
  folder is written, then renamed over the real file.
- Keys the game does not know are kept.
- A broken file never hides good ones. The list shows valid competitions and,
  separately, each unreadable or invalid file with its name and the exact
  problem; an unreadable file can be deleted from that list.
- Files are checked together, so a custom league whose saved parent league is
  deleted shows up as invalid until the parent returns or the link changes.
- **Duplicate** copies a competition with a new id and "(copy)" added to the
  name. Clubs written inside the file (inline clubs) get new club and player ids
  too, and any entry list naming them is updated to match.
- **Fingerprint:** a SHA-256 hash of the file's contents with keys sorted and
  whole numbers written without decimals, so re-indenting a file does not change
  it but any real edit does.

## File format (version 1)

| Field | Rule |
|-------|------|
| `format` | always `footballsim.custom_competition` |
| `version` | `1`. A higher version, or another `format`, is refused with a clear message |
| `id` | lowercase UUID v4 matching the file name |
| `kind` | `league`, `cup` or `supercup` |
| `identity` | `name`, `short`, `country` (all required), `code` (2–5 capital letters or digits), `accent` (hex colour such as `#2a6f97`), `region` (a region id; it must be the country's own region when the country is a known one) |
| `link` | `mode` plus `parent` or `replaces`; see below |
| `rules` | the same rule keys the game's own competitions use, so a template copies a real competition's rules as they are |
| `entrant_sources` | cups and supercups: where each round's entrants come from |
| `participants` | the clubs that belong to the competition |

### Link modes

| Mode | Meaning |
|------|---------|
| `standalone` | not part of any pyramid. Cups and supercups are always standalone |
| `attach_below` | a league that sits under `parent`: either the bottom tier of a real pyramid in the same country, or another saved custom league (`custom:<id>`). A chain of custom leagues must never loop back on itself |
| `replace_tier` | a league that takes the place of the real tier named in `replaces`, in the same country |

**Pyramid edges.** A league with no league above it must have 0
`promotion_places` and 0 `promotion_playoff_places`. A league with no league
below it must have 0 `relegation_places`, `relegation_playoff_places` and
`playout_places`. A league has a league below it when it replaces a tier that is
not the bottom tier, or when another saved custom league names it as its parent.
Continental places (`ucl_places`, `uel_places`, `uecl_places`,
`europe_playoff_places`) are only allowed when the league replaces a real tier.

**Mismatches only warn.** If a league promotes a different number of clubs than
the league above relegates, the file is still valid; the game warns, and each
season uses the smaller of the two numbers.

### League rules

| Rule | Bounds |
|------|--------|
| `clubs` | 2–40 per group |
| `groups` | 1–8; the league then needs `clubs` × `groups` participants |
| `zones` | 0, or 2–4 zones of `zone_size` clubs that add up to `clubs` |
| `matchdays` | 1–80, covering 1 to 4 full round-robins (unless zones or `fill_to_matchdays` set the schedule); with a split, `split_after` is checked instead |
| `win_points` / `draw_points` | 1–5 / 0 up to the win points |
| place counts | each 0 up to `clubs`; places going up plus places going down must fit in the league |
| `split_after` | 1 to one less than `matchdays`, with 2 or 3 `split_bands` adding up to `clubs`, or a `split_size` that divides `clubs` |
| `finals` | `qualifiers` 2 up to `clubs` |
| `tiebreak_order` | starts with `points`; each tiebreaker known and used once |
| `period_rounds` | back-to-back spans such as `1-9,10-19` ending on the last matchday |
| `playoff_format`, `cycle` | empty, or one the game already uses |
| season | real `season_start` and `season_end` dates at most 366 days apart; a `winter_break` inside the season; the matchdays must fit with at least 3 days between them, and `midweek_matchdays` cannot exceed `matchdays` |
| `bench` | `named` 0–15, `changes` 0–6, `stoppages` 0–6 |

### Cup and supercup rules

- 1–12 `rounds`, each with a unique `id`, a `name`, `legs` 1 or 2, a real `date`
  inside the season and not before the previous round, an optional
  `second_leg` on or after the first leg, and an optional `host` (`draw`,
  `lower`, `lower_two`, `higher`, `champion`, `neutral`).
- An optional first-round group stage (`id` `GS`, `legs` 0) with 1–16 groups of
  3–6 clubs, and at most one fewer than the group size advancing.
- **Round arithmetic:** the clubs still alive plus the clubs entering a round
  must pair off exactly (and match `ties` when given), and the last round must
  be a single final.
- A supercup is either a 2-club final or a 4-club mini-tournament (semi-finals
  and a final).
- Custom cups earn no continental places in version 1 (`europe` must be empty).

### Entrant sources

Each source names the `round` it feeds. The clubs from all sources for a round
must equal that round's `entrants` count, and no league, club, stub nation or
cup winner may be entered twice.

| Kind | Fields | Clubs supplied |
|------|--------|----------------|
| `all_of_league` | `competitions` (leagues, real or `custom:<id>`) | every club in each league |
| `top_n_of_league` | `competition`, `n` | the top `n` of the league |
| `tier_range` | `country`, `from`, `to` (tiers, top = 1) | every club in those tiers |
| `explicit_clubs` | `clubs` (real club ids or participant ids) | exactly those clubs |
| `cup_winner` | `competition` (another cup), `fallback` {`competition`, `rank`} | 1: the cup winner; in Season 1, before the cup has a winner, the club finishing `rank` in the fallback league |
| `stub_pool` | `nation` (3-letter code), `count` | that many of the nation's stub clubs |

### Participants

| Kind | Fields |
|------|--------|
| `custom_club` | `custom_club_id`: a saved custom club |
| `existing_club` | `club_id`: a real club; optional `claim` |
| `inline_club` | `club`: a whole custom club written inside the file, checked with the custom club rules |

- Each club appears once. Player ids must be unique across inline clubs.
- A league lists exactly its number of clubs. A cup or supercup participant must
  be entered by an `explicit_clubs` source.
- `claim: true` moves a real club out of its own league for the save. Only an
  `attach_below` or `replace_tier` league may claim, and never a club whose
  league stays active in the same pyramid. A standalone league includes real
  clubs without claiming them; the game warns that their fixtures may pile up.

## Templates and defaults

- Any real league, cup or supercup can be copied into a valid standalone draft.
  Its rules are copied as they are; pyramid-edge and continental counts are set
  to 0, and continental keys are dropped from cups. A league takes the real
  league's clubs as participants. A cup fills its rounds from the country's
  pyramid (the later the round, the higher the tier), then the nation's stub
  clubs, then generated clubs if still short. A supercup takes the cup winner
  (falling back to a league place in Season 1) and the top of the first tier.
- Blank drafts exist for each kind, filled with generated clubs.
- Generated clubs come from a stature, a seed and a nation, and use the custom
  club squad generator. The same inputs always give the same club and ids.

## Constraint

[League setup constraints](League-setup-constraints) `C-SETUP-11` checks every
custom competition file against these rules, including the pyramid edges and
unique ids across files.
