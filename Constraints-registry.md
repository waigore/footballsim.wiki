# Constraint ownership and registry

One schema, one checker, one owner per shared fact (#676). The market stack is
the template; the six season domains reuse it.

| Path | Role |
|------|------|
| `data/<domain>_constraints.json` | machine view, one per domain |
| `data/<domain>_constraints.md` | offline mirror of the wiki page |
| `data/<domain>_plants.json` | known-defect corpus |
| `data/constraint_ownership.json` | one owner and its citing domains per fact |
| `tools/constraints_registry.py` | the validation rules |
| `tools/check_<domain>_constraints.py` | thin CLIs |
| `tools/check_constraints_all.py` | cross-domain pass |
| `scripts/sim/league/constraint_oracles.gd` | the one dispatch hook |

A registry entry carries `owner` (defaulting to its file's domain) and an
optional `cites` list. A citation resolves against the ownership map, never
against another domain's registry, so no domain blocks a sibling. A citation to
an owner registry that has not landed is reported `pending` while that owner
issue is open; `--check` exits 0 and `--strict` exits 1. The theme closes at
zero pending.

`ConstraintOracles.after(commit, ctx)` is the only hook in the settle and
rollover commits. A domain registers a check in `ConstraintOracles.REGISTRY`
instead of editing a commit site. A breach records once per `<domain>:<C-ID>`
under `save_meta['constraint_breaches']`, capped at 64 per domain, and never
aborts a release match.

```bash
python tools/check_constraints_all.py --check
python tools/check_constraints_all.py --check --strict
python tools/check_constraints_all.py --self-test
python tools/check_constraints_all.py --bench
```

Domains: [Availability constraints](availability-constraints),
[Lineup constraints](lineup-constraints), [Season geometry constraints](season-geometry-constraints),
[Rollover constraints](rollover-constraints), [Substitutions constraints](substitutions-constraints),
[Fixtures constraints](fixtures-constraints), [Friendlies constraints](Friendlies-constraints), [Market constraints](market-constraints),
[Match report constraints](match-report-constraints),
[Interest constraints](interest-constraints),
[Player interest constraints](player-interest-constraints),
[Match phase constraints](match-phase-constraints),
[Match contact constraints](match-contact-constraints),
[Match shape constraints](match-shape-constraints),
[Marking constraints](marking-constraints),
[Match movement constraints](match-movement-constraints),
[Pass volume constraints](pass-volume-constraints),
[Handball constraints](handball-constraints),
[Foul constraints](foul-constraints),
[Added time constraints](added-time-constraints),
[Match clock constraints](match-clock-constraints),
[Knockout constraints](knockout-constraints),
[Stamina constraints](stamina-constraints),
[League setup constraints](league-setup-constraints),
[Season advance constraints](season-advance-constraints),
[UEFA access constraints](uefa-access-constraints),
[CONMEBOL access constraints](conmebol-access-constraints),
[AFC access constraints](afc-access-constraints),
[Feeder network constraints](feeder-network-constraints), and
[Pulse constraints](pulse-constraints),
[Match narrative constraints](match-narrative-constraints), and
[Match trace constraints](match-trace-constraints).

The league-setup domain is settle-free: setup has no commit to dispatch from, so
its predicates are proved by the registry lint (`--check`, `--plants`, `--prove`)
and the wizard suites instead of an oracle hook.

The feeder-network domain owns club-link and pipeline invariants
`C-FEED-01..06` ([Feeder network constraints](feeder-network-constraints)):
well-formed links, balanced retainers, whole buy-and-loan-back commits, linked
loan ceilings, sell-on cascades and the residency clock. It cites
`C-MONEY-04` (owner `market`) and runs in the rollover oracle.

The storyline domain owns matchday storyline scoring invariants
`C-STORY-01..12` ([Storyline constraints](storyline-constraints)) and cites none of
the season facts.

The match-report domain joined the map after the six season domains. It owns the
AUTO report's own invariants and cites none of the season facts, so it keeps a
separate registry while sharing the same schema and checker.
