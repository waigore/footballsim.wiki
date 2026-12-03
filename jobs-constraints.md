# Jobs constraints

The managerial job market's named invariants. The machine view is
`data/jobs_constraints.json`; this page is mirrored in the repo at
`data/jobs_constraints.md`, so both move together.

## Shape

```json
{"version": 1,
 "predicates": [
   {"id": "C-JOB-01", "text": "…", "tiers": ["A", "B"], "scope": "seated", "owner": "jobs"}
 ]}
```

## Predicates

| ID | Meaning | Tiers |
|----|---------|-------|
| C-JOB-01 | Every active club has exactly one seat state: seated with one permanent manager, or vacant with one active caretaker. | A, B |
| C-JOB-02 | No manager holds more than one live contract and no manager is seated at more than one club. | A, B |
| C-JOB-03 | Appointing a permanent manager clears the caretaker and closes that club's search. | A, B |
| C-JOB-04 | A retired manager is never employed, seated or shortlisted. | A, B |
| C-JOB-05 | Persona, levers and the preferred shape belong to the manager row and survive a move. | A, B |
| C-JOB-06 | Match stats accrue once per settled fixture, only to the manager stamped on that fixture for that club. | A, B |
| C-JOB-07 | A god block on a club and manager stops that club appointing that manager. | A |
| C-JOB-08 | Compensation and severance post through the one cash writer and every management ledger row moves cash. | A, B |
| C-JOB-09 | The dugout and lineup resolve their preferred shape through the club's seated or caretaker manager. | A |

## Checker

```bash
python tools/check_jobs_constraints.py --check --print-summary
python tools/check_jobs_constraints.py --plants --print-summary
python tools/check_jobs_constraints.py --oracle scripts/sim/jobs/jobs_constraints.gd
```

Tier A runs through `ConstraintOracles.after("settle", …)` and
`after("rollover", …)`. Tier B is the seeded corpus in `data/jobs_plants.json`,
which carries a must-miss control. Tier C is a model-ahead gap: the registry
lists the ids, but no Alloy model is declared yet, so `--alloy` prints
`no model` and exits 0.

## Rollover

The rollover declares `jobs_review` after `contracts`, so the end-of-season
review, expiry, retirement, close-season appointments and the pool top-up all run
inside the proved step order ([Rollover constraints](rollover-constraints)).

## For agents

- Registry: `data/jobs_constraints.json`; mirror: `data/jobs_constraints.md`.
- Tier A: `JobsConstraints.scan("world")` from the two commit seams.
- Do not carry IDs in `.gd` comments; the registry is the machine view.
