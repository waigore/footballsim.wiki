# Custom competitions

Players can design their own leagues, cups and supercups. Each one lives in its
own file in the player's profile, separate from league saves, so it can be used
in many saves, copied, and edited by hand. A custom league can stand on its own,
sit under the bottom tier of a real pyramid (or under another custom league), or
replace a real tier. Decision: [DR-20261224-01](dr-20261224-01). Custom clubs
used as participants are described in [Custom clubs](custom-clubs).

This page covers the file format, validation, templates and storage (issue
#2415), how an installed competition runs inside a save (issue #2416), and how
saved competitions are chosen in New League and reported on Load League and the
Hub (issue #2420).

## Building a competition in the game

Main Menu → `CUSTOM COMPETITIONS` → `NEW` or `EDIT` opens a builder with seven
steps (issue #2419):

| Step | What it sets |
|------|--------------|
| 1 Basics | Name, short name, code, accent, kind, country, and an optional template |
| 2 Link | Standalone, attach below a bottom tier (real or custom) or replace a tier, with a live pyramid preview; cups pick their country and entrant leagues |
| 3 Format | League shape and calendar; cup group stage, rounds and entrant sources; supercup size (2 or 4) |
| 4 Carryover | What a league carries into the next season |
| 5 Pro/Rel | Places up and down, play-offs, and whether they match the neighbouring league |
| 6 Clubs | Saved custom clubs, existing clubs (claimed or not) and generated clubs |
| 7 Review | Summary, checklist and warnings |

- Cups and supercups skip Carryover and Pro/Rel, and a closed league skips Pro/Rel.
- A step with errors is marked on the step bar, and `SAVE COMPETITION` stays off until every error is fixed.
- **Saving:** `SAVE COMPETITION` in the top bar, and on Step 7 Review in the bottom-right footer in place of `NEXT STEP ›`, writes the file atomically, closes the builder and returns to **Custom Competitions** with the saved card refreshed and a green `✓ Saved "<Name>"` banner below the top bar (44-unit `×` dismiss; non-modal; clears on dismiss or any action or navigation). Review has no duplicate save row in the form ([DR-20261225-18](dr-20261225-18)).
- **Write failure:** the builder stays open with edits intact and shows `Could not save: <reason>` in red at the top of the form, scrolled to the top, mirrored in the preview status when visible; editing a field or switching step clears it.
- Pro/Rel counts that do not match the neighbouring league are allowed, but each season only the smaller count of clubs swaps.
- Leaving with unsaved changes asks first; an untouched draft returns to the list immediately.
- Wide screens show a live structure pane beside the form; phones show a one-line summary instead. The step rail, preview strip or pane, form sheet and footer doors keep 12 design units of clear space between bands, with the sheet aligned to the preview pane on wide screens and inside the outer margin on phones ([DR-20261225-02](dr-20261225-02)).
- Step 1's **Accent** field uses the same shared inline colour picker as the custom club editor: a 2D saturation/value square, a 44-unit hue grab bar, 16 quick swatches (8×2 wide, 4×4 under 440 units), live hex input and `DONE`, updating the live structure pane without closing it ([DR-20261225-13](dr-20261225-13)).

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
| `custom_club` | `custom_club_id`: a saved custom club; optional `finance_overrides` |
| `existing_club` | `club_id`: a real club; optional `claim`; never `finance_overrides` |
| `inline_club` | `club`: a whole custom club written inside the file, checked with the custom club rules; optional `finance_overrides` |

- Each club appears once. Player ids must be unique across inline clubs.
- A league lists exactly its number of clubs. A cup or supercup participant must
  be entered by an `explicit_clubs` source.
- `claim: true` moves a real club out of its own league for the save. Only an
  `attach_below` or `replace_tier` league may claim, and never a club whose
  league stays active in the same pyramid. A standalone league includes real
  clubs without claiming them; the game warns that their fixtures may pile up.
- Optional `finance_overrides` on `custom_club` and `inline_club` slots accept
  whole pounds 0–1,000,000,000,000 for `cash`, `revenue_base` and `wage_budget`,
  and 1–99 for `reputation`; blank fields use the competition's computed
  defaults. On Step 6 · Clubs, expanding such a slot shows those live defaults
  above the four override fields and `RESET FINANCES TO DEFAULTS`; a collapsed
  slot with an override reads `· custom finances`. Exporting an inline club
  writes a clean version 2 custom club file and keeps the slot's overrides
  ([DR-20261225-04](dr-20261225-04)).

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

## Choosing in New League

Saved competitions appear in the New League wizard on desktop and phone:

| Competition | Where it appears | What selecting it does |
|-------------|------------------|------------------------|
| Attached below a bottom tier | The country's floor selector, e.g. `SUNDAY PREMIER · 6 LEAGUES` | Cascades the country's full pyramid down into the custom league; chained custom leagues appear in the same chain |
| Replaces a tier | `CUSTOM COMPETITIONS`, labelled `REPLACE <tier> · <name>` | Toggles the league onto its target tier; a second replacement of the same tier is disabled with `TIER ALREADY REPLACED` |
| Standalone league, cup or supercup | `CUSTOM COMPETITIONS`, labelled `<name> · <kind>` | Toggles it into the save; cups and supercups also pull in the leagues their entrant sources require |

- Inline warnings are scoped by link kind: an attached or tier-replacing league
  that claims a club whose shipped league is still active warns
  `CLAIMS AN ACTIVE CLUB — <club>`; a standalone league sharing existing clubs
  warns `DUAL MEMBERSHIP — FIXTURES MAY PILE UP`.
- `PLACE CUSTOM CLUBS` offers custom league slots for swapping clubs, and hides
  any saved custom club already used as a competition participant with a
  `N CLUB(S) HIDDEN — ALREADY IN A CUSTOM COMPETITION` note. A custom club is
  used at most once per save.
- After `CREATE SEASON`, selected competitions appear across the Hub, Standings,
  Fixtures, Calendar, Search and Encyclopedia like shipped ones.
- `LOAD LEAGUE` blocks opening a save whose referenced competition file is
  missing or invalid with a red banner naming the competition and file path.
- Editing a referenced competition file after the save started opens the save
  normally and shows a dismissible Hub drift notice; the save keeps its own
  installed copy. `DISMISS` clears both custom club and custom competition
  notices.

## In a save

Once a save installs a custom competition, the season reads everything from its
`rules`; no game code names it. Shipped competitions behave exactly as before
([DR-20261224-02](dr-20261224-02)).

| Area | Rule |
|------|------|
| Pyramid | The pyramid is the shipped chains plus each installed league's `link`. `standalone` opens a chain of its own; `attach_below` hangs under the parent's bottom tier (custom leagues can chain under each other); `replace_tier` takes the real tier's slot. Tier, promotion and relegation reads and `tier_range` cup sources all use this registry |
| Direct swaps | Two adjacent tiers swap clubs directly when the lower tier has no `playoff_format` (or `argentina_apn`) and the upper tier has no `relegation_playoff_places`; otherwise the play-off ladder or relegation tie settles them |
| Splits | A league with `split_after` first plays only the pre-split rounds. When they are complete, its table locks into `split_bands` (or equal `split_size` bands; half the league by default). Each band plays a round-robin inside itself, twice when the remaining matchdays leave room for home and away, once otherwise. `split_points: "halved"` starts each band on regular-season points halved, rounded up. The final order stays band-locked |
| Promedio | With `promedio_years` above 0, relegation takes the bottom of the annual table, then the bottom of the promedio (average points over the window, including any `promedio_prior` history), then fills up from the annual floor to `relegation_places` (at least 2) |
| Zones and halves | `zones` of 2 or more, with each club's zone in the save, plays a zoned schedule with interzonal rounds; `annual_matchdays` plays two halves instead |
| Cups | A cup with `entrant_sources` is active when cups are on, its country is not switched off, and any league a source names is active (a cup naming no league is always active). Its pool is rebuilt each season from the sources, round by round, and no club is entered twice: a `cup_winner` slot passes to the fallback league's next club when the winner or the ranked club is already in |

### Installing a competition in a new save

Selected competitions install during season creation, before custom-club
placement and the market, contract, finance and job seeding. Each gets an
internal `custom:<uuid>` competition id so user codes can never collide with
shipped ones; season screens show the user's code and name.

| Case | Rule |
|------|------|
| Participants | Saved custom clubs are read from the profile store, existing in-game clubs keep or claim their membership, and inline generated clubs are created with their squad, manager, academy, colours and finances computed for the competition's stature and scale; a `custom_club` or `inline_club` slot's own `finance_overrides` are applied verbatim last |
| Claims | An `attach_below` or `replace_tier` club with `claim: true` moves into the custom league; a claim is refused when the club's shipped league is still active in the save. A standalone league (or a club without `claim`) keeps its shipped membership and also plays the custom league, with a schedule-congestion warning |
| Tier replacement | A `replace_tier` league takes the shipped tier's active slot. Its clubs not retained as participants are excised from the active world while archives survive, seeded feeder links to them are dropped, and cup entrant slots are refilled from each cup's sources (the replacement league's order before stubs) |
| Count coupling | On a boundary between a custom league and its neighbour, the lower tier's `promotion_places` and the upper tier's `relegation_places` are both clamped to the smaller value; the applied pair is reported in the wizard review and New League warning |
| Use once | A saved custom club used as a competition participant cannot also be placed into a league slot with Place Custom Clubs, and vice versa |

### Load checks

Save metadata (`custom_competitions`) records each installed competition's
id, internal id, name, code, kind, version, club list and SHA-256 fingerprint;
referenced saved custom clubs are recorded too.

- A clean reload opens the save unchanged.
- Editing a referenced competition file raises a dismissible drift notice; the
  save keeps its own installed copy.
- Deleting or corrupting a referenced competition file blocks opening the save
  with an error naming the competition and file path; the save is not changed.
- The save catalog lists the saves referencing a competition so deleting a file
  can warn which saves it affects.

## Constraints

[League setup constraints](League-setup-constraints) `C-SETUP-11` checks every
custom competition file against these rules, including the pyramid edges and
unique ids across files; `C-SETUP-13` proves the installed dynamic pyramid,
claims and club-count conservation, and `C-SETUP-14` proves the load check
(clean, drift notice, named block, no mutation). In a save, [Season geometry
constraints](Season-geometry-constraints) prove the pyramid registry
(`C-GEOM-24`), rule-driven splits (`C-GEOM-25`) and sourced cup pools
(`C-GEOM-26`).
