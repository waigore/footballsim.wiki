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
boot and rollover. Tier B is `tests/test_interest_fuzz.gd`; tier C is
`tools/formal/interest/`.

Do not carry IDs in `.gd` comments; the registry is the machine view.
