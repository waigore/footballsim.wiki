# The New League name field opens blank — 2026-11-28

Evidence for [DR-20261128-11](dr-20261128-11) (PR: the `feat(ui)` commit that
carries it). Captured with
`godot --path . --resolution 1600x900 --script res://tools/wizard_name_shots.gd`
on a real window; the numbers below are that tool's own output, not eyeballed.

## What the field does now

The wizard opens with `held=[]`, the box paints `My League Sim` in `C_DIM`, and
`LeagueStartSheet.save_name("")` resolves to `My League Sim` — so an untouched
form still creates that name.

| Pose | Design sheet | Field box | Field holds | Saves as |
|------|--------------|-----------|-------------|----------|
| Hint, desktop | 1280 × 720 | 520 × 38 at 24, 88 | `""` | `My League Sim` |
| Typed, desktop | 1280 × 720 | 520 × 38 at 24, 88 | `Winter league` | `Winter league` |
| Hint, 411-unit sheet | 730.7 × 411 | 520 × 38 at 24, 88 | `""` | `My League Sim` |

`CREATE SEASON` pressed with the field still empty created the save
`name=[My League Sim] slug=[my-league-sim-N]`, and the hub it opened is the
`league-hub` catalogue shot below. The typed name starts with the capital the
field types for an empty box (`Winter`, not `winter`) and the default is no
longer behind it, so `My League SimWinter league` cannot be produced.

## Images

Hint, 1280 × 720 (empty field, dim default):

![New League sheet with the hint](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-wizard-name-hint-1600.png)

Typed, 1280 × 720 (`Winter league`, bright type):

![New League sheet with a typed name](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-wizard-name-typed-1600.png)

Hint, 411-unit sheet (the pinned `CREATE SEASON` bar keeps the field on screen):

![New League sheet at 411 design units](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-wizard-name-hint-411.png)

The hub created from the untouched form (the `league-hub` catalogue screen):

![League hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-hub-1600.png)
