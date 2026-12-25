# Evidence — issue #2414

- Issue: https://github.com/waigore/footballsim/issues/2414 — custom competition setups (container).
- PRs (all merged into main):
  - #2415: [#2435](https://github.com/waigore/footballsim/pull/2435), [#2437](https://github.com/waigore/footballsim/pull/2437)
  - #2416: [#2436](https://github.com/waigore/footballsim/pull/2436), [#2440](https://github.com/waigore/footballsim/pull/2440), [#2448](https://github.com/waigore/footballsim/pull/2448), [#2452](https://github.com/waigore/footballsim/pull/2452), [#2456](https://github.com/waigore/footballsim/pull/2456), [#2462](https://github.com/waigore/footballsim/pull/2462), [#2467](https://github.com/waigore/footballsim/pull/2467), [#2468](https://github.com/waigore/footballsim/pull/2468), [#2475](https://github.com/waigore/footballsim/pull/2475)
  - #2417: [#2491](https://github.com/waigore/footballsim/pull/2491), [#2516](https://github.com/waigore/footballsim/pull/2516)
  - #2418: [#2451](https://github.com/waigore/footballsim/pull/2451)
  - #2419: [#2458](https://github.com/waigore/footballsim/pull/2458), [#2466](https://github.com/waigore/footballsim/pull/2466)
  - #2420: [#2528](https://github.com/waigore/footballsim/pull/2528), [#2599](https://github.com/waigore/footballsim/pull/2599)
- Rules: [Custom competitions](Custom-Competitions), [Season](season), [League setup constraints](League-setup-constraints), [Season geometry constraints](Season-geometry-constraints).
- Platform(s) exercised: headless Godot 4.7 on Linux; shared modules for desktop and phone, with live UI captures at 1600×900 and 411×914.

## Expected

Players can create, store, manage and select custom leagues, cups and
supercups from their user profile. Every supported format and season-carryover
rule works across multiple seasons, including attached, tier-replacement and
standalone pyramids, mixed participant clubs, cup and supercup draws, load-time
drift and block checks, and the full New League / Hub / Standings / Fixtures /
Calendar / Search / Encyclopedia flow.

## Proof by workstream

| Workstream | Evidence | Result |
|------------|----------|--------|
| #2415 schema, store, templates and validation | [evidence/issue-2415](issue-2415) | Versioned JSON, store, templates and `C-SETUP-11` merged |
| #2416 rules-driven pyramids, splits, cup sources | [evidence/issue-2416](issue-2416) | Registry, direct swaps, splits, promedio, zones, cup entrant sources and `C-GEOM-24..26` merged |
| #2417 save install, rollover and load checks | [evidence/issue-2417](issue-2417) | Install, tier replacement, rollover conservation and `C-SETUP-13/14` merged |
| #2418 Main Menu door and list | [evidence/issue-2418](issue-2418) | Door and custom competitions list merged |
| #2419 seven-step builder | [evidence/issue-2419](issue-2419) | Builder, templates, preview and phone layout merged |
| #2420 New League, placement, drift/block UI and e2e | [evidence/issue-2420](issue-2420) | Floor extension, replacement/standalone selection, warnings, placement hiding, surfaces, tier-2 e2e and formal/static checks |

## Notes

- Container acceptance is covered across the six sub-issues; #2420 completes the New League selection, placement hiding, load notices and end-to-end drive.
- Constraints `C-SETUP-11`, `C-SETUP-13` and `C-SETUP-14` are listed in [League setup constraints](League-setup-constraints) and proved by `domain_league_setup.py --prove` and the cross-domain checker; runtime and seeded fuzz checks cover the same rules.
