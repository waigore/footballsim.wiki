# Friendlies (pre-season)

Every league-season save opens with a **pre-season window** of friendlies and
friendly cups on the shared calendar before the first competitive matchweek.
The window is one save-wide block shared by every active league; it is not one
window per nation. The player is god-like: v1 offers **view and Watch** only, with
no arrange, cancel, or amateur warm-up.

The mechanics below match the registry in
[Friendlies constraints](Friendlies-constraints) and the accepted
[DR-20261215-07](dr-20261215-07).

## The window and the clock

- **Opens on the first friendly date.** The season clock starts on the earliest
  friendly fixture, not on matchweek one. If an existing cup tie already falls
  before the default two-week block, the window reaches back to include it so no
  unplayed fixture sits before the clock.
- **Before matchweek one.** Every friendly is scheduled strictly before the
  earliest active league's opening matchday for both clubs.
- **Supercups install first.** Domestic supercups keep their reserved dates.
  Friendly minting yields to supercup dates and to matchweek one, never the other
  way round; no club is double-booked on a date.
- **Tie count.** Each active-floor club gets **3–5 ties, targeting 4**. Friendly
  cup games count toward that band; one-off friendlies fill the rest.
- **Existing saves.** A save already past matchweek one keeps an empty pre-season;
  new and rolled seasons mint the window again for their own calendar.
- **Seedable.** Pairings, venues and which hosted style a nation plays are
  deterministic from the save seed and season index.

## One-off friendlies

One-off friendlies are minted at **neutral venues** (a venue from the shipped
neutral ground pool) and prefer **cross-nation** opponents. The pairing fallback
chain is:

1. Cross-nation when a legal opponent exists.
2. Else cross-league within the same nation.
3. Else same league.

A single-nation save's chain ends at same-league. One-off friendlies are ordinary
fixtures on `league_fixture` with competition kind `friendly` and a venue field.

## Friendly cups

Every season installs:

- **At least one hosted cup per active top-flight nation.** The host is that
  nation's top-flight champion (or the agreed number-one seed in season one), its
  stadium hosts, and guests prefer other nations. The hosted style is fixed per
  nation per save seed: either the Audi-style knockout or the classic
  Emirates-style mini-table.
- **Exactly three tour cups**, one of each borrowed format below.

| Cup | Borrowed shape | Rules |
|-----|----------------|-------|
| Audi Cup (and Audi-style hosted cup) | Hosted knockout | 4 clubs at the host stadium. Day one: two semi-finals. Day two: third-place play-off and final. 90 minutes, then penalties; no extra time. |
| Emirates Cup (and Emirates-style hosted cup) | Hosted mini-table | 4 clubs at the host stadium, each playing two games over two days. Scoring: 3 points win, 1 draw, plus 1 point per goal. Tiebreak on goal difference, then goals scored. |
| International Champions Cup | Tour table | 8 clubs (6–8 allowed) at multiple neutral venues, each playing three games. Draws after 90 minutes go to penalties. Scoring: 3 win, 2 penalties win, 1 penalties loss, 0 loss. Simplified points/GD/GF tiebreak. |

Friendly cups are **exhibition** only: no podium honours and no prize money. They
reuse the cup knockout store and neutral-venue machinery, but remain competition
kind `friendly`, not domestic cups.

## What does and does not carry

| Outcome | Pre-season behaviour |
|---------|----------------------|
| League table | Untouched — no points or table rows |
| Cup-tied appearances | Never recorded |
| Season player-stats ledger | Never written |
| Soft form guide | None for v1 |
| Stamina / condition | Drains as in any match — friendly minutes are match fitness |
| Injuries | May carry into the competitive season; injury rows stay body-scoped |
| Yellow cards | No accumulation and no discipline rows |
| Red cards | Fully wiped: no suspension row and no ban into the season |
| Suspensions | Not served during friendlies |
| Availability | Same fit-only rule for body-wide injuries: an injured player is never fielded as a fallback; 7–10 fit bodies kick off short with an empty bench, and fewer than seven forfeits 0–3 or voids 0–0. Competitive suspensions remain unserved and non-blocking ([DR-20261217-01](dr-20261217-01)) |
| Finish result | Saved on the fixture for reports and highlights |

## Friendly Tournament Hub

Every pre-season friendly tournament has its own read-only hub. A tournament
competition heading on Today's Fixtures, Daily Results or a Calendar day opens
it; one-off `FRIENDLY` headings stay plain and do nothing. The hub names the
tournament, its format and club count, the host club and venue when one applies,
and paints a gold winner banner once every tie is settled.

- **Knockout cups** (Audi Cup and knockout hosted nation cups) show semi-finals,
  final and third-place ties with scores and penalty shoot-out outcomes from the
  saved tie records.
- **Table cups** (Emirates Cup, International Champions Cup and table hosted
  nation cups) show live standings, a scoring note (+1 point per goal for the
  Emirates format; 3/2/1 shoot-out points for the ICC format) and fixtures and
  results grouped by round.
- A played tie or fixture opens its match report; a club name opens its club
  page. `BACK` returns to the previous screen, selected day and scroll. Touch
  rows meet the 44-unit tap floor, and a narrow phone scrolls long standings or
  fixture lists sideways.

Active tournaments also appear in a separate `PRE-SEASON` section on the Cups
screen, below the domestic cup cards. Each card carries the tournament name, its
stage or winner, next date and club count, and opens the Friendly Tournament Hub.
Domestic cup cards and counters are unchanged.

## Watch, Continue and the calendar

- **Competition headings** on Today's Fixtures, Daily Results and a Calendar day
  open the in-season hub for that competition: a league table with that league's
  tab selected, the domestic cup hub, the UEFA/CONMEBOL/AFC stage hub, or the
  Friendly Tournament Hub. Clickable headings carry a trailing `›`, a desktop
  hover highlight and a touch-sized hit row; one-off `FRIENDLY` headings stay
  plain. `BACK` restores the previous screen, filters, selected day and scroll.
- **Continue** settles friendly weeks like cup midweeks on the shared clock.
- **Watch and Teams of Interest** follow the same rules as league and cup ties:
  a followed club's unplayed friendlies default to Watch, and any friendly can be
  watched or auto-settled. Billing shows `FRIENDLY` or the cup name and its round,
  never a league matchday or `GW` label.
- **Calendar** cells and day lists show `FRIENDLY` or the cup name, and the
  filter strip carries a `FRIENDLY` chip.
- **Advance to date** may not skip the pre-season window when a Teams of Interest
  club is involved in a friendly: the run stops on that friendly date. Otherwise
  skipping across the window is allowed like any other day; watched games on the
  way are force-Auto as usual except this ToI pre-season stop.

## For agents

- Rules: this page; [Season](season); [Domestic cups and supercups](domestic-cups).
- Constraints: [Friendlies constraints](Friendlies-constraints), domain
  `friendlies`, family `FRIEND`, `C-FRIEND-01..08`.
- Code: `scripts/sim/league/friendlies*.gd`, `friendly_*.gd`,
  `scripts/sim/league/friendlies_constraints.gd`,
  `scripts/sim/league/friendlies_constraint_scopes.gd`.
- Save schema: competition kind `friendly`, `league_fixture.venue`, season meta
  `friendly_season`, `friendly_window_end`.
