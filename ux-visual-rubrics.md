# UX — Visual rubrics

Pass/fail criteria for desktop UI screenshots used by the CI UX VLM gate.

In-repo mirror: `tools/ux_vlm/rubrics.yaml` and `tools/ux_vlm/screens.yaml`. Agents: see [AGENTS.md](https://github.com/waigore/footballsim/blob/main/AGENTS.md). Linked from [UX](ux).

## Scope

- **Desktop** screenshots only (wiki Evidence raw image URLs + live CI captures).
- **No screen excludes** — every catalogue screen is graded.
- **Fail-closed:** every `scripts/ui/**/*.gd` maps to a screen’s `scripts:` list or `support_paths` (shrink-only helpers). Incomplete maps fail tier-1 `ux-vlm` and tier-2 `ux-vlm-catalogue`.
- **Live capture:** CI grades Godot/xvfb PNGs (`shots/ux_vlm/<id>.png`), not frozen baselines. Baselines are reference only.
- PR gate: live capture of affected screens (cap = catalogue size, ≤24); Evidence URL SHA-256 must match the capture; VLM grades the live PNG. Tier-2: full live catalogue.

## Criteria

| Id | Pass | Fail |
|----|------|------|
| `overflow` | Primary text, controls, icons, and doors stay inside the viewport | Content cut by the edge, a clip, or another panel |
| `cta` | The screen's **defined primary CTA** is readable on one clear control, in the place the map below names. Screens with no defined CTA (`browse`, `overlay`) pass when one clear primary action stands out; **BACK** (or an equally clear leave/dismiss door) counts on browse/settings | The defined label is missing, unreadable, too weak, on the wrong side, or drowned by secondary noise — or a different door stands in for it |
| `contrast` | Body text, labels, and icons read clearly on their background | Low contrast, busy underlay, or washed-out colour |
| `clipping` | Layers are clear; interactive targets unobstructed; plate accents follow the plate's rounded edge | Overlap hides text or blocks taps; chrome covers content; a decorative stripe, border accent, or corner fill breaks out of a rounded plate as a wedge or sliver ([DR-20261203-01](dr-20261203-01)) |
| `spacing` | Every stacked band clears the one above it and every control's label sits optically centered inside its plate. The floors are [DR-20261202-02](dr-20261202-02)'s: **>= 8 design units** between two stacked glyph boxes, a row pitch of **at least its label box + 4**, and a control inset of **>= 8 left/right and >= 4 top/bottom** | Crushed or touching glyph boxes (a caption under a scoreline, a hint under its own label), colliding columns or rows, a row shorter than the label it paints, a label running past its plate edge, wild uneven gaps, or a chip/switch/door label that sits clearly high or low in its plate ([DR-20261203-01](dr-20261203-01)) |
| `density` | One type scale per screen: a header and the body rows it introduces read as one scale, and every chip or door label is painted whole (nothing shortened mid-word unless the control is genuinely too small) | Mixed type sizes that look like a broken scale on one screen — a densified header over hairline rows, or a body row whose text is larger than its header — or a chip/door label visibly cut off or running past its plate |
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
| `quit-confirm` | flow | **QUIT** or **YES** |
| `match-hud` | overlay | none — other rubrics only |
| `match-hud-hidden` | overlay | none — other rubrics only; chrome gone, pitch action present ([DR-20261127-04](dr-20261127-04)) |
| `settings`, `load-league`, `match-report`, `league-system`, `league-stats`, `league-interest`, `league-europe`, `league-cups`, `league-transfers`, `league-jobs`, `league-news`, `league-pulse`, `league-table`, `league-calendar`, `encyclopedia` | browse | **BACK** is acceptable |

`tools/ux_vlm/screens.yaml` carries the same map as `kind` + `primary_cta` and
is validated on load, so a flow screen cannot ship without a CTA. The grader
prompt names that screen's label(s) and side, and the checker fails the `cta`
rubric when the label it reports reading does not match. Visual only — no
press/behaviour test.

## Screens (full catalogue)

| Screen id | Title | Typical scripts |
|-----------|-------|-----------------|
| `main-menu` | Main menu | `menu_screen.gd`, `menu_host.gd`, … |
| `settings` | Settings | `settings_screen.gd` |
| `fixture-picker` | Fixture picker | `team_select.gd`, `fixture_sheet.gd`, … |
| `pre-match` | Pre-match briefing | `pre_match*.gd` |
| `match-hud` | Match HUD | `hud*.gd` |
| `match-hud-hidden` | Match HUD hidden | `hud*.gd` |
| `league-hub` | League hub (with the header search field) | `league_screen.gd`, `league_sheet.gd`, `search_*.gd`, `ui/components/search_overlay.gd`, … |
| `new-league` | New League wizard | `league_start_sheet.gd`, `start_board.gd`, `league_wizard_actions.gd`, … |
| `load-league` | Load League | `league_start_sheet.gd`, `start_board.gd`, `league_save_doors.gd`, … |
| `match-report` | Match / day report | `league_report_sheet.gd`, `report_board.gd`, … |
| `league-podium` | Season podium | `league_podium_*.gd` |
| `league-system` | System sheet | `league_system.gd`, `system_board.gd`, … |
| `league-stats` | Stats sheet | `league_stats_sheet.gd`, `stats_board.gd`, … |
| `league-interest` | Teams of interest | `league_interest_sheet.gd`, `interest_board.gd`, … |
| `league-europe` | Europe | `league_europe_*.gd`, `europe_*_board.gd`, … |
| `league-cups` | Domestic cups | `league_cup*.gd`, `cup_draw_board.gd`, … |
| `league-transfers` | Transfers / deal / war | `league_transfer_sheet.gd`, `market_board.gd`, `league_deal_sheet.gd`, `league_war_sheet.gd`, … |
| `league-news` | News | `league_news_sheet.gd` |
| `league-jobs` | Jobs hub | `league_jobs_sheet.gd`, `market_board.gd`, `market_board_rows.gd`, … |
| `league-pulse` | World Pulse | `league_pulse_sheet.gd`, `league_pulse_view.gd`, `pulse_board.gd`, `pulse_arc_card.gd`, `pulse_pill.gd`, … |
| `league-table` | League table | `league_table_*.gd`, `table_board.gd`, … |
| `league-calendar` | League calendar | `league_calendar*.gd`, … |
| `encyclopedia` | Encyclopedia (with its own search field) | `wiki_*.gd`, `search_*.gd`, `ui/components/search_overlay.gd`, … |
| `quit-confirm` | Quit confirm | `confirm_prompt.gd` via app shell |

Baselines (`baseline_url` in YAML) are reference only — CI grades **live** captures. Never paste a baseline as PR Evidence. Refresh a baseline when that screen’s look changes on purpose.

## PR contract

When a PR touches `scenes/`, `ui/`, `scripts/ui/`, `assets/ui/`, or `fonts/`, the body must include one Evidence row per affected screen:

```markdown
## UX screenshots
| screen | url |
|--------|-----|
| new-league | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-prN-new-league.png |
```

Rules (enforced by `pr_gate`):

1. Wiki raw URL under `evidence/images/`; path/filename must contain the `screen_id`.
2. Must **not** equal any catalogue `baseline_url`.
3. **SHA-256** of the URL body must match this job’s `shots/ux_vlm/<screen_id>.png` (upload the CI `ux-vlm-shots` artifact).

Missing row, hash mismatch, or rubric fail → `ux-vlm` red.

## Related

- [UX home](ux)
- [Evidence](Evidence)
- Process: `docs/pull-requests.md`, `tools/ux_vlm/README.md`
