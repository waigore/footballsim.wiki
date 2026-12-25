# UX — Visual rubrics

Pass/fail criteria for desktop UI screenshots used by the CI UX VLM gate.

In-repo mirror: `tools/ux_vlm/rubrics.yaml` and `tools/ux_vlm/screens.yaml`. Agents: see [AGENTS.md](https://github.com/waigore/footballsim/blob/main/AGENTS.md). Linked from [UX](ux).

## Scope

- **Desktop** screenshots only (wiki Evidence raw image URLs + live CI captures).
- **No screen excludes** — every catalogue screen is graded.
- **Fail-closed:** every `scripts/ui/**/*.gd` maps to a screen’s `scripts:` list or `support_paths` (shrink-only helpers). Incomplete maps fail tier-1 `ux-vlm` and tier-2 `ux-vlm-catalogue`.
- **Pose-to-catalogue parity:** every pose captured by `_catalogue_shot("<id>")` in `tools/shots/scenarios/match.gd` must be a graded screen in `tools/ux_vlm/screens.yaml`, every catalogue screen must have a matching `_catalogue_shot("<id>")`, every catalogue screen must be independently capturable with `--screens=<id>` without requesting a sibling screen, and every season screen id must be listed in `_season_block()`’s `need_season` list.
- **Script ownership:** each UI script maps to the screen(s) whose screenshot actually displays it. Dedicated sheet, view and card scripts never ride an unrelated sibling screen; shared board and chrome helpers stay listed on every screen that draws with them.
- **Live capture:** CI grades Godot/xvfb PNGs (`shots/ux_vlm/<id>.png`), not frozen baselines. Baselines are reference only.
- **Reserved bottom band:** every screen keeps a full-width **56-design-unit** strip clear directly above the bottom safe-area inset in all builds ([DR-20261225-15](dr-20261225-15)). Fixed text, labels, footers, buttons, doors, HUD controls, bottom action bars, pinned strips, scrollbar tracks and `MORE BELOW` cues never enter it. Backgrounds, dim scrims, the live match pitch and scrolling content passing underneath may. Debug-only occupants are the `DebugBadge` (bottom-right, 8 units inside the safe area) and the capture banner (bottom-centre, 8 units above the safe area).
- **End-of-scroll spacing:** static captures grade the initial scroll position only; the 24-design-unit trailing gap on overflowing bodies is checked live by the geometry audit and Tier-2 UI playtest ([DR-20261224-07](dr-20261224-07)). Full-bleed bodies also reserve the 56-unit band plus the safe inset so the last row scrolls 24 units above the band.
- PR gate: live capture of affected screens (cap = catalogue size, ≤30); Evidence URL SHA-256 must match the capture; VLM grades the live PNG. Tier-2: full live catalogue.
- **Interactive Tier-2 companion (`ui-playtest-e2e`):** `tools/e2e/ui_playtest.gd` complements static desktop VLM grading by driving desktop (`1600x900`), phone landscape (`913x411`), and phone portrait (`411x914`) through real `scene._input(event)` events and reconciling every `screens.yaml` id against visited screens or `tools/e2e/ui_robot/coverage.yaml` ([DR-20261222-01](dr-20261222-01)).

## Criteria

| Id | Pass | Fail |
|----|------|------|
| `overflow` | Primary text, controls, icons, and doors stay inside the viewport | Content cut by the edge, a clip, or another panel |
| `cta` | The screen's **defined primary CTA** is readable on one clear control, in the place the map below names. Screens with no defined CTA (`browse`, `overlay`) pass when one clear primary action stands out; **BACK** (or an equally clear leave/dismiss door) counts on browse/settings | The defined label is missing, unreadable, too weak, on the wrong side, or drowned by secondary noise — or a different door stands in for it |
| `contrast` | Body text, labels, and icons read clearly on their background | Low contrast, busy underlay, or washed-out colour |
| `clipping` | Layers are clear; interactive targets unobstructed; plate accents follow the plate's rounded edge | Overlap hides text or blocks taps; chrome covers content; a decorative stripe, border accent, or corner fill breaks out of a rounded plate as a wedge or sliver ([DR-20261203-01](dr-20261203-01)) |
| `spacing` | Every stacked band clears the one above it and every control's label sits optically centered inside its plate. This includes text input values, placeholders, carets, search dropdown result rows, empty-state notes, and single-line non-match rows, chips, and cells at desktop, touch, and scaled display sizes. The floors are [DR-20261202-02](dr-20261202-02)'s: **>= 8 design units** between two stacked glyph boxes, a row pitch of **at least its label box + 4**, and a control inset of **>= 8 left/right and >= 4 top/bottom**. On non-match chrome, stacked panels and form sheets also clear the adjacent header bar, step rail, tab or chip bar, preview strip or footer door row by **>= 8 design units** outer edge to outer edge, and a panel's content stays inset inside its own outer frame ([DR-20261225-02](dr-20261225-02)). Fixed bottom chrome stays above the reserved 56-unit bottom band and the safe-area inset ([DR-20261225-15](dr-20261225-15)) | Crushed or touching glyph boxes (a caption under a scoreline, a hint under its own label), colliding columns or rows, a row shorter than the label it paints, a label running past its plate edge, wild uneven gaps, a chip/switch/door label that sits clearly high or low in its plate ([DR-20261203-01](dr-20261203-01)), a text input value, placeholder, caret, search dropdown result row, empty-state note, or single-line non-match row/cell label that sits clearly high or low in its band, or a panel or form sheet whose top or bottom border sits flush against (or almost touches) a header, step rail, tab bar, preview strip, or footer button bar above or below it, including on an editor screen where the dark form sheet meets the step-tab row; fixed text, labels, footers, buttons, doors, HUD controls, bottom action bars, pinned strips, scrollbar tracks or `MORE BELOW` cues inside the reserved 56-unit bottom band; a panel outsets past its content band or screen margin. Exempt: decorative edge handles and scrollbar thumbs, sticky column/table headers designed to sit flush above their rows, modal dim backdrops behind a dialog, and the live match broadcast HUD |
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
| `league-interest-news` | flow | **CONTINUE**, right-hand side |
| `new-league` | flow | **CREATE SEASON** |
| `league-setup` | flow | **SKIP** or **START SEASON**, right-hand side |
| `league-podium` | flow | **NEW SEASON** |
| `quit-confirm` | flow | **QUIT** or **YES** |
| `match-hud` | overlay | none — other rubrics only |
| `match-hud-hidden` | overlay | none — other rubrics only; chrome gone, pitch action present ([DR-20261127-04](dr-20261127-04)) |
| `settings`, `load-league`, `match-report`, `league-system`, `league-stats`, `league-interest`, `league-player-interest`, `league-europe`, `league-conmebol`, `league-cups`, `league-transfers`, `league-jobs`, `league-jobs-pick`, `league-news`, `league-pulse`, `league-rules`, `league-table`, `league-calendar`, `encyclopedia` | browse | **BACK** is acceptable |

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
| `league-setup` | Set up teams of interest | `league_setup_sheet.gd`, `league_setup_view.gd`, `league_setup_confirm.gd`, `interest_board.gd`, … |
| `load-league` | Load League | `league_start_sheet.gd`, `start_board.gd`, `league_save_doors.gd`, … |
| `match-report` | Match / day report | `league_report_sheet.gd`, `report_board.gd`, … |
| `league-podium` | Season podium | `league_podium_*.gd` |
| `league-system` | System sheet | `league_system.gd`, `system_board.gd`, … |
| `league-stats` | Stats sheet | `league_stats_sheet.gd`, `stats_board.gd`, … |
| `league-interest` | Teams of interest | `league_interest_sheet.gd`, `interest_board.gd`, `interest_rows.gd`, … |
| `league-interest-news` | ToI News | `league_interest_news_sheet.gd`, `interest_news_board.gd`, `interest_news_card.gd`, `league_interest_news_view.gd`, … |
| `league-player-interest` | Players of interest | `league_player_interest_sheet.gd`, `interest_sheet.gd`, `interest_board.gd`, … |
| `league-europe` | Europe | `league_europe_*.gd`, `europe_*_board.gd`, … |
| `league-conmebol` | CONMEBOL | `league_conmebol_sheet.gd`, `league_conmebol_view.gd`, `europe_stage_board.gd`, … |
| `league-cups` | Domestic cups | `league_cup*.gd`, `cup_draw_board.gd`, … |
| `league-transfers` | Transfers / deal / war | `league_transfer_sheet.gd`, `market_board.gd`, `league_deal_sheet.gd`, `league_war_sheet.gd`, … |
| `league-news` | News | `league_news_sheet.gd` |
| `league-jobs` | Jobs hub | `league_jobs_sheet.gd`, `league_job_sheet.gd`, `market_board.gd`, `market_board_rows.gd`, … |
| `league-jobs-pick` | Appoint manager | `league_job_pick_sheet.gd`, `league_board_sheet.gd`, `market_board.gd`, … |
| `league-pulse` | World Pulse | `league_pulse_sheet.gd`, `league_pulse_view.gd`, `pulse_board.gd`, `pulse_arc_card.gd`, `pulse_pill.gd`, … |
| `league-rules` | Competition rules and qualification | `league_rules_sheet.gd`, `league_rules_doors.gd`, `rules_board.gd`, … |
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

## Club-colour encyclopedia pages

Club, Player, and Manager encyclopedia pages use a contrast-safe palette derived from the entity's live current club (`color`, `shorts`, `color_light`, `color_dark`) using Godot's `Color.get_luminance()`:

- **Luminance clamp ranges:** `bar` `0.32–0.90`, `ink` `0.48–0.85` (clears 4.5:1 against dark panels), `secondary` `0.28–0.92`, `active` `0.48–0.88`.
- **Header:** 4px top ribbon (`bar`), opaque hero wash (`C_BG` lerped toward `bar` by `0.16`, or `0.08` when `L(primary) > 0.80`), divider (`bar` at 32%), eyebrow (`ink`), two-tone swatch (`bar` + `secondary`: 10x34 desktop, 8x18 compact when >=40px room remains), scrollbar thumb (`bar` at 55%).
- **Body:** summary-only KPI card (`surface` blend `0.08`, 1px border `bar` at `0.28`, 2px `bar` top edge, big values `ink`), section ticks (`ink`) and rules (`bar` at 22%), bars (`bar`), active doors (`active`), sticky table heads (`ink` labels, `wash` pinned background, `bar` at 30% rule), grid titles (`ink`), chart series (`bar`; `NOW` stays gold). Link chips keep their target club's own accent.
- **Neutral fallback & live refresh:** League and Cup pages, free agents, and unemployed/retired managers stay neutral (no ribbon, wash, swatch, or KPI card). Open Club, Player, and Manager pages follow live club changes (transfers, loans, recalls, hiring, sacking, caretaking, retirement, custom-club edits) and refresh on `data` state changes without jumping scroll.

## Related

- [UX home](ux)
- [Evidence](Evidence)
- Process: `docs/pull-requests.md`, `tools/ux_vlm/README.md`
