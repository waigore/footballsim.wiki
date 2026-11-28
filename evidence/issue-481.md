# Evidence — issue #481

- Issue: https://github.com/waigore/footballsim/issues/481
- PR: https://github.com/waigore/footballsim/pull/509 (code + this wiki)
- Platforms exercised: desktop 1600x900 and phone pose 913x411 (touch layout), both
  captured in-engine by `tools/uefa_season_shots.gd`
- Wiki SoT: [UEFA club competitions](uefa) · [Registration and associations](registration) · [Multi-season](multi-season)
- Design Record: [DR-20261128-35](dr-20261128-35)

## Expected

A save that rolls on keeps the 2026/27 access-list **shape** and replaces the
membership: England, Spain, Germany and Italy fill their places from the finished
season's league table and cup winners; every other association keeps the same
stub clubs in the same slots; an association whose league is not active carries
its entrants over, labelled; a cup that did not run (or a winner already placed
higher) passes the place down the league table, named. The league-phase draw
reads each entrant's stored frozen band, with an association-median fallback and
pot three when a club has no peers.

Still open on this issue: the UEFA squad list's behavior against a god **force**
(item 4 of the acceptance), which needs the registration and deal engines of
#448 and #444. The wiki rules for that list are written here; the code is those
issues'.

## Proof

### Seed: frozen shape, slot sources and pot bands

```text
$ python3 tools/pl_snapshot.py uefa
UCL: 81 entrants {'Q1': 28, 'Q2CH': 10, 'Q2LP': 4, 'Q3LP': 6, 'POCH': 4, 'LP': 29}
UEL: 45 entrants {'Q1': 12, 'Q2': 12, 'Q3MP': 3, 'PO': 5, 'LP': 13}
UECL: 111 entrants {'Q1': 52, 'Q2MP': 54, 'POMP': 5}

$ python3 tools/pl_snapshot.py build && python3 tools/pl_snapshot.py verify
seed data/pl_seed.sqlite: 22 competitions, 564 clubs, 11685 players, db_version 17
verify: OK
```

Each continental competition's `rules` now carries `shape` (association → round →
count), `access` (the four shipped associations' ordered `place` / `cup` slots),
`leagues` (the top division each association enters from) and `pot_bands` (one
band per continental entrant). The seed refuses to build when the entry list and
the access list disagree on a count.

### Season two after NEW SEASON, with cups on

Rollover of a finished 2026/27 save (cups on, only `PL` active) with a synthetic
FA Cup final and League Cup final pinned first — the FA Cup winner finished 12th,
the League Cup winner 2nd:

```text
UCL  card: 5 FROM PLACES · 13 CARRIED OVER
UEL  card: 2 FROM PLACES · 1 CUP WINNER · 6 CARRIED OVER
UECL card: 1 FROM PLACES · 3 CARRIED OVER
hub note:  CARRIED OVER · ESP · GER · ITA
```

- England's five UCL places are the finished table's top five.
- The FA Cup winner takes the UEL cup slot; the two remaining UEL places are
  places six and seven.
- The League Cup winner already had a UCL place, so the UECL slot passed down to
  place eight — that is the one "FROM PLACES" on the Conference card.
- Spain, Germany and Italy have no active league in this save, so their entrants
  are carried over in the same slots and labelled.
- Every stub association kept the same club ids in the same slots (asserted).

### Screenshots

Europe hub — each card says where its entrants came from, and the carried-over
associations are named under the cards:

![Europe hub](images/issue481-europe-hub.png)

ENTRANTS tab — every entrant named with its association, its place (`PL 1ST` …
`PL 5TH`, `FA CUP WINNER`, `CARRIED OVER`, `STUB SLOT`) and its pot:

![Entrants](images/issue481-entrants.png)

Phone pose, 913x411 touch layout:

![Phone hub](images/issue481-hub-phone.png)

![Phone entrants](images/issue481-entrants-phone.png)

### Tests

```text
$ gd-tools test tests/test_league_europe.gd tests/test_league_europe_ui.gd \
    tests/test_season_rollover.gd tests/test_uefa_seed.gd tests/test_uefa_season.gd
42 passed, 0 failed
```

- `test_season_two_fills_the_places_and_keeps_every_other_slot` — top five to UCL,
  places six to eight to UEL, place nine to UECL when the cup did not run, the
  frozen shape unchanged after the rollover, the inactive association's entrants
  carried over and labelled, and a stub association's ids still in place.
- `test_a_cup_winner_takes_its_slot_and_a_taken_one_passes_down` — the FA Cup
  winner enters the UEL, the League Cup winner already in Europe passes its
  place down, and the reading and hub summary name both.
- `test_an_unbanded_club_takes_its_association_median_or_pot_three` — a new
  entrant inherits its association's median band, the band sticks in the save,
  and a club with no peers takes pot three.
- `test_a_complete_bracket_keeps_its_table_and_names_three_winners` — the four
  league-phase pots are filled in stored-band order, not by squad strength.
- `test_the_hub_and_draw_lay_out_on_desktop_and_phone` — the ENTRANTS tab lays
  out on desktop and phone with every row named by its source and none off-screen,
  and the hub card says where its entrants came from.

## Acceptance item 4 — the UEFA list on a real club's squad

The fourth acceptance item ("Real club SQUAD shows a UEFA list that blocks an
over-quota force the same way a domestic list does") needed the registration list
engine, which is **#448's** code, so it landed there rather than here. The list
now exists: `SquadList`, DR-20261128-38, merged in
https://github.com/waigore/footballsim/pull/543.

![A real club's Champions League list at 25 of 25](images/issue448-uefa-list.png)

![A forced signing past the cap reads ineligible](images/issue448-ineligible.png)

- `test_force_never_skips_the_list` — a full list refuses an ordinary deal with
  `list_refused`; a god **force** signs the player anyway, his UEFA row reads
  `ineligible`, and `StrongestXI.pick` passes over him.
- `test_the_club_page_shows_the_uefa_list` — the club page publishes the list
  with its slots, trained count and every player's state.
- Desktop 1600×900 and phone 914×411 both captured; proof and logs on
  [evidence/issue-448](issue-448).

