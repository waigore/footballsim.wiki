# Evidence — issue #1275

- Issue: https://github.com/waigore/footballsim/issues/1275
- PRs: [#1314](https://github.com/waigore/footballsim/pull/1314) — merged `bd688139`
- Platform(s) exercised: macOS 27.2.1 (Apple M5), Godot 4.7.2 — the real game scene at 1600×900, driven in-engine (a generated season with one matchday played; mouse input through the game's own hit testing).
- Playtest finding: F2 on [ux-playtest-20261206](ux-playtest-20261206).

## Expected

The drawer marks the open page on every league page — `TODAY'S FIXTURES` and a match report included — exactly as it marks `TABLES`.

## Proof

### Screenshots

Drawer opened on Today's Fixtures — the gold plate, gold icon and accent bar now sit on `TODAY'S FIXTURES`:

![Drawer on Today's Fixtures](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1275-drawer-fixtures.png)

The same drawer opened on Tables, unchanged:

![Drawer on Tables](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1275-drawer-tables.png)

### Measured

The probe printed the page's drawer reading before each shot:

```text
MODE hub reading=hub active=hub
MODE table reading=table active=table
```

Before the fix both hub and report read `fixtures` while the drawer's row pose is `hub`, so `LeaguePanelView._show_drawer` compared `"hub" == "fixtures"` and painted nothing.

## Notes

- `test_every_page_reads_a_row_the_drawer_paints` pins every page's reading against the poses the drawer actually paints, so a later rename cannot silently drop the highlight again.
- `test_todays_fixtures_marks_the_fixtures_row` proves the gold plate and accent bar land on `nav:fixtures`.
