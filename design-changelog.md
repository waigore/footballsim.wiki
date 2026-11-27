## DR-20261128-01 — The phone's Back key steps back; it never quits the game
- **Change:** The Android Back key — button or swipe — ended the process wherever the player stood, mid-match included, with nothing saved. It was the engine's default: `project.godot` set no `application/config/quit_on_go_back`, and no script answered `NOTIFICATION_WM_GO_BACK_REQUEST`, so Godot's quit applied to every screen. The setting is now off, so the OS hands the press to the game, and `back_press()` in `scripts/main.gd` answers it through new `BackPress` (`scripts/view/back_press.gd`): while any sheet is open — pre-match briefing, encyclopedia, fixture picker, menu/settings/quit confirm, the league season or its held result — the press is handed to that surface as the same `KEY_ESCAPE` step its `BACK` door answers, so it can never reach a step the sheet has no door for; a playing clip is skipped as `S` skips it; otherwise the match's own step out — the menu — opens with `RESUME MATCH` waiting. On the main menu the press raises the `QUIT FOOTBALL SIM?` confirm the QUIT door raises. A 300 ms guard swallows a second delivery, so one gesture is one step and never closes a sheet and then quits. Nothing else moves: the desktop's `Esc`, `Backspace` and `BACK` doors, every hit test and every sheet's grammar are untouched, and no `scripts/platform/**` code was needed. A new unit suite drives the real `main.gd` through the setting, the menu, the picker, settings, the briefing, the encyclopedia, a live match and the guard.
- **Impact:** Presentation / platform parity; `project.godot`; new `scripts/view/back_press.gd`; `scripts/main.gd`, `tests/impact_map.toml`, new `tests/test_back_request.gd`; wiki UX, UX — Main menu, Match screen, League season; issue #368.
- **Record:** [DR-20261128-01](dr-20261128-01)
## DR-20261127-10 — The player page reads his season match by match
- **Change:** A save keeps every goal, assist, card and injury as a `match_event` row, and only the report, the roundup and the goal clips read them — a player page showed a season total and could not say who the goals came against. `LeagueLedger.player_events(player_id, club_id, limit)` groups his rows by fixture (newest first, played only) into the opponent, the venue, the score and his own events in minute order; `WikiPlayerLog` reads it only while `LeagueLedger.bound()` says a save owns the database. New `WikiPlayerLog` (`scripts/ui/wiki_player_log.gd`) builds `IN FOOTBALLSIM · MATCH BY MATCH`, a five-column table (`DATE`, `GW`, `OPPONENT` as `ARS (H)`/`(A)`, `SCORE`, `HIS PART` as `2 GOALS (1 PEN)  ·  BOOKED`, the minutes left to the report) whose rows open the opponent's page, plus `NO GOALS OR CARDS YET` and a note when the ten most recent leave older matches out. A watched match stores no assist row (the engine records goals and cards only), so the log prints only what the save holds. Read-only: no column, no write; a snapshot page is unchanged. A unit suite pins the cells against the save's own rows, the newest-first cap, the empty state and the closed season.
- **Impact:** Presentation over the season's event rows; new `scripts/ui/wiki_player_log.gd`; `scripts/data/league_ledger.gd`, `scripts/ui/wiki_player.gd`, `tests/impact_map.toml`, `tests/test_wiki_player_log.gd`, `tools/ux_vlm/screens.yaml`; wiki UX — Player dashboard, Season.
- **Record:** [DR-20261127-10](dr-20261127-10)
## DR-20261127-09 — The encyclopedia opens the manager, and reads the temper that runs the dugout
- **Change:** Every side is run by a real named manager whose five temperament knobs, lever list and one-line trait drive the dugout — `reactive`/`stubborn` price how readily he answers, `patience` sets the wait between changes, `sub_style` the substitution urge, `risk` his shape gambles — and no screen in the game read any of it: the manager was a name in a header with no door. New `WikiManager` (`scripts/ui/wiki_manager.gd`) builds a manager page: his club, stadium and city, the board the side opens with (`FORMATION`, `MENTALITY` from `Tactics.from_team`, so the page cannot disagree with kick-off), the `TEMPERAMENT` section (five 0–100 bars and his trait), and `PREFERRED LEVERS`. `WikiModel` gains a `MANAGER` kind (`has_page` from the club, crumb label his name) and the club page gains a manager chip under the competition chip as the door. `ManagerData.has_persona()` is the single predicate for "was this temper authored": the 152 snapshot clubs outside the Premier League read the name, the board and `NO TEMPERAMENT RECORDED · THIS CLUB PLAYS THE LEAGUE'S DEFAULT` instead of five flat 50s. Nothing is written; a unit trio pins the page, the honest empty state and the chapter's tap path; `ux_vlm` maps the new script to the encyclopedia screen.
- **Impact:** Presentation over the manager profile; new `scripts/ui/wiki_manager.gd`; `scripts/ui/wiki_model.gd`, `scripts/data/managers.gd`, `tests/test_wiki_model.gd`, `tests/test_wiki_screen.gd`, `tests/test_managers.gd`, `tools/ux_vlm/screens.yaml`; wiki UX, UX — Manager dashboard (new), UX — Team dashboard, Match AI.
- **Record:** [DR-20261127-09](dr-20261127-09)
## DR-20261127-08 — A chance's xG is its goal probability, and the keeper is a fair dice
- **Change:** A team's xG is now the goals its chances were worth. Each chance carries exactly one xG and one shot (a penalty no longer adds its own conversion xG on top of the shot the engine already recorded), and the priced chance is split into a clean finish, a live on-target shot the keeper must save, or a miss, solved from the keeper's own line-save chance so `clean + live · (1 − save) = xG`. Nothing is steered at the keeper, no save is forced (`planned_save` withdrawn), and an unconverted on-target shot keeps residual threat until saved or scored. The tier-2 census hard-gates mean goals against mean displayed xG per side and pooled, plus the blank rate on high-xG sides, each as a 10% target plus a two-sided 95% sampling allowance. On the fixed n=32 grid: pooled 1.45 goals against 1.41 xG (+3.2%), one of 33 sides with xG ≥ 2 blanked.
- **Impact:** `scripts/sim/match_engine_actions.gd`, `match_engine_duels.gd`, `match_engine_rules.gd`, `match_engine_pitch.gd`, `match_engine_squad.gd`, `match_engine.gd` (penalty), `playtests/census/`, `.github/workflows/census.yml`, `tests/test_finishing.gd`, `tests/test_census_stats.gd`, `docs/testing.md`; wiki Open play, Poisson outcome model, Simulation rules; evidence #360.
- **Record:** [DR-20261127-08](dr-20261127-08)
## DR-20261127-07 — A live highlight plays the ring back; it does not re-sim
- **Change:** A live Highlights / Goals only replay restored one `to_dict` snapshot and left the engine ticking, so the clip re-rolled the chance and a goal could drop off the board. `HighlightDirector` now builds the clip from its own snapshot ring (`GoalHighlight.from_snapshots`), and `GoalReplay.open_live` holds the live engine — poses, ball, clock, half, phase, score, events, referee — playing the recorded frames back before releasing the true post-trigger state. The playback layer lets the replay own advancement (no ticks, no fast-forward, no `end_highlight`), a queued goal clip is flushed at the half/full-time break instead of lost, and a live clip paints the score it opened with so the goal stays up. Goals only still opens for scored goals alone.
- **Impact:** Broadcast; `scripts/view/highlight_director.gd`, `scripts/view/goal_replay.gd`, `scripts/view/match_playback.gd`, `scripts/main.gd`, `tests/test_goal_highlights.gd`, `tests/test_match_mode.gd`; wiki UX — Match screen, Match; evidence #364.
- **Record:** [DR-20261127-07](dr-20261127-07)
## DR-20261127-06 — The encyclopedia reads the season's absentees, with the day they are back
- **Change:** The pre-match briefing was the only surface that read `league_absence`, so a club or player page could not answer "who is out, and when is he back?" without opening a briefing. New `WikiAbsence` formats a status from the same rows: one kind pair (`INJ` / `BAN`), then `BACK 5/SEP/2026` through the league's single date form — an injury from `due_on` (falling back to the season day + `days_left`, else the kind alone), a suspension projected from the club's upcoming fixture at `matches_left` (zero-based: the game after the ones he misses), or `BACK AFTER SEASON` when the slate is too short. The club squad table gains a `STATUS` column only while somebody is out and the player summary a `STATUS` item only while that player is out; fit players and snapshot pages show nothing, nothing is written, and `StrongestXI` still skips the same players. No surface prints the hidden day count. A unit pair pins the wording, the empty cases and the XI exclusion; `tools/issue352_shots.gd` shoots both pages on phone and desktop.
- **Impact:** Presentation over the season's availability; new `scripts/ui/wiki_absence.gd`; `scripts/ui/wiki_model.gd`, `tests/test_wiki_season.gd`, `tests/test_wiki_model.gd`, new `tools/issue352_shots.gd`; wiki UX — Team dashboard, UX — Player dashboard, Season, Injuries, Suspensions; evidence #352.
- **Record:** [DR-20261127-06](dr-20261127-06)
## DR-20261127-05 — Type is rasterized at the density it is drawn at
- **Change:** The overlay and the non-match sheets are laid out in a smaller design space and scaled back up by a `CanvasLayer` transform, which the font rasterizer never sees — so every glyph atlas was built at the window's stretch alone (1.2 on a 2400×1080 phone window) and the GPU magnified it by the layer's 2.19, which is the soft type a Galaxy A56 showed on every screen. A new `TypeDensity` reads the window's stretch times the scale of the surface actually on screen and points the viewport's oversampling at that product, re-read once a frame because a sheet opens and closes without a resize. It is capped at 4×, never asks for less than one device pixel per unit, and clears itself at the stock 1.0 path so a desktop window's HUD stays byte-identical. Glyph metrics do not move, so no rect or centred caption shifts. A unit test pins the product, the cap and the metric invariance; `tools/issue337_shots.gd` measures sharpness on the real scene.
- **Impact:** Presentation; new `scripts/ui/type_density.gd`; `scripts/view/match_view.gd`, `scripts/main.gd`, `tests/impact_map.toml`, `tests/test_type_density.gd`, new `tools/issue337_shots.gd`; wiki UX, Visual rubrics; evidence #337.
- **Record:** [DR-20261127-05](dr-20261127-05)
## DR-20261127-04 — Hide HUD clears chrome only; the pitch keeps its action
- **Change:** Hiding the match HUD used to fade the shirt numbers and surnames with the bands, so a cleared broadcast showed a pitch with numbers front of house and none on the players. The pitch's own action is now exempt: kit tokens, shirt numbers, near-ball surnames, the ball and its trail, the focus ring and the named official paint at full strength whether the chrome is up, half-slid or gone. The shared surface's alpha multiplier is retired. Chrome, match-event cards and the never-hiding pill are unchanged. A unit test reads the paint path and a new `match-hud-hidden` UX VLM screen with a `pitch-action` rubric guards the look.
- **Impact:** Broadcast chrome; `scripts/ui/hud.gd`, `scripts/ui/hud_chrome.gd`, `tests/test_hud_toggle.gd`, `tools/ux_vlm/screens.yaml`, `tools/ux_vlm/rubrics.yaml`, `tools/ux_vlm/test_catalogue.py`, new `tools/issue339_shots.gd`; wiki Match screen, Visual rubrics; evidence #339.
- **Record:** [DR-20261127-04](dr-20261127-04)
## DR-20261127-03 — The hub names its page, not the save
- **Change:** The season hub titled itself with the save's name (`LEAGUE 1`) while its list could be showing another competition's fixtures, its caption grew one `GW n` chip per active league, and league headings only appeared on mixed days. The title is now `Today's Fixtures` on every season, in title case; the caption is the day and the ledger (`26/SEP/2026 · 60 OF 380 PLAYED`, plus `FINISHING THE WATCHED MATCH` while a watch settles); the line under the header is the hint alone (pointer verb, or `CONTINUE OPENS THE NEXT WATCH`); every fixture group opens with its league's name and gameweek (`PREMIER LEAGUE · GW 7`), a single-league day included; and a New League opens named `My League Sim` instead of `League 1`. A save already called `League 1` keeps its name.
- **Impact:** `scripts/ui/league_sheet.gd`, `scripts/ui/league_plan_sheet.gd`, `scripts/ui/league_extra.gd`, `scripts/ui/league_start_sheet.gd`, `scripts/ui/league_screen.gd`, `scripts/ui/league_screen_pages.gd`, `tests/test_league_sheets.gd`, `tests/test_league_ui.gd`, new `tools/issue323_shots.gd`; wiki UX — League season.
- **Record:** [DR-20261127-03](dr-20261127-03)
## DR-20261127-02 — A held league result paints the whole control bar dead
- **Change:** At a watched league fixture's whistle the bar painted `PLAY AGAIN` gold with the hint `R` and answered presses, while the held FULL TIME card swallowed every press and every key: `R` did nothing and a click only dismissed the card to the hub (#311). `hud_controls_band.control_specs()` now takes `held` — the scene's own `result_hold`, the flag the card branches on — and marks every door dead at `full_time` under a hold; `controls()` keeps each box and caption, dims it like #276's dead play doors, registers no press, and prints no key hint at all (the card's keys are the season's, not the match's). `hud.gd` skips the never-hiding HUD pill while the hold is up, paints it dimmed and clears the overlay's door list after the bands paint, so a press on the strip falls through to the pitch. A friendly's whistle is untouched: gold `PLAY AGAIN`, live `R`.
- **Impact:** Broadcast chrome; `scripts/ui/hud_controls_band.gd`, `scripts/ui/hud.gd`, `tests/test_hud_chrome.gd`, new `tools/issue311_shots.gd`, `tools/league_result_shots.gd`; wiki Match screen.
- **Record:** [DR-20261127-02](dr-20261127-02)
## DR-20261127-01 — The `marking` instruction sets who a defender picks up, and how far out
- **Change:** `opposition.marking` is documented as a live lever (`zonal` / `man`, "man-marking radius 30 m vs 26 m") and the consumption map hands it to `MatchAI` shape / press / marks, but two defects hid each other: `_assign_marks` sized the pickup radius from `style_of(t)` — the *attacking* side's instruction — while handing the marks to team `1 - t`, and `mark_id` was then never read by anything, so a staged 26–30 m sweep moved no defender at all. `MatchMarking` now owns the band and is asked of the side doing the marking, and `_defence_shape` covers the man it was handed, still inside the block's goal-side and defensive-line guards. The staged sweep now separates the instructions (6 vs 32 marks over 32 cells, 15 cells where the defender ends up elsewhere) and the seed-1000 smoke reads 0-3. The level question belongs to the tier-2 Poisson census.
- **Impact:** Match mechanics; new `scripts/sim/match_marking.gd`; `scripts/sim/match_ai.gd` (`_assign_marks`, `_defence_shape`), `tests/test_tactics.gd`, `tests/impact_map.toml`, `tools/marking_sweep.gd`; wiki Live tactics, Match AI.
- **Record:** [DR-20261127-01](dr-20261127-01)
## DR-20261126-25 — The keeper's KICKING bar sets his long ball
- **Change:** Every club in the seed carries its keeper's five bars (DIV/HAN/KIC/REF/SPD) and the player page draws all five, but `kic` was read by nothing: the weakest boot in the league (49) struck a 59 m goal kick exactly where he aimed it, and so did the strongest (79). `MatchKicking` now reads the rating into both halves of the long ball — reach and truth. On a staged goal-kick sweep the shipped 49–79 band runs 52.0 → 65.4 m against the engine's 59.0 m target, and a boot under the league's mean keeps an average 1.2 m (up to 2.5 m) of line error. The neutral is the shipped starters' mean (64.75), so the league's mean keeper strikes exactly the ball the engine always struck and a true boot draws nothing from the match RNG; the seed-1000 smoke now reads 2-1. The level question belongs to the tier-2 census.
- **Impact:** Match mechanics; new `scripts/sim/match_kicking.gd`; `scripts/sim/match_engine.gd` (`keeper_clear`), `scripts/sim/match_ai_choices.gd` (`_gk_distribute`), `tests/test_kicking.gd`, `tests/impact_map.toml`, `tools/kicking_sweep.gd`; wiki Open play, Match AI.
- **Record:** [DR-20261126-25](dr-20261126-25)
## DR-20261126-24 — The aggression bar sets how hard a side goes into a challenge
- **Change:** Every club in the seed carries its own `aggression` style (0.48–0.62) and the club page draws it as the last of eight tactical-profile bars, but no rule read it: a staged duel sweep returned the same 43% of challenges won and the same foul rate at every level, so every side went in exactly as hard as every other. `MatchContact` now reads the live style into both halves of the duel — the tackle chance leans toward the more aggressive side and the foul chance of a lost challenge leans with it, so the bar buys a trade rather than a free win. The neutral is the shipped clubs' mean (0.535), so no club is systematically asked to change how it plays. Slopes fitted on the staged sweep: the shipped 0.48–0.62 band is worth ~2.8 points of challenge wins (41.8% → 44.6%) and a ~18% higher foul chance on the misses; the whole 0–1 range is 34% → 50% wins. A match is chaotic, so individual scorelines move (the seed-1000 smoke now reads 3-3); the level question belongs to the tier-2 Poisson census.
- **Impact:** Match mechanics; new `scripts/sim/match_contact.gd`; `scripts/sim/match_engine_duels.gd`, `tests/test_match_contact.gd`, `tests/impact_map.toml`, `tools/aggression_sweep.gd`; wiki Live tactics, Match AI.
- **Record:** [DR-20261126-24](dr-20261126-24)
## DR-20261126-23 — The manager's patience sets how long he waits between changes
- **Change:** The manager profile's `patience` — documented since DR-20261122-05 as "how long he waits between tactical changes" and shipped distinct per club (0.40–0.66) — was read by nothing: every side waited the same flat seven minutes. `MatchCadence.tactics_gap` now stretches the law's floor by the profile, in its own pure module beside `MatchRestarts` (`MatchManager` was at the P3 method ceiling). The neutral value (0.52) sits exactly on the 420 s floor, so every club at or below neutral keeps the shipped wait and the seed-1000 smoke is bit-identical; patience below neutral buys nothing because the law forbids acting sooner. Above neutral a patient hand waits ~600 s. The slope was fitted by replaying the managers suite's seeded timelines per club: 2.16 changes a side at 0.40 down to 1.69 at 0.66, league mean 2.06, inside the product's 2–3 band (a steeper slope measured 1.36 and was rejected).
- **Impact:** Match mechanics; new `scripts/sim/match_cadence.gd`; `scripts/sim/match_manager.gd`, `tests/test_managers.gd`, `tests/impact_map.toml`, `tools/patience_clubs.gd`; wiki Match AI.
- **Record:** [DR-20261126-23](dr-20261126-23)
## DR-20261126-22 — The crossing lever chooses the cross as well as its error
- **Change:** The `crossing` lever now sets a side's **preference** for the cross, which the wiki already promised beside its accuracy. `MatchAIPlanning.cross_pull` reads the live style (`BASE + crossing · SPAN`) into the pass score every other ball is ranked by; at the league's default 0.5 it is exactly the flat 0.28 the score used to carry, so a default side plays the match it always played. The slope is fitted to the shipped clubs' own 0.48–0.60 spread, measured on a 375-cell staged wide-carrier sweep (2 cells changed the chosen ball at a flat pull, 91 at this slope). The accuracy half stays where it was in `pass_ball`.
- **Impact:** Match mechanics; `scripts/sim/match_ai_choices.gd`; `test_match_ai_choices.gd`; wiki Live tactics; evidence #300.
- **Record:** [DR-20261126-22](dr-20261126-22)
## DR-20261126-20 — The whistle ends the broadcast's live chrome
- **Change:** A finished match's play-state line reads `FULL TIME · MATCH OVER` instead of `HIGHLIGHTS · LIVE`, and `PAUSE`, the speed door and `SKIP` keep their boxes but stop answering (a press falls through, their keys are inert). The restart door becomes `PLAY AGAIN` in gold and still restarts; `MENU`, `LEAGUE`, `CAMERA`, the mode door and `TEAMS` still work, the simulating chip is suppressed and the ticker keeps its whistle line.
- **Impact:** UX — Match screen; `hud_roster_band.gd`, `hud_controls_band.gd`, `hud_top_band.gd`, `hud_commentary.gd`, `hud.gd`, `view/match_input.gd`; `test_hud_chrome.gd`, `test_match_mode.gd`, `test_match_input.gd`; capture `tools/issue276_shots.gd`; evidence #276; issue #276.
- **Record:** [DR-20261126-20](dr-20261126-20)
## DR-20261126-19 — A waiting match makes Resume the gold door
- **Change:** With a match waiting behind the menu, `RESUME MATCH` now leads the door column, takes the gold and the footer's advertised `ENTER`; `START SIM` follows it with `T`, the broadcast's own teams key, so no door is pointer-only. The confirm key resolves to `MenuScreen.primary_id(has_match)` and then takes the same click path a pointer does, so the key the sheet prints is the key that continues what the player was doing. A cold start is unchanged.
- **Impact:** UX — Main menu, UX; `scripts/ui/menu_screen.gd`, `scripts/ui/app_shell.gd`, `tests/test_menu_nav.gd`; capture `tools/issue277_shots.gd`; evidence #277; issue #277.
- **Record:** [DR-20261126-19](dr-20261126-19)
## DR-20261126-18 — The New League wizard groups by country and cascades
- **Change:** The New League sheet lists England, Spain and Germany under country headings with one toggle per league instead of a flat grid (and no fused `GERMAN FOOTBALL` chip). Turning a league on selects every league above it in its country; turning one off clears it and every league below it; the last selected league can never be turned off. Season creation closes a lower tier over its chain the same way.
- **Impact:** UX — League season; `league_start_sheet.gd`, `league_wizard_actions.gd`, `league_chrome.gd`, `league_season.gd`; `test_league_sheets.gd`; wiki ux/league-season; evidence #261; issue #261.
- **Record:** [DR-20261126-18](dr-20261126-18)
## DR-20261126-17 — The English pyramid is one graph with real play-offs
- **Change:** The seed ships the English pyramid (Championship, League One, League Two, National League — 24 clubs and a 46-round calendar each) beside the Premier League, and `LeagueTiers` makes the chains one graph. Each tier's `league_rules` row carries its place bands and a `playoff_format`; `LeaguePlayoffs` settles the 2026/27 brackets (six-team, four-team, National League ladder) from the save seed with extra time and penalties, and `LeaguePyramid` swaps memberships across every adjacent active pair. The deepest tier keeps its drop, no second season starts, and the settled end is stamped in the save so a reopened season reads the same brackets.
- **Impact:** Season; new `league_tiers.gd`, `league_playoffs.gd`, `league_pyramid.gd`, `league_shootout.gd`; `league_rules.gd`, `league_season.gd`, `league_season_summary.gd`, `league_promotion.gd`, `league_relegation.gd`, `league_book.gd`, `league_table_chrome.gd`, `fixture_calendar.gd`, `tools/pl_snapshot.py`, `data/`; new `test_english_pyramid.gd`; wiki Season; evidence #259/#260; issues #258, #259, #260.
- **Record:** [DR-20261126-17](dr-20261126-17)
## DR-20261126-16 — The picker chooses whether a friendly must be won
- **Change:** The fixture picker gains two chips under the club cards, `ALLOW DRAW` (default) and `EXTRA TIME & PENS`; the choice rides that kick-off only and makes the engine require a winner, so a level friendly plays extra time and a shootout while `SKIP` fast-forwards the same engine.
- **Impact:** Fixture picker, match start; `team_select.gd`, `league_chrome.gd`, `fixture_sheet.gd`; UX match screen; evidence #249; issue #249.
- **Record:** [DR-20261126-16](dr-20261126-16)

## DR-20261126-15 — German football is one control, and fixtures keep a published order
- **Change:** The wizard folds Bundesliga + 2. Bundesliga into one `GERMAN FOOTBALL` control, and a save orders its competitions canonically (PL, LL, BL, BL2) whatever the pick order, so fixtures, hub groups and the podium read the same way; the Relegation prints on the podium under the promoting tier.
- **Impact:** Season setup and hub order; `league_start_sheet.gd`, `league_wizard_actions.gd`, `league_season.gd`; Season and UX league-season pages; evidence #241; issue #241.
- **Record:** [DR-20261126-15](dr-20261126-15)

## DR-20261126-14 — The Relegation decides who belongs in which German tier
- **Change:** Each competition now carries its own size and linked-tier places, so the Bundesliga is 18 clubs / 34 matchdays with 4/1/1 Europe, two direct relegation places and a Relegation 16th, while the 2. Bundesliga adds two promotion places, a Relegation third and two drops with no Europe. A save running both tiers plays the tie over two legs (no away goals, penalties from the season seed), then applies the movers to `competition_member` and `club.competition_id` once; the played ledger stays in the competition it was played in, and no second season starts. Table bands read `UP` / `PLO` / `REL`, and the podium paints a promotion block, the top tier's European places and one Relegation line.
- **Impact:** Season mechanics, data, league UI; `league_rules.gd`, new `league_relegation.gd` and `league_promotion.gd`, `league_season_summary.gd`, `pl_repository.gd`, `pl_competitions.gd`, `league_book.gd`, `league_chrome.gd`; new `test_german_relegation.gd`; wiki [Season](season); evidence #240; issue #240.
- **Record:** [DR-20261126-14](dr-20261126-14)

## DR-20261126-13 — The German pair ships in the same snapshot as England and Spain
- **Change:** The Bundesliga (`BL`) and 2. Bundesliga (`BL2`) join the shipped seed from ESPN `ger.1` / `ger.2` for 2026-27: 18 clubs and squads each, real managers and grounds, mid-season tables, 306 fixtures apiece and player season lines, with `BL-` / `BL2-` ids. The snapshot tool sizes a competition from its own template (20 or 18 clubs, `clubs × (clubs-1)` fixtures) instead of one 20-club assumption, keeps per-competition abbreviation aliases (Bayern is `FCB`, not ESPN's `MUN`), and reads managers from the shipped set because ESPN's coach field is stale. `db_version` 6 → 7; German auto-sim reuses the PL scoring envelope.
- **Impact:** Data, season mechanics; `tools/pl_snapshot.py`, `data/pl_snapshot.json`, `data/pl_seed.sqlite`, `league_rules.gd`; new `test_german_season.gd` plus seed/competition/picker/wizard/save suites; wiki [Season](season); evidence #239; issue #239.
- **Record:** [DR-20261126-13](dr-20261126-13)

## DR-20261126-12 — Extra time and penalties settle a tie that must be won
- **Change:** A competition that cannot end level sets `requires_winner` on the match engine. A level second half then plays two 15-minute extra periods and, if still level, a best-of-five shootout with sudden death. The match score stays the 120-minute score, the shootout has its own tally and winner, and every period and kick draws from the match RNG so a seed settles the same tie. The broadcast reads `EXTRA TIME` and `PENALTIES`, the full-time card adds `PENS 4 – 3`, and a leftover watch plays the whole thing without a freeze.
- **Impact:** Match mechanics, broadcast cards, clock; `match_engine_decider.gd`, `match_engine_clock.gd`, `hud_banners_band.gd`, `hud_top_band.gd`, `commentary_extra_time.gd`; wiki [Match](match); evidence #238; issue #238.
- **Record:** [DR-20261126-12](dr-20261126-12)

## DR-20261126-11 — A hidden HUD's card is the door it names
- **Change:** With `MATCH HUD` off, a phone's full-time card no longer promises a `RESTART` door that left with the control bar: it reads `TAP THE CARD TO PLAY AGAIN` and the whole card answers the tap, while a shown bar still reads `TAP RESTART TO PLAY AGAIN` and the desktop keeps `PRESS R TO PLAY AGAIN`. A held league result keeps its tap to the season, a squeezed card with no hint takes no press, and the `SHOW HUD` pill is registered before every band so no card can take the way back. The paused banner carries `RESUME` on a hidden chrome for the same reason, and the Settings row's caption now says what the switch's `ON` does (`ON SHOWS THE BARS · SCORE AND MATCH CARDS STAY`).
- **Impact:** UX — Match screen, UX — Settings; `hud_banners_band.gd`, `hud.gd`, `settings_screen.gd`; `test_hud_chrome.gd`, `test_hud_toggle.gd`; new `tools/issue202_shots.gd`; evidence #202; issue #202.
- **Record:** [DR-20261126-11](dr-20261126-11)

## DR-20261126-10 — One save, many active competitions
- **Change:** A save now carries an active-competition set (`save_competition`) and runs one shared date clock over every active league at once. The seed ships the Premier League and La Liga with namespaced ids; `league_rules`, `league_fixture`, `league_table` and `league_player_stat` carry `competition_id`, each competition copies its own rules at creation, and old PL-only saves migrate on open. Continue settles all due fixtures across actives; the podium waits for the last league and reads one section each. New League gains league toggles, the hub groups fixtures by league and drops its side table, TABLES gains per-league tabs, the calendar marks which league plays, STATS gains league/month/team filters and goals/assists leaders, the load list badges actives, and the picker mixes leagues for cross-league friendlies. Poisson means are per competition.
- **Impact:** Season mechanics, snapshot tool, save schema, league UI, picker/match presentation, encyclopedia season blocks, docs; `tools/pl_snapshot.py`, `data/pl_snapshot.json`, `data/pl_seed.sqlite`, `pl_repository.gd`, `pl_competitions.gd`, `league_rules.gd`, `league_save*.gd`, `fixture_calendar.gd`, `league_planner.gd`, `poisson_model.gd`, `strongest_xi.gd`, `team_select.gd`, `league_*.gd`, `wiki_model.gd`, `wiki_ledger.gd`; new `test_multi_league.gd`, `test_multi_ui.gd`, `test_pl_competitions.gd`; issues #185–#191.
- **Record:** [DR-20261126-10](dr-20261126-10)

## DR-20261126-09 — A painted name field asks the platform for the keyboard
- **Change:** The wizard's save name, the System sheet's Save As name and the shortlist's search are painted text on a sheet, not `LineEdit` nodes, so a touch player tapped them and no keyboard ever came. A field press now asks `SoftKeyboard` — the one place `DisplayServer`'s virtual keyboard is called, so no sheet branches on the OS — to raise the keyboard on the text the field already holds, and `LeagueFieldFocus` keeps it there: a repaint leaves the IME alone; a press elsewhere, BACK, the wiki cover, a broadcast or leaving the pose puts it away; a field pressed again after the player dismissed the keyboard themselves raises it again. Both typing paths (a keycode, a soft keyboard's character) end in `LeagueTextField.type_char`, and a field paints its caret only while it owns the keyboard. `SAVE AS` no longer answers `Unknown action.`
- **Impact:** UX — League season; new `scripts/platform/soft_keyboard.gd`, new `scripts/ui/league_field_focus.gd`; `league_text_field.gd`, `league_screen.gd`, `league_doors.gd`, `league_view.gd`, `league_system_actions.gd`, `league_start_sheet.gd`, `league_system.gd`, `league_extra.gd`, `league_host.gd`, `sheet_pointer.gd`; new `test_league_text_fields.gd`; evidence #201; issue #201.
- **Record:** [DR-20261126-09](dr-20261126-09)

## DR-20261126-08 — The chance quality reads how open the fixture is
- **Change:** Both sides' finishing multiplier is scaled by the model's openness — its λ total over the league baselines (`PoissonModel.side_exponents`) — so a tight fixture prices every chance lower and an open one higher. The constants are refitted on the census: `XG_SCALE` 0.335 → 0.50, `XG_CONTEST_ELASTICITY` 0.78 → 0.13, venue premium still zero. `PoissonModel` is untouched.
- **Impact:** match-outcomes; `match_engine_squad.gd`, `test_finishing.gd` (`_openness`, the fixture-term case, the canonical chance's band); wiki poisson-model; evidence/issue-192; issue #192.
- **Record:** [DR-20261126-08](dr-20261126-06)
## DR-20261126-07 — The keeper dives on a carrier who has broken through
- **Change:** A keeper within 2.1 m of a carrier inside a 3 m window at his own goal line now dives on the ball while the carrier still has it; handling decides hold or parry. A carrier the keeper cannot reach still walks the ball in and it is a goal. No dice are added — the walk-in was never a shot, so no xG is paid for it and no second roll is taken.
- **Impact:** match-outcomes; `match_engine_play.gd` (the dive and its constants), `test_attributes.gd` (the dive on a carrier, and the walk-in it must still allow); issue #192.
- **Record:** [DR-20261126-07](dr-20261126-07)
## DR-20261126-06 — One match names one competition
- **Change:** A match's competition is resolved once, when the match starts (`MatchBilling`): a league Watch binds the home club's own competition and matchday from the file, a picker match binds a friendly with no league and no round. The briefing's caption, its desk blurb, the broadcast's fixture panel and the opening team sheet all print that one binding, so a single match no longer reads `FRIENDLY` on the briefing and `PREMIER LEAGUE` on the broadcast. A friendly's blurb announces no matchday and no table, and a friendly derby promises bragging rights rather than three points. The picker's footer ("20 CLUBS") and every chrome league name come from the file instead of a literal. Table places read as real ordinals (`1st`, `2nd`, `3rd`, `11th`, `21st`), caps (`2ND`) on the club strip.
- **Impact:** UX — Pre-match, UX — Match screen; new `scripts/data/match_billing.gd`; `pl_repository.gd`, `pre_match_model.gd`, `pre_match_copy.gd`, `pre_match.gd`, `hud_top_band.gd`, `hud_banners_band.gd`, `hud.gd`, `league_host.gd`, `fixture_sheet.gd`, `team_select.gd`, `main.gd`; `test_pre_match.gd`, `test_hud_chrome.gd`, `tests/impact_map.toml`; evidence #209; issues #209, #207.
- **Record:** [DR-20261126-06](dr-20261126-06)

## DR-20261126-05 — A phone's rows and the drawer door are thumb-sized
- **Change:** A touch sheet lays the table's club rows at 49 design units (48 of hit area plus the sheet's one-unit divider) and its column band as a 48-unit handhold, so a header press is aimable and a fingertip no longer covers two clubs; the desktop table keeps its 22-unit pitch and one-line caption, unchanged. The pose carries the device (`view["touch"]`), so layout and hit test cannot disagree. The left panel's drawer handle becomes a labelled 48-unit `NAV` square set inboard of Android's gesture strip on touch; a desktop keeps the tall edge sliver, which a mouse finds and which covers no club row. A phone now shows fewer clubs per screen and scrolls, as a long division already did.
- **Impact:** UX — League season; new `league_table_head.gd`, `league_table_view.gd`, `league_panel.gd`, `league_screen.gd`, `league_view.gd`; new `test_league_touch_targets.gd`, new `tools/league_touch_shots.gd`; evidence #204; issue #204.
- **Record:** [DR-20261126-05](dr-20261126-05)

## DR-20261126-04 — The main menu's title block yields to its doors
- **Change:** The wordmark, its tagline and the door column are placed by one `MenuScreen.layout` instead of two independent offsets, so a phone's `START SIM` panel can no longer climb over the title (#199). The doors keep their 44-unit tap height first; the title is then lifted into the band above the column, the tagline dropped, the wordmark stepped down a 96 → 32 ladder, and only a window shorter than any handset keeps its doors and drops the wordmark. The tagline now reads on a landscape handset with five or six doors, and the wordmark never paints past the sheet's right edge, so a portrait window shows a smaller one.
- **Impact:** UX — Main menu; `scripts/ui/menu_screen.gd`, `tests/test_menu_nav.gd`; evidence #199; issue #199.
- **Record:** [DR-20261126-04](dr-20261126-04)

## DR-20261126-03 — A real-fixture gameweek is the weekend it was played on
- **Change:** `FixtureCalendar.real_rows` stops rebuilding the 38 rounds from the pairings (circle-method decomposition, ordered by mean date) and reads the gameweek off the snapshot's dates instead. A new `date_rounds(rows, per_round)` walks the rows by date, a whole date joins one round, and a round closes when it would pass ten games or when a club on the date already plays in it. The opening weekend is gameweek one, every date carries one gameweek, no round is wider than three days, and the round number only moves forward with the clock. Generated mode is untouched.
- **Impact:** Season — fixtures (real mode); `scripts/sim/fixture_calendar.gd`; `test_fixture_calendar.gd`; issue #206.
- **Record:** [DR-20261126-03](dr-20261126-03)

## DR-20261126-02 — The finishing multiplier is refitted to the PL-envelope λ
- **Change:** The finishing calibration is refitted to the model's new λ: `XG_SCALE` 0.43 → 0.335, `XG_CONTEST_ELASTICITY` 0.95 → 0.78 and `XG_HOME_EDGE` 0.02 → 0.0. The level moves onto the PL-envelope λ, the contest multiplier carries only the part of the rating gradient the engine's chance creation does not, and the venue premium is no longer charged twice (creation already gives the home side better positions). No creation, movement or AI constant moved and `PoissonModel` is untouched, so watched matches keep their shot rhythm while a chance is worth what the model says. Tests pin the level at a canonical chance for both anchors and prove an even fixture carries no pricing edge.
- **Impact:** Match (finishing calibration); `match_engine_core.gd`; `test_finishing.gd`; evidence #192; issue #192 (parent #172).
- **Record:** [DR-20261126-02](dr-20261126-02)

## DR-20261126-01 — The encyclopedia's hubs are per competition
- **Change:** The league hub is one competition's page, built from the `competition` row the database carries (title, season, club count, id) instead of a hard-coded "Premier League / 20 CLUBS / LEAGUE". Its table, scorers, club index, results and upcoming reads are competition-scoped; the live-season overlay answers only for a competition the save is playing. A new competition index sits at the top of the hub — the league being read is a gold badge, every other competition is a chip that opens its own hub — and club/player pages carry a chip back to their competition. The crumb names the league. The shipped one-league seed reads as before with the competition named.
- **Impact:** UX — League dashboard; new `pl_competitions.gd`, new `wiki_competitions.gd`, `pl_repository.gd`, `wiki_model.gd`, impact map; new `test_pl_competitions.gd` (builds a second competition and proves two hubs); issue #190 (parent #185).
- **Record:** [DR-20261126-01](dr-20261126-01)
## DR-20261125-21 — The load list keeps every save, and deleting asks first
- **Change:** The Load League sheet lays out every named save and scrolls a library longer than the window, instead of stopping after the seventh row. The row's `X` now raises `DELETE SAVE?` over the list — the save's name, `DELETE` / `CANCEL` — and only that answer removes the file; `CANCEL`, `Esc`, `Backspace` and `BACK` put the question away, `Enter` answers DELETE, and the dialog swallows presses, scroll and keys behind it.
- **Impact:** UX — League season (load row, actions, states); `league_sheet.gd`, new `league_delete.gd`, `league_overlay.gd`, `league_screen.gd`, `league_doors.gd`; `test_league_doors.gd`, `test_league_sheets.gd`, `test_league_ui.gd`.
- **Record:** [DR-20261125-21](dr-20261125-21)
## DR-20261125-20 — Goals only: the third match view
- **Change:** The broadcast gains a third view. `H` and the bar's mode door cycle Highlights → Goals only → Full Match (the door printing the view it is on), and Goals only rewinds on scored goals alone — converted penalties and own goals included — fast-forwarding every shot, corner, card and missed penalty at the Highlights rate. The choice is saved to `ui/match_mode` and restored on launch; the Settings sheet gains a `MATCH VIEW` row of three 44-unit segments (with `1`/`2`/`3` on desktop), its card grown and made to fit a short design space. The simulating chip reads `NEXT GOAL`, the status line `GOALS ONLY · SIMMING 24x` / `· LIVE`, and report clips are still cut for every goal in either replay mode.
- **Impact:** UX — Match screen, UX — Settings, UX; `prefs.gd`, `highlight_director.gd`, `match_view.gd`, `main.gd`, `hud_controls_band.gd`, `hud_roster_band.gd`, `hud_top_band.gd`, `hud_commentary.gd`, `settings_screen.gd`, `app_shell.gd`, `menu_host.gd`; new `test_match_mode.gd`, new `tools/match_mode_shots.gd`; issues #164/#165/#166.
- **Record:** [DR-20261125-20](dr-20261125-20)
## DR-20261125-19 — Poisson λ is fitted to the last-10 PL scoring envelope
- **Change:** Poisson baselines and elasticities now fit the last-10 Premier League scoring bands (2015-16 … 2024-25) instead of the physics census: `HOME_XG` 1.65 → 1.35, `AWAY_XG` 1.45 → 1.16, both elasticities 1.15 → 0.98, `RHO` −0.10 → +0.08 so the sampled 1X2 stays on the pre-tune mix. A checked-in envelope (`data/pl_scoring_envelope.json`), a headless λ-audit + Monte Carlo tool (`tools/poisson_calibrate.gd`, ~0.6 s for 20 fixed-seed seasons) and a tier-1 gate replace "does it look right" tuning.
- **Impact:** Poisson outcome model; `poisson_model.gd`, new `data/pl_scoring_envelope.json`, new `tools/poisson_calibration.gd` and `tools/poisson_calibrate.gd`, `docs/data.md`; `test_poisson_model.gd`; issues #172–#175; physics census retune is a separate follow-up.
- **Record:** [DR-20261125-19](dr-20261125-19)

## DR-20261125-18 — BACK is the season's own page history
- **Change:** BACK / Esc / Backspace walk a session-only page history inside the season (cap 30, oldest dropped), restoring the previous page's pose, day and scroll. At the root BACK is dimmed and does nothing; only System → MAIN MENU leaves the season and clears the trail.
- **Impact:** UX — League season (exits, chrome, flow, actions, states); `league_nav_stack.gd` (new), `league_screen.gd`, `league_doors.gd`, `league_system_actions.gd`, `ui_chrome.gd`; `test_league_nav_stack.gd` (new) and the door/panel suites; issue #169.
- **Record:** [DR-20261125-18](dr-20261125-18)

## DR-20261125-17 — A fixture reads as two teams, not a run
- **Change:** Results print both clubs in full and put each side's goals, cards and injuries in a column under its own name, minute-ordered and icon-marked; assists ride the goal line in brackets, an own goal is credited to the side that gained it and marked `(OG)`, and an empty list prints no filler. Abbreviations stay on the league table only.
- **Impact:** UX — League season (hub, table, calendar, roundup, report, states); `league_roundup.gd`, `league_block.gd` (new), `league_marks.gd` (new), `league_report_sheet.gd` (new), `league_sheet.gd`, `league_book.gd`, `league_table_view.gd`, `league_report.gd`; `test_league_sheets.gd`; issue #168.
- **Record:** [DR-20261125-17](dr-20261125-17)

## DR-20261125-16 — An auto report can show a penalty
- **Change:** A calibrated share of an `AUTO` fixture's synthetic goals is tagged as a converted penalty — about one goal in eight, matching the physics engine's own share of goals from spot kicks. A penalty row carries no assist, and the match report and the day's roundup mark it on the scorer's name (`V. Gyökeres (PEN)`), the shape the HUD gives an own goal. The auto clip of a tagged penalty is a spot kick: the taker alone over the ball, the keeper on his line, everyone else outside the area, one strike instead of a pass. The scoreline never moves — Poisson `sample()` stays the only source of goals — and watched matches keep the engine's real events. The tag is saved with the event and the clip, so a reopened report keeps its mark.
- **Impact:** Season (synthetic reports, goal clips), Poisson outcome model, Design Records, Design Changelog, Evidence #171; `match_events.gd`, `league_roundup.gd`, `league_book.gd`, `league_highlights.gd`, `league_clips.gd`, `league_report.gd`, `league_save.gd`, `goal_highlight.gd`, `commentary.gd`, `goal_vignette.gd`; `test_league_rules.gd`, `test_league_sheets.gd`, `test_league_save.gd`, `test_goal_highlights.gd`; issue #171.
- **Record:** [DR-20261125-16](dr-20261125-16)

## DR-20261125-15 — Auto report clips are simulated, not posed
- **Change:** An `AUTO` fixture's report ▶ no longer plays a posed pack. A ten-second physics vignette simulates the chance — bodies steer with acceleration and a pace cap, the ball is dribbled, passed and struck with the engine's gravity, drag, swerve and bounce, and the keeper dives on a seeded reaction delay. Only the run, pass, aim, corner and delay come from the clip seed; the strike is solved against the flight it is then flown through, so the chance always ends with the report's scorer, assist and minute, and the clip's clock reads that minute at the crossing. `WATCH` clips still play the live capture. The match report also takes the league's header chrome: `BACK` top-left, no bottom bar.
- **Impact:** Season (goal clips), UX — League season (report row, clip state); new `goal_vignette.gd`, plus `goal_highlight.gd`, `league_highlights.gd`, `league_book.gd`, `league_extra.gd`; `test_goal_highlights.gd`, `test_league_sheets.gd`; issue #162.
- **Record:** [DR-20261125-15](dr-20261125-15)

## DR-20261125-14 — The briefing before kick-off, and a season that keeps its absentees
- **Change:** Every watched league match and every single-match KICK OFF opens a pre-match briefing: both expected elevens on their own pitches (numbers, surnames, gold armband), an `OUT` list per side, one template manager quote each and a short desk blurb, then `CONTINUE`/`KICK OFF`, `SKIP` or a 10 s auto-advance; `BACK`/`Esc` leaves without starting. The season now keeps availability: injuries are graded (knock → severe) with hidden days and a recovery rate that settles on each month tick, the auto path synthesises injuries at the engine's rate, and cards become PL 2026-27 bans (5 by MD19, 10 by MD32, 15, straight and second yellows). The strongest XI skips anyone ruled out.
- **Impact:** Injuries (season carryover), new Suspensions, Season (Availability, save tables, lineups), UX (screen map, flows), new UX — Pre-match, UX — League season, Simulation rules; new `season_availability.gd`/`league_settle.gd`/`pre_match_*.gd`, plus `match_events.gd`, `strongest_xi.gd`, `league_season.gd`, `league_save.gd`, `league_host.gd`, `fixture_sheet.gd`, `match_input.gd`, `main.gd`; new `test_season_availability.gd`, `test_pre_match.gd`; issues #154–#157.
- **Record:** [DR-20261125-14](dr-20261125-14)

## DR-20261125-13 — The match HUD hides; the score stays
- **Change:** The match overlay can hide its chrome with a short slide — the fixture panel, stats, manager card, commentary ticker, play-state line, control bar and player dossier leave, while the scoreboard, goal card, half/full-time card, intro sheet, paused banner and the replay/simulating flags stay. A discreet `HIDE HUD` / `SHOW HUD` pill above the ticker never moves, `U` does the same, and the choice is saved to `user://prefs.cfg` and mirrored by a **MATCH HUD** switch on the Settings sheet. A phone opens a match in follow camera; the desktop still opens wide.
- **Impact:** UX — Match screen, UX — Settings, UX; `prefs.gd`, `hud_layout.gd`, `hud.gd`, `hud_chrome.gd`, `settings_screen.gd`, `app_shell.gd`, `menu_host.gd`, `match_input.gd`, `match_view.gd`, `main.gd`; new `test_hud_toggle.gd`; issue #158.
- **Record:** [DR-20261125-13](dr-20261125-13)

## DR-20261125-12 — A held club name is the shortlist's own door
- **Change:** Holding a club name — long-press on touch, click-and-hold with a mouse — raises one Teams of Interest card under the finger: it names the club, states the rule and carries `FOLLOW <ABBR>` / `STOP FOLLOWING <ABBR>`. A short tap keeps the press it always ran, a drag scrolls instead, and with no league save open a hold is an ordinary press. Followed names print gold on every surface that prints a club: hub rows, side table, both table readings, calendar lines, report and roundup lines, encyclopedia league rows and club chips, picker cards and the match scoreboard.
- **Impact:** UX — League season (flow, actions, states), UX — Match screen, UX — Team dashboard, UX, Season; new `interest_press.gd`/`interest_menu.gd`/`interest_hold.gd`/`interest_layer.gd`/`interest_names.gd`, plus `sheet_pointer.gd`, the league sheets and screen, the wiki body/model/screen, the picker, the overlay and the input router; new `test_interest_long_press.gd`; issue #107.
- **Record:** [DR-20261125-12](dr-20261125-12)

## DR-20261125-11 — The shape pass shares one ball path
- **Change:** Every shape tick, both sides ask who reaches the ball first for all eleven outfielders. The ball does not move inside a pass, so the predicted path is walked **once** and shared: `PitchQueries.ball_trajectory()` returns the sample points and their times, and `reach_time_on` / `intercept_on` read them. The per-player `ball_reach_time` / `intercept_point` remain as wrappers, so other callers keep their answers. The defensive line is read once per side per pass and handed to that side's backs; it is not cached across ticks, because bodies move between passes.
- **Impact:** Match AI (the shape pass's shared read); `pitch_queries.gd`, `match_ai.gd`; new `test_pitch_queries.gd` (pins every read against the per-player walk it replaced); impact map gains a `pitch_queries` domain. Behaviour identical: three seeded full matches fingerprint exactly.
- **Record:** [DR-20261125-11](dr-20261125-11)

## DR-20261125-10 — The club page reads the season ahead
- **Change:** A club's `RESULTS` are the games already played — an unplayed fixture never renders as a `0 – 0` result — and `NEXT FIXTURES` lists the games still to come, soonest first, from the open season's clock or the snapshot's remaining schedule: one row per fixture with its date, gameweek and `HOME v AWAY`, each row opening the opponent. A club with nothing left says so (`NO FIXTURES LEFT · THE SEASON IS COMPLETE`).
- **Impact:** UX — Team dashboard (Results, Next fixtures, Actions, States), Season (the encyclopedia reading); `pl_repository.gd` (`fixtures` results-only, new `upcoming`), `league_ledger.gd` (season `upcoming`), `wiki_model.gd`; new `test_wiki_upcoming.gd`; impact map.
- **Record:** [DR-20261125-10](dr-20261125-10)

## DR-20261125-09 — Teams of Interest: a followed club's games stay on Watch
- **Change:** A season save keeps a shortlist of clubs (`league_interest`); every unplayed fixture involving one is forced onto Watch and the clock holds for it, and unmarking returns those fixtures to Auto unless the opponent is still followed. Marking is a `FOLLOW`/`FOLLOWING` door on the club's team page while a season is open, and a followed club's name is gold on the hub's fixture rows, the hub's side table and both table readings; a followed game's chip reads `FOLLOWED` and carries no switch.
- **Impact:** Season (Teams of Interest); UX — League season (gold names, the FOLLOWED chip), UX — Team dashboard (the follow door); `league_interest.gd`, `league_planner.gd`, `league_save.gd`/`league_record.gd`, `league_season.gd`, `wiki_interest.gd`, `wiki_screen.gd`/`wiki_host.gd`, `league_sheet.gd`/`league_table_view.gd`/`league_view.gd`; league-interest, wiki-interest, league-season and league-sheet suites; issue #104.
- **Record:** [DR-20261125-09](dr-20261125-09)

## DR-20261125-08 — The encyclopedia reads the season you are in
- **Change:** While a season save is open, the league, club and player pages read the save for every Footballsim reading — standings, latest results, scorer charts and each player's season line (apps, goals, assists, cards) — and label them `SEASON`; the real-world snapshot keeps its own `SNAPSHOT` sections. Without a save the pages are unchanged, and a page with nothing played yet says so instead of drawing an empty table.
- **Impact:** Season (the encyclopedia reading), UX — League/Team/Player dashboards; `league_ledger.gd`, `pl_repository.gd`, `wiki_ledger.gd`, `wiki_model.gd`, `league_season.gd`; wiki-season, wiki-model and pl-stats suites.
- **Record:** [DR-20261125-08](dr-20261125-08)

## DR-20261125-07 — The roundup names the club on every scorer
- **Change:** Every goal on a roundup row reads `ABBR MIN' NAME` — the whistle card's club-prefixed grammar — in minute order across both sides, and a run longer than the fixed row counts the goals it cannot list (`+n`) instead of overrunning the card or dropping them silently.
- **Impact:** UX — League season (Roundup); `league_roundup.gd` (the run and its fit), `league_book.gd` (the row), league-sheet suite; issue #125.
- **Record:** [DR-20261125-07](dr-20261125-07)

## DR-20261125-06 — A confirmation draws over the sheet that raised it
- **Change:** While the quit confirmation is the sheet on screen, the menu shell stacks above the season surface and takes input before it, so `QUIT` from a season sheet raises a dialog that `Esc`, `CANCEL` and `QUIT` all answer; cancelling returns to that sheet with the season intact and the shell drops back under it. No other shell sheet changes its place.
- **Impact:** UX (Modals), UX — League season (System states); `menu_host.gd`, `app_shell.gd`; league-system and menu-navigation suites; issue #123.
- **Record:** [DR-20261125-06](dr-20261125-06)

## DR-20261125-05 — The non-match caption floor is ten design units
- **Change:** Non-match type has a floor of ten design units, named by the reading scale and lifted inside the paint primitives (`UiChrome`, `WikiChrome`/the encyclopedia body, the fixture picker, the date strips), so no sheet can paint a hairline by asking for one; every authored size below it was raised to it (calendar counter was 7, hub hint 8, chips and hints 9). The broadcast HUD keeps its own sizing.
- **Impact:** UX (Reading size); `chrome_density.gd`, `ui_chrome.gd`, `wiki_*.gd`, `date_hints.gd`, `team_select.gd`, `league_book.gd`/`league_sheet.gd`/`league_system.gd`, chrome-density and league-sheet suites; issue #126.
- **Record:** [DR-20261125-05](dr-20261125-05)

## DR-20261125-04 — The whistle card is a summary, not just a score
- **Change:** The half/full-time card now lists the goals that made the score: the engine writes a `goal_sheet` (side, minute, scorer, own goal) where a goal is scored and carries it through the match snapshot, and the card grows by the rows it can list — two columns on desktop, two club-prefixed entries per row on a phone, `+n` when the score has more goals than the band holds.
- **Impact:** UX — Match screen (the whistle card), Match (the `goal_sheet` reading); `match_engine_rules.gd`, `match_engine_clock.gd`, `hud_layout.gd` (`break_metrics`), `hud_banners_band.gd`, `tools/e2e_smoke.gd`, engine-rules/layout/chrome suites.
- **Record:** [DR-20261125-04](dr-20261125-04)

## DR-20261125-03 — The whistle keeps its card and the hub keeps the day
- **Change:** A watched fixture's full time keeps the broadcast's FULL TIME card until the player dismisses it, then the hub opens on that same day with every row reading `FT` and its score; the next Continue moves the clock on.
- **Impact:** Season (season clock), UX — League season (hub row, flow, actions, states), UX — Match screen (full-time state); issue #124.
- **Record:** [DR-20261125-03](dr-20261125-03)

## DR-20261125-02 — The broadcast momentum meter
- **Change:** The match-stats card gains a momentum footer: a rule, the `MOMENTUM` label and a two-sided bar with a centre mark, each half filling from the middle outward by its own side's `0..1` level, with `MCI ON TOP` / `MCI PRESSING` / `EVEN` beside it. Momentum was written and tested by DR-20261125-01 but had no screen.
- **Impact:** Open play (the reading reaches the broadcast), UX — Match screen (match-stats region + footer shape); `hud_layout.gd`, `hud_roster_band.gd`, `match_stats.gd` (leader/phrase), `match_engine_presentation.gd` (`momentum_level()`), layout/chrome/stats suites.
- **Record:** [DR-20261125-02](dr-20261125-02)

## DR-20261125-01 — Match readings: the frame, interceptions, momentum, stored rating
- **Change:** A shot that beats the keeper off a post or the bar now happens (woodwork, rebound, still live); interceptions, per-side momentum and a stored player rating are written into the match summary instead of being declared stubs; `xt_gain` is withdrawn.
- **Impact:** Match (outputs), Open play (frame, interceptions, momentum, rating); engine rules/actions/clock/presentation, HUD player card.
- **Record:** [DR-20261125-01](dr-20261125-01)

## DR-20261124-08 — Finishing calibration: the ratings price the chance
- **Change:** A shot's quality now reads the two squads' ratings (the model's own exponent terms) and the venue, and one chance carries one dice — a converted chance cannot be blocked, saved or headed away, while a priced-out chance is stopped at the line; even-strength goals moved from +30% onto the model's λ.
- **Impact:** poisson-model (calibration + agreement table), Design Changelog; match engine core/actions/play/rules, a new duels layer, `poisson_model.gd` exponent terms, finishing and Poisson suites.
- **Record:** [DR-20261124-08](dr-20261124-08)

## DR-20261124-07 — System sheet: Quick Save, Save As, Load that unloads, Main Menu, Quit
- **Change:** The hub's `MENU` door becomes `SYSTEM` and opens a sheet: Quick Save stamps the live save, Save As writes a named copy and leaves play on the original file, Load swaps saves after fully unloading the season in memory, Main Menu leaves and Quit raises the shell's confirm.
- **Impact:** UX — League season (doors, flow, states), Season saves; `scripts/ui/league_system*.gd`, `league_view.gd`, `scripts/data/league_save.gd` (`touch`, `write_copy`), the league screens, impact map, `tests/test_league_system.gd` and save tests.
- **Record:** [DR-20261124-07](dr-20261124-07)

## DR-20261124-06 — Continue opens the pending watch; leaving it early still saves the match
- **Change:** A Continue settles the day's AUTO fixtures and then opens the next watched fixture; leaving the viewer early plays the rest of that match out on the physics engine at its fastest and saves the result like full time.
- **Impact:** Season (season clock), UX — League season (flow, actions, states), UX — Match screen (exits); LeagueSeason, MatchEngine, the league watch helper, the league hosts and the menu host.
- **Record:** [DR-20261124-06](dr-20261124-06)

## DR-20261124-05 — Premier League snapshot 2026-27: season refresh, promoted clubs, mid-season reading
- **Change:** The shipped seed is now the real 2026-27 Premier League: promoted Coventry, Hull and Ipswich replace Burnley, West Ham and Wolves (retained players' ratings untouched, the three new squads estimated on the same scale), the table is the snapshot date's standings and the fixtures carry the results already played. Real mode imports those pairings and dates and clears the results; `db_version` 1 → 2 flushes the cache and the in-sim ledger; the physics census rating-gap anchor moves to MCI v IPS.
- **Impact:** Season, Data, Poisson outcome model, UX — league / player dashboards, DR-20261123-01; `data/pl_snapshot.json` + `pl_seed.sqlite`, `tools/pl_snapshot.py` (a 404 statistics resource is an empty line), managers, census anchors and suites, seed tests.
- **Record:** [DR-20261124-05](dr-20261124-05)

## DR-20261124-03 — Non-match type legibility: comfort and viewport scale
- **Change:** Every screen outside the match reads at a comfortable size and its type and chrome grow with the window; the broadcast HUD keeps its own sizing and is out of scope for this principle.
- **Impact:** ux page (reading size), REQ-P1-07 / RUB-P1-07 in `docs/`, the menu/league/encyclopedia hosts and a shared chrome density module, UX playtest checklist.
- **Record:** [DR-20261124-03](dr-20261124-03)

## DR-20261124-02 — Poisson-agreement gate: sampling allowance, sharded census, 120 s budget
- **Change:** The physics↔Poisson gate now compares dispersion against the 10% target **plus** the two-sided 95% sampling allowance at its grid's n, runs as 8 shard jobs whose rows one assert pools, and budgets 120 s per full match (measured 40–80 s on the runners).
- **Impact:** poisson-model page (gate, power and agreement table), Design Changelog, `playtests/census`, `.github/workflows/census.yml`, tier-2 workflow, `docs/testing.md`, census statistics suite.
- **Record:** [DR-20261124-02](dr-20261124-02)

## DR-20261124-01 — God-mode season saves, calendar and outcome priors
- **Change:** A named SQLite save now runs one Premier League season: its own copied regulations, real or generated fixtures, a Continue clock with Dixon–Coles auto-sim or a watched match, synthetic scorers and cards from position priors, the strongest XI for every club, and a podium that reads the saved places.
- **Impact:** Season (new), UX — League season (new), UX + Main menu doors, Simulation rules index; league saves, calendar, season clock, match events, strongest XI and league screens.
- **Record:** [DR-20261124-01](dr-20261124-01)

## DR-20261123-02 — Physics↔Poisson variance agreement gate
- **Change:** A tier-2 census now hard-gates physics-engine goal variance (≤10% relative to the Poisson λ on the MCI v BUR and MCI v MCI anchors, fixed seed grids) and per-match wall clock (≤60 s); the wiki agreement table is refreshed with current numbers and the variance calibration is tracked in issue #33.
- **Impact:** poisson-model page (gate + agreement table), tier-2 workflow, playtests/census suites, impact map, engine per-tick performance pass, testing docs.
- **Record:** [DR-20261123-02](dr-20261123-02)

## DR-20261123-01 — Premier League snapshot and encyclopedia
- **Change:** Squads, the 2025-26 table, fixtures and player figures ship as one versioned SQLite seed copied into a per-version cache; the engine, picker and new league/club/player dashboards all read it, and a finished match writes its own ledger back.
- **Impact:** Data (new `data.md`), UX — league / team / player dashboards + browse flow, evidence for #26–#30; requirements non-goal narrowed to leagues beyond the PL snapshot.
- **Record:** [DR-20261123-01](dr-20261123-01)

## DR-20261122-05 — In-match managers: FM tactics and IFAB substitutions
- **Change:** Real named managers run each side with identity profiles; a live FM-style tactics board drives MatchAI, set pieces and role duties; managers change tactics 2–3 times a game from events and choose substitutions inside IFAB five changes / three windows (half-time free).
- **Impact:** Live tactics (new), Match, Substitutions, Match AI, UX — Match screen, Simulation rules + AI indexes; manager feedback card and event log.
- **Record:** [DR-20261122-05](dr-20261122-05)

## DR-20261122-04 — Poisson outcome model
- **Change:** A physics-free Poisson/Dixon-Coles model owns expected goals and scorelines; the physics engine's finishing is calibrated against it.
- **Impact:** New Poisson outcome model page; Match; Simulation rules index; engine finishing path.
- **Record:** [DR-20261122-04](dr-20261122-04)

## DR-20261122-03 — Added time, injuries, handball and a pitch official
- **Change:** Both halves play added time; injuries cost a change (or a man); an arm in a shot's path is a handball; a named referee works the pitch and the broadcast chrome.
- **Impact:** Match, Substitutions, Added time, Injuries, Handball, Officiating, UX — Match screen; Simulation rules index.
- **Record:** [DR-20261122-03](dr-20261122-03)

## DR-20261122-02 — Match engine Simulation rules from shipped code
- **Change:** Document current MatchEngine / MatchAI behavior as Simulation rules + Match AI SoT (code-faithful, gaps explicit).
- **Impact:** Match, Open play, Restarts, Substitutions, Match AI; Simulation rules + AI indexes.
- **Record:** [DR-20261122-02](dr-20261122-02)

## DR-20261122-01 — UX wiki as screens/flows SoT
- **Change:** Wiki documents UX (screens, flows, control behavior) as SoT alongside Simulation rules and AI.
- **Impact:** Home, UX index; agents/PRs update UX pages with player-facing changes.
- **Record:** [DR-20261122-01](dr-20261122-01)
