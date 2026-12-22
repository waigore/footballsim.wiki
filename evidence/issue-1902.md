# Evidence — issue #1902

- Issue: https://github.com/waigore/footballsim/issues/1902
- Sub-issues: #1903 (wiki), #1904 (data), #1905 (sim), #1906 (UX)
- PRs: https://github.com/waigore/footballsim/pull/2162, https://github.com/waigore/footballsim/pull/2238, https://github.com/waigore/footballsim/pull/2245, https://github.com/waigore/footballsim/pull/2247, https://github.com/waigore/footballsim/pull/2246, https://github.com/waigore/footballsim/pull/2249 (all merged)

## Expected

A Polish save plays the Ekstraklasa and I liga with their real promotion and relegation, the Puchar Polski and Superpuchar Polski, and Poland's UEFA rank-15 places. Every surface its peer nations use shows it.

## Proof

| Sub-issue | What it proves | Page |
|-----------|----------------|------|
| #1903 Wiki | Rules pages for the leagues, cups, H2H tie-breaks and UEFA access | [issue-1903](issue-1903) |
| #1904 Data | Seed v69 with `EKS`/`PL1`/`PP`/`SPP`, market rules, windows, real Europe clubs | [issue-1904](issue-1904) |
| #1905 Sim | I liga play-offs, 64-club cup pools, champion-hosted Superpuchar, PZPN H2H, C-GEOM-15 | [issue-1905](issue-1905) |
| #1906 UX | 15 captures across the wizard, tables, rules, cups, transfers and podium | [issue-1906](issue-1906) |

## Known gap

The new `"champion"` host rule is only used by the Superpuchar Polski. The Johan Cruijff Schaal (`JCS`) and Belgian Super Cup (`BSC`) are also played at the champion's ground according to [Domestic cups](domestic-cups). They still name a fixed season-one host club, so later seasons do not follow the new champion. That needs a separate issue.
