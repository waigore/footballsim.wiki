# Evidence — issue #421

- Issue: https://github.com/waigore/footballsim/issues/421
- Parent: #420 — shipped by [PR #464](https://github.com/waigore/footballsim/pull/464); see [evidence/issue-420](issue-420) for the full proof.

## Expected

The wiki carries Italy's rules: the `SA` → `SB` cascade, Serie A's drop, Serie
B's two automatic promotions plus its six-team bracket, the 14-point skip, the
16th–17th play-out and the bottom-three `RELEGATED` labels, with Serie C out of
scope — plus a Design Record linked from Season, and the deferred/non-goal
wording widened.

## Proof

- New [DR-20261128-18](../dr-20261128-18) (Italy joins the world) and its
  [design-changelog](../design-changelog) entry, indexed in
  [Design Records](../design-records).
- [Season](../season): competitions list, the Italy row in the linked-tier
  table, "Italian place bands (2026/27)", the `serie_b_six` row in the play-off
  format table, the play-out and the 14-point skip, and the widened out-of-scope
  line. Season now links [DR-20261128-18](../dr-20261128-18) from the linked-tier
  line and from the Italian place bands, so the record is reachable from the
  rules it explains.
- `docs/requirements.md` non-goal now names the Italian pair;
  `docs/data.md` reads ten competitions, 212 clubs.
