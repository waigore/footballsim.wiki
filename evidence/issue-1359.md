# Evidence — issue #1359 (player wiki growth curve UI)

- Issue: https://github.com/waigore/footballsim/issues/1359
- PRs: https://github.com/waigore/footballsim/pull/1438
- Platform(s) exercised: Linux desktop 1600×900, phone 914×411 (touch)

## Expected

A `DEVELOPMENT` section between attributes and contract: current and potential
overall, phase, peak age, a `ROSTER · ACADEMY` cell for youth, an
`OVERVIEW | BY FAMILY` toggle; the overview draws solid history, a gold current
marker, a dashed expected projection and a peak tick; family view is a compact
table; an academy player page carries a working `PROMOTE` door (or a clear
`TOO YOUNG` / `LIST FULL` block); the page reads sim state only.

## Proof

### Screenshots

Desktop, academy prospect `F. Grant`:

![development desktop](images/issue-1359-development-desktop-1600.png)

Phone:

![development phone](images/issue-1359-development-phone-914.png)

### Logs

```text
gd-tools test tests/test_wiki_development.gd
All tests passed.
```

The `SQUAD` summary reads `ACADEMY` for a youth; `PROMOTE` sits behind the shared
`WikiPromote` `ConfirmSheet`.

## Notes

The UI reads sim state through the `DevelopmentView` data door only. Curve and
family helpers live in `scripts/sim/development/`.
