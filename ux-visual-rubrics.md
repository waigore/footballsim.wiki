# UX — Visual rubrics

Pass/fail criteria for desktop UI screenshots used by the CI UX VLM gate.

In-repo mirror: `tools/ux_vlm/rubrics.yaml` and `tools/ux_vlm/screens.yaml`. Agents: see [AGENTS.md](https://github.com/waigore/footballsim/blob/main/AGENTS.md). Linked from [UX](ux).

## Scope

- **Desktop** screenshots only (wiki Evidence raw image URLs).
- **No screen excludes** — every catalogue screen is graded.
- PR gate: affected screens when UI paths change (max 10). Tier-2: full catalogue.

## Criteria

| Id | Pass | Fail |
|----|------|------|
| `overflow` | Primary text, controls, icons, and doors stay inside the viewport | Content cut by the edge, a clip, or another panel |
| `cta` | The screen's **defined primary CTA** is readable on one clear control, in the place the map below names. Screens with no defined CTA (`browse`, `overlay`) pass when one clear primary action stands out; **BACK** (or an equally clear leave/dismiss door) counts on browse/settings | The defined label is missing, unreadable, too weak, on the wrong side, or drowned by secondary noise — or a different door stands in for it |
| `contrast` | Body text, labels, and icons read clearly on their background | Low contrast, busy underlay, or washed-out colour |
| `clipping` | Layers are clear; interactive targets unobstructed | Overlap hides text or blocks taps; chrome covers content |
| `spacing` | Gaps look intentional and readable | Crushed controls, colliding columns, or wild uneven gaps |
| `pitch-action` | On a screen with a live pitch: tokens carry shirt numbers and the kits read against the turf | Numbers missing or washed out so the pitch reads as empty of action (passes on screens with no pitch) |

## Primary CTA map

`kind: flow` screens must show their door; the gate fails when the grader cannot read it. `browse` and `overlay` screens carry no label requirement.

| Screen | Kind | Required visible CTA |
|--------|------|----------------------|
| `league-hub` | flow | **CONTINUE**, right-hand side |
| `pre-match` | flow | **KICK OFF** or **CONTINUE** |
| `fixture-picker` | flow | **KICK OFF** |
| `main-menu` | flow | **START SIM** |
| `quit-confirm` | flow | its live confirm door (**QUIT**) |
| `match-hud` | overlay | none — other rubrics only |
| `match-hud-hidden` | overlay | none — other rubrics only; chrome gone, pitch action present ([DR-20261127-04](dr-20261127-04)) |
| `settings`, `league-table`, `league-calendar`, `encyclopedia` | browse | **BACK** is acceptable |

`tools/ux_vlm/screens.yaml` carries the same map as `kind` + `primary_cta` and
is validated on load, so a flow screen cannot ship without a CTA. The grader
prompt names that screen's label(s) and side, and the checker fails the `cta`
rubric when the label it reports reading does not match. Visual only — no
press/behaviour test.

## Screens (v1 catalogue)

| Screen id | Title | Typical scripts |
|-----------|-------|-----------------|
| `main-menu` | Main menu | `menu_screen.gd`, `menu_host.gd` |
| `settings` | Settings | `settings_screen.gd` |
| `fixture-picker` | Fixture picker | `team_select.gd` |
| `pre-match` | Pre-match briefing | `pre_match*.gd` |
| `match-hud` | Match HUD | `hud*.gd` |
| `match-hud-hidden` | Match HUD hidden | `hud*.gd` |
| `league-hub` | League hub | `league_screen.gd`, `league_host.gd`, `league_sheet.gd`, `league_start_sheet.gd`, `league_extra.gd`, … |
| `league-table` | League table | `league_table_*.gd`, … |
| `league-calendar` | League calendar | `league_calendar.gd`, … |
| `encyclopedia` | Encyclopedia | `wiki_*.gd`, … |
| `quit-confirm` | Quit confirm | `confirm_prompt.gd` |

Baselines live as wiki Evidence images (`baseline_url` in YAML). Refresh a baseline when that screen’s look changes on purpose.

## PR contract

When a PR touches `scenes/`, `ui/`, `scripts/ui/`, `assets/ui/`, or `fonts/`, the body must include:

```markdown
## UX screenshots
| screen | url |
|--------|-----|
| main-menu | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/….jpg |
```

One row per affected screen id. Missing rows or a rubric fail fails the `ux-vlm` check.

## Related

- [UX home](ux)
- [Evidence](Evidence)
- Process: `docs/pull-requests.md`, `tools/ux_vlm/README.md`
