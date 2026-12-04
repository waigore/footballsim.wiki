# Evidence — #1020 Europe ranking, coefficient readings, entrant sources

Issue: [#1020](https://github.com/waigore/footballsim/issues/1020). Parent:
[#1016](https://github.com/waigore/footballsim/issues/1016).

Most of the surface landed with [#1040](https://github.com/waigore/footballsim/pull/1040)
and [#1051](https://github.com/waigore/footballsim/pull/1051). This pass finishes
the two gaps a review left open: the vacancy-rebuilt champions path was
uncaptioned, and the UX follow-up page was unwritten.

- Code: [#1090](https://github.com/waigore/footballsim/pull/1090) (merged, squash `1058f539`)
- Wiki: `ux/europe.md` — rankings, coefficient readings, entrant sources,
  tiebreak caption

## Expected

The Europe hub shows the live association order and club coefficients, names
every entrant's source including EPS and title holders, orders the pots by the
live coefficient, and captions a title-holder vacancy that rebuilds the
champions path. Both access horizons (`N+1` active, `N+2` provisional) are
visible; Liechtenstein and Russia read as special cases; the Article 18
tiebreak is captioned.

## Proof

| Acceptance | Reading |
|------------|---------|
| Rankings and coefficient readings reachable on desktop and mobile | `RANKINGS` sheet beside the competitions; the club page carries `UEFA COEFFICIENT` (five-season, seeding value `max(club, 0.20 × association)`, association total) |
| Both access horizons visible | `PLACES N+1` and `PLACES N+2` columns, `N+2` marked provisional |
| EPS and title-holder sources named | entrant labels `EPS`, `UCL TITLE HOLDER`, `UEL TITLE HOLDER` beside league place, cup, cascade, carried and stub labels |
| Pot and table order match the sim | pots read `LeagueUefaPots.ranked` (seeding value, UCL title holder pot one); the league-phase caption names `PTS · GD · GF · AWAY GF · WINS · AWAY WINS · OPPONENTS · DISCIPLINE · COEFFICIENT` |
| Liechtenstein and Russia read as special cases | `CUP ONLY` and `NO ENTRY` |
| Vacancy-rebuilt paths are captioned | `TITLE HOLDER ALREADY QUALIFIED · PATH REBUILT` once at the head of the UCL entrants list, only when a holder qualified through another source |

| Check | Result |
|-------|--------|
| `test_league_europe_ui.gd` | passed — the caption renders once, above the first round group, at 1600x900 and 913x411, and the UEL list never borrows it |
| `test_league_europe_ui.gd` — the vacancy guard | a holder with a place source captions the path; a holder that took its own slot does not |
| `ux-vlm` | `league-europe` captured from CI at PR #1090 |

## Screenshots

![Europe hub at PR #1090](images/ux-pr1090-league-europe.png)

The Europe hub at the shipped seed; the competitions, the pending draw door and
tonight's UEFA fixtures read on one surface, with the `ENTRANTS` and `RANKINGS`
tabs one tap away.

## Notes

- The caption is derived from the live entry sources, so a rebuilt path is read
  from the list the player sees rather than a stored flag.
- Rules: [UEFA club competitions](uefa); [uefa-access constraints](uefa-access-constraints).
