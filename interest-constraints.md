# Interest constraints

The follow promise's named invariants live in `data/interest_constraints.json`;
the prose mirror is `data/interest_constraints.md`.

One shortlist covers every competition. A followed club's unplayed league, cup,
supercup and UEFA fixtures are forced to **Watch**, and every mid-season fixture
install re-syncs interest in the same step, so a new cup or UEFA night lands on
Watch before Continue can auto-sim it. `ADVANCE TO DATE` is the one exception: it force-Autos every game on the way, held ones included, and keeps each unplayed fixture's Watch flag and the shortlist unchanged.

| ID | Meaning | Tiers |
|----|---------|-------|
| C-INT-01 | One interest shortlist covers every competition. | A |
| C-INT-02 | Every unplayed fixture that involves a followed club is Watch. | A, B, C |
| C-INT-03 | After any mid-season pending-fixture install, interest has re-synced before Continue can auto-sim. | A, B |
| C-INT-04 | Auto advance is stored as on or off; every followed club carries alert settings and no unfollowed club does. | A, B |
| C-INT-05 | An active Auto advance run never passes an unplayed followed or watched fixture, or an unviewed followed event, before the clock. | A, B |
| C-INT-06 | Every interest event carries a valid viewed mark and names a kind and club, so viewed events never re-stop Auto advance. | A, B |
| C-INT-07 | A cooperative STOP lands on a clean day: no fixture before the clock is unplayed. | A, B |
| C-INT-08 | A complete season leaves no fixture unplayed, so Auto advance can only stop on the Podium. | A, B |

The rule is [DR-20261130-01](dr-20261130-01); the mechanics are
[Season §Teams of Interest](season).

## Checker

```bash
python tools/check_interest_constraints.py --check --print-summary
python tools/check_interest_constraints.py --plants --print-summary
python tools/check_interest_constraints.py --oracle scripts/sim/league/interest_constraints.gd
python tools/check_interest_constraints.py --alloy tools/formal/interest/model.als
```

Tier A is `InterestConstraints.scan("interest")`, also registered on the rollover
commit. `LeagueInterest.resync()` runs inside every fixture install and on mark,
boot and rollover. Tier B is the fuzz tail of `tests/test_interest_constraints.gd` (including
the Auto advance clean-day and STOP cases); tier C is `tools/formal/interest/`
and still proves C-INT-02.

Do not carry IDs in `.gd` comments; the registry is the machine view.
