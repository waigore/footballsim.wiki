# UX — Visual rubrics

Pass/fail criteria for desktop UI screenshots used by the CI UX VLM gate.

In-repo mirror: `tools/ux_vlm/rubrics.yaml` and `tools/ux_vlm/screens.yaml`. Agents: see [AGENTS.md](https://github.com/waigore/footballsim/blob/main/AGENTS.md). Linked from [UX](ux).

## Scope

- **Desktop** screenshots only (wiki Evidence raw image URLs + live CI captures).
- **No screen excludes** — every catalogue screen is graded.
- **Completeness:** every `scripts/ui/**/*.gd` maps to a screen or `support_paths` (tier 1 + 2 fail closed).
- PR gate: live capture of affected screens; Evidence URL SHA-256 must match the capture; VLM grades the live PNG. Tier-2: full live catalogue.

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
| `main-menu` | flow | **START SIM** |
| `fixture-picker` | flow | **KICK OFF** |
| `pre-match` | flow | **KICK OFF** or **CONTINUE** |
| `league-hub` | flow | **CONTINUE**, right-hand side |
| `new-league` | flow | **CREATE SEASON** |
| `league-podium` | flow | **NEW SEASON** |
| `quit-confirm` | flow | **QUIT** / **YES** |
| `match-hud` | overlay | none |
| `match-hud-hidden` | overlay | none; chrome gone, pitch action present ([DR-20261127-04](dr-20261127-04)) |
| `settings`, `load-league`, `match-report`, `league-table`, `league-calendar`, `league-system`, `league-stats`, `league-interest`, `league-europe`, `league-cups`, `league-transfers`, `league-news`, `encyclopedia` | browse | **BACK** acceptable |

## Screens

| Screen id | Title |
|-----------|-------|
| `main-menu` | Main menu |
| `settings` | Settings |
| `fixture-picker` | Fixture picker |
| `pre-match` | Pre-match briefing |
| `match-hud` | Match HUD |
| `match-hud-hidden` | Match HUD hidden |
| `league-hub` | League hub |
| `new-league` | New League wizard |
| `load-league` | Load League |
| `match-report` | Match report |
| `league-podium` | Season podium |
| `league-system` | System sheet |
| `league-stats` | Stats sheet |
| `league-interest` | Teams of interest |
| `league-europe` | Europe |
| `league-cups` | Domestic cups |
| `league-transfers` | Transfers |
| `league-news` | News |
| `league-table` | League table |
| `league-calendar` | League calendar |
| `encyclopedia` | Encyclopedia |
| `quit-confirm` | Quit confirm |

Baselines (`baseline_url`) are reference only — CI grades **live** captures. Never paste a baseline as PR Evidence.

## PR contract

```markdown
## UX screenshots
| screen | url |
|--------|-----|
| new-league | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-prN-new-league.png |
```

One row per affected id. Filename must contain the id. URL SHA-256 must equal this job’s `shots/ux_vlm/<id>.png` (upload the `ux-vlm-shots` artifact). Missing rows, hash mismatch, or rubric fail → `ux-vlm` red.

## Related

- [UX home](ux)
- [Evidence](Evidence)
- Process: `docs/pull-requests.md`, `tools/ux_vlm/README.md`
