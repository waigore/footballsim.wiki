# Evidence — issue #2255

- Issue: https://github.com/waigore/footballsim/issues/2255
- PRs: https://github.com/waigore/footballsim/pull/2297 (simulation + UI); UI reviewed in https://github.com/waigore/footballsim/pull/2299 (merged into the #2297 branch)
- Design Record: [DR-20261222-06](dr-20261222-06)
- Platform(s) exercised: Desktop (macOS, headless Godot 4.7.2)

## Expected
Clubs can be joined by multi-club, affiliation or scouting-pact links. Each new save seeds the real networks. Affiliations post one balanced retainer per pair per season, and first-option parents match the lead in wars for their feeders' players. Link ceilings lift the pair loan cap under the global caps, friendlies prefer linked opponents, and god can forge, edit or end any link from the Club Page NETWORK section and the Market hub PIPELINES section.

## Proof
### Screenshots (desktop 1600×900, live season seed 2255)
These are real captures from a fresh five-league season (PL, LL, LP1, BSA, APD), with links seeded at creation.

| Surface | Image |
|---------|-------|
| Girona Club Page NETWORK: SISTER of Manchester City (multi-club), FIRST OPTION / LOANS / END doors, PICK AS PARENT | ![](images/issue-2255-girona.png) |
| Benfica NETWORK: FEEDER affiliations to River Plate and Flamengo (£900K/yr, sell-on 20%, first option on, loans 3) | ![](images/issue-2255-benfica.png) |
| Benfica picked as parent; Santos shows AFFILIATE TO SLB / PACT WITH SLB / SISTER OF SLB / CANCEL | ![](images/issue-2255-forge_doors.png) |
| After AFFILIATE TO SLB: Santos lists Benfica as PARENT (god link, £1.2M/yr default retainer) | ![](images/issue-2255-forged.png) |
| Market hub PIPELINES lane: City Football Group (7 clubs), Red Bull hubbed on Leipzig, Brighton, Benfica…, paged | ![](images/issue-2255-transfers_pipelines.png) |
| Arsenal opens a war for Flamengo's Alex Sandro; Benfica's first option matches £30.0M: the bid carries FIRST OPTION and the timeline shows FIRST OPTION · Benfica | ![](images/issue-2255-war_first_option.png) |

### Logs
```text
gd-tools test tests/test_club_links.gd tests/test_feeder_network_constraints.gd
[OK] 12 tests passed (seed once, forge refusals incl. loop and duplicate,
edit/end, link pair cap, retainer once and balanced, renewal, first option
match and rank, friendly bias, every plant caught and control missed,
registry 3/3, seeded god-action fuzz green)

python3 tools/constraints/check.py --all --check
37 registries, 388 facts, 0 pending

python3 tools/constraints/check.py --domain feeder-network --check --print-summary
3 predicates, 3 with tiers, 0 deferred
python3 tools/constraints/check.py --domain feeder-network --plants --print-summary
8 plants, 1 controls, 4 alloy maps
python3 tools/formal/alloy_check.py --model tools/formal/feeder_network/model.als --broken-from data/feeder_network_plants.json
alloy: model.als clean and satisfiable; 4 broken variant(s) caught

godot --headless --path . --script res://tools/e2e/e2e_smoke.gd
SMOKE OK ENG-MUN1 0-1 ENG-MCI1 seed=1000
godot --headless --path . --script res://tools/e2e/all_leagues.gd
SMOKE2 OK leagues=39 days=21

gd-tools test (UI) tests/test_club_links.gd tests/test_club_network_ui.gd
[OK] 14 tests passed (club page section + doors, forge/toggle/cycle/end door
flow, refused forge notice, networks/corridors/pipeline flow, pipelines lane
desktop + phone, FIRST OPTION bid note, timeline and news copy)
impacted suites for the UI diff: 545/545 passed
```

## Notes
- Wiki pages updated: `dr-20261222-06.md`, `feeder-structures.md` (new), `feeder-network-constraints.md` (new), `transfers.md` (First option, loan caps), `finances.md` (affiliation kind and retainers), `Market-constraints.md`, `Constraints-registry.md`, `simulation-rules.md`, `design-records.md`, `design-changelog.md`, `Evidence.md`.
- Formal verification: `C-FEED-01`, `C-FEED-02` (cites `C-MONEY-04`) and `C-FEED-04`, with a Tier A oracle after rollover, a Tier B seeded fuzz, and Tier C Alloy for 01 and 02 in the tier-2 matrix.
