# Evidence — issue #1905

- Issue: https://github.com/waigore/footballsim/issues/1905
- Container: https://github.com/waigore/footballsim/issues/1902
- PRs: https://github.com/waigore/footballsim/pull/2245 (merged; Europe picks, job and youth names), https://github.com/waigore/footballsim/pull/2247 (merged; I liga play-offs, PZPN H2H, C-GEOM-15), https://github.com/waigore/footballsim/pull/2246 (merged; Puchar Polski pools, champion-hosted Superpuchar). The first combined PR, https://github.com/waigore/footballsim/pull/2241, was closed and split in three to fit the CI shard budget.
- Platform(s) exercised: headless Godot 4.7 on Linux, plus the xvfb capture harness; the sim is shared by desktop and mobile.

## Expected

A Polish save settles:

- the pyramid;
- the `PL1` 3rd–6th single-leg play-offs, with the higher seed hosting;
- the 64-club all-in-R1 `PP`;
- the August straight-to-penalties `SPP`.

Tables use the PZPN head-to-head chain, rank-15 Europe places refill from live results, and formal checks are green.

## Proof

- **Play-offs**: `PolishPlayoff` (`poland_pl1`) draws 3rd v 6th and 4th v 5th, one leg each with extra time and penalties, the higher seed at home. The better-placed winner hosts the final, at no neutral venue. The winner joins the top two going up, and the Ekstraklasa bottom three go down (3 up, 3 down, no balance breach). An `EKS`-only save builds no bracket.
- **Captured season**: "PLAY-OFFS Lechia Gdańsk beat Odra Opole in the final" (4th beat 3rd; see the podium on [issue-1906](issue-1906)).
- **Head-to-head**: `EKS`/`PL1` read the PZPN chain (POINTS › HEAD-TO-HEAD POINTS › H2H GD › H2H GOALS › GD › GOALS FOR), with notes "PZPN HEAD-TO-HEAD · NO DECIDER MATCH" and "I LIGA · 3RD–6TH SINGLE-LEG PLAY-OFFS · HIGHER SEED HOSTS".
- **Puchar Polski**: season one schedules 32 R1 ties. From season two, all 64 clubs (18 EKS + 18 PL1 + 28 stubs) enter at R1.
- **Superpuchar**: EKS champion v PP winner, one leg, straight to penalties. If one club wins both, the place goes to "DOUBLE · EKS 2ND". The new `"champion"` host rule seats the champion at home whichever club is drawn first. A captured season-two rollover reads "FIELD LECH POZNAŃ · EKS 1ST / RADOMIAK RADOM · PP WINNER", with Lech at home.
- **Europe**: `POL` reads `EKS` for league places and `PP` for `UEL Q3MP` ("PUCHAR POLSKI WINNER").

### Formal verification

```text
$ python3 tools/constraints/domain_season_geometry.py --check --print-summary
15 predicates, 15 with tiers, 0 deferred
$ python3 tools/constraints/check.py --domain season_geometry --plants   # 14 plants incl. poland_playoff_geometry
$ python3 tools/constraints/check.py --domain season_geometry --self-test
self-test: the bad registry, plant, oracle and model shapes were caught
```

- New **C-GEOM-15** (tier A, pyramid scope) pins the 18-club 2+4 single-leg ladder under the 3-club drop. A drifted `PL1` floor is caught.
- **C-GEOM-05**/**08** prose now names the 64-club PP, the SPP pair and Polish rank 15.
- **C-GEOM-06**'s host oracle checks the `"champion"` rule.

### Tests

```text
$ gd-tools test tests/test_poland_pyramid.gd tests/test_poland_cups.gd tests/test_turkey_pyramid.gd \
    tests/test_season_geometry_constraints.gd tests/test_conditions_constraints.gd \
    tests/test_czech_cups.gd tests/test_uefa_live_access.gd
all passed (Poland 18/18, Turkey + geometry + constraints + UEFA live access green)
```
