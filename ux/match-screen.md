# UX — Match screen

| Field | Value |
|-------|-------|
| **Purpose** | Watch a full 90-minute match as a broadcast viewer |
| **Entry** | Main menu → **Start Sim** → fixture picker → **KICK OFF** |
| **Exits** | `M`/`MENU` → main menu (match paused); during a season fixture it hands the season back instead and the rest of the match finishes at its fastest and is saved; `T`/`Change teams` → picker (single match only); `R` restart (single match only); a watched league fixture has neither picker nor reseed — `MENU` and the held full-time card are its only ways out ([DR-20261128-14](dr-20261128-14)); `Esc` → quit confirm |
| **Rules** | [Simulation rules](simulation-rules) · [laws/officiating](laws/officiating) |

## The fixture picker

`Start Sim` opens the picker: the club pool is every competition the seed (or
the open save) carries, with `ALL` and one chip per league, and a chip falls
back to its code (`PL`, `LL`, `BL`, `2.BL`) when four leagues make the row too
narrow to hold the names. Under the two club cards sit the winner chips —
`ALLOW DRAW` (default) and `EXTRA TIME & PENS` — and the choice travels with the
kick-off: **Extra time & pens** makes a level match play the two extra periods
and, if still level, a shootout, and `SKIP` fast-forwards the same engine. Every
competition fixture leaves the choice at allow-draw. Then `KICK OFF`, `RANDOM`,
`◈ LEAGUE` and `‹ BACK` ([DR-20261126-16](dr-20261126-16)).

Every chip on the row has a key. Digits `1`–`9` take the first nine chips and
`Shift+1`–`Shift+9` take chips ten to eighteen; the footer names exactly those
keys, printing the modified one as `⇧1  SERIE A` with the ordinal dropped from
overflow entries. A row that ever grows past eighteen chips keeps the rest
click-only and unnamed, so the footer never advertises a key the sheet refuses.

## Regions

| Region | Contents |
|--------|----------|
| Top centre | Score, clock (`45:00 +mm:ss` in added time), half, possession bar. The two club names are doors to their pages, and a **held** name raises the Teams of Interest card while a league season is open — a followed club's abbreviation is gold, the same mark the season's lists carry ([DR-20261125-12](dr-20261125-12)) |
| Top left | `FOOTBALL SIM` wordmark, venue · city, **the match's own competition and its round** (`PREMIER LEAGUE · GW 9` for a league watch, the cup tie's round and leg when it has one, `FRIENDLY` for a single match — all from the same binding the briefing prints — [DR-20261126-06](dr-20261126-06)), attendance, **referee name**, `CHANGE TEAMS` — dimmed and inert on a league watch ([DR-20261128-14](dr-20261128-14)) |
| Left, under the fixture panel | **Manager card** when a manager changes tactics or makes a change; a substitution batch groups into one `DOUBLE CHANGE` / `TRIPLE CHANGE` card with a row per change and one shared change/window counter. A keeper promoted mid-match writes one line, `STAND-IN KEEPER · <NAME> ON THE GLOVES`, and the focused card reads his position as `GK` ([DR-20261201-06](dr-20261201-06)) |
| Top right | Match stats (shots, on target, xG, corners, fouls, **passes** as completed/attempts) with a **momentum footer**. Passes is the last, lowest-priority row; a vertical up/down rail on the card's right edge steps a short card through every row ([DR-20261206-06](dr-20261206-06)) |
| Right, under the stats | The **focused player card** while one is picked: number, name, club · position, overall, the attribute reading and his match line. The attributes follow the shared `SIMPLIFIED` / `FULL` preference — six bars, or the whole sub-stat sheet in a compact four-column grid — flipped in place by a `SIMPLE` / `FULL` pair above `PROFILE ›`; on a phone the card keeps its bars and offers `FULL SHEET ›` beside `PROFILE ›`, which opens his page already in Full ([DR-20261128-20](dr-20261128-20)). The match line lists passes, shots, tackles, interceptions, **dispossessions** and rating; it folds from its `MATCH STATS` header — **desktop starts open, a phone starts folded**, and the choice is remembered in the UI preferences ([DR-20261206-06](dr-20261206-06)) |
| Pitch | Players with their **kit tokens, shirt numbers and near-ball surnames**, ball and its trail, movement trail for the pinned player, the named official — all of it survives Hide HUD ([DR-20261127-04](dr-20261127-04)) |
| Bottom strip | Commentary ticker **above** the control buttons: pause, speed, mode, skip, camera, league, restart (**`PLAY AGAIN` at full time**), **menu**, **dugout** (touch/compact adds teams, ten). The mode door prints the view it is on — `HIGHLIGHTS`, `GOALS ONLY`, `FULL MATCH` — and cycles it ([DR-20261125-20](dr-20261125-20)). At full time `PAUSE`, the speed door and `SKIP` keep their places but dim and stop answering; `PLAY AGAIN` takes the gold ([DR-20261126-20](dr-20261126-20)). On a league watch `RESTART` and (touch/compact) `TEAMS` keep their places and dim, printing no key ([DR-20261128-14](dr-20261128-14)) |
| Bottom left, above the ticker | The **HUD show/hide pill** — the one door that never hides ([DR-20261125-13](dr-20261125-13)) |
| Bottom right | Match-view status (`HIGHLIGHTS · SIMMING 24x`, `GOALS ONLY · LIVE`, `FULL MATCH · 2x`, and `FULL TIME · MATCH OVER` once the whistle has gone) and the hover/track hint ([DR-20261126-20](dr-20261126-20)) |

## Manager feedback

When a manager changes tactics or sends a substitute on, the broadcast shows three things from the same event:

1. **Commentary** — one short line naming the manager, optionally why, and what moved (e.g. "R. Amorim reacts after conceding — higher line, more pressing").
2. **Event log** — a `tactics` or `substitution` entry in the typed log, with the manager, the labels, the reason key and the window number.
3. **Overlay card** — left side, team colour bar, manager name, minute and a plain-English **reason cue** in the heading (`AFTER GOAL`, `CONCEDED`, `DOWN TO TEN`, `EXTRA MAN`, `CHASING`, `TIRED LEGS`, `HALF-TIME`, `EXTRA TIME`, `COUNTERING`), then up to three change labels (formation/mentality footer). Substitution cards read `CHANGE` for one ordinary change, `INJURY CHANGE` for an injury and `DOUBLE CHANGE` / `TRIPLE CHANGE` for a batch: one `<On> on for <Off>` row per change, then one `<subs> / <limit> changes · window <n> / <limit>` line, appending ` · at the interval` or ` · at the extra-time break` when applicable. The card grows one line per extra change in the batch.

The card is presentational only: it never pauses the match, never blocks the control bar, and fades after ~7 seconds. Tap/click anywhere on it (mouse emulates touch) to dismiss it and open the live dugout window; there is no hover-only affordance. On desktop the card rect is `(24, 140, min(332, vp.x − 48), 70 + 16·lines)`. On compact screens it uses a shorter card (`40 + 14·lines`, or a 38-point header when no row fits): below the simulating chip starting just right of the HIDE HUD pill (`x = pill end + 8`), or right of the chip under the stats panel when that fits more rows. Either way it stays clear of the pill, stats panel, simulating chip (`SIMULATING · NEXT GOAL` / `NEXT CHANCE`), commentary bar and control bar; the pill keeps tap priority over the card ([DR-20261214-01](dr-20261214-01), [DR-20261220-03](dr-20261220-03)).

## Live dugout window

The **DUGOUT** door on the control bar (key `D`) opens a persistent, non-blocking
window over the pitch. The same door reads `CLOSE` while the window is open;
tapping the manager card also opens it, and `HIDE HUD` closes it. The window
never pauses the match and never covers the control bar.

| Part | What it shows |
|------|---------------|
| Boards | Each manager's name, formation, mentality, live `marking` and press trigger, the active tactical shifts (line, press, tempo, width, directness, time-wasting), changes used (`X/3`) and substitutions / windows used; a batch counts each change once in `SUBS x/5` and its shared stoppage once in `WINDOWS y/3` |
| Manager calls | A newest-first feed from `MatchManager.decisions`: minute, club, manager, the reason (chasing, fatigue, goal against, and so on) and the plain-English change labels |

- **Desktop** places the two boards side by side and the call feed beneath them.
  The window sits inside the pitch band, clear of the scoreboard, stats card,
  ticker and control bar.
- **Phone / compact** stacks the two boards and the feed as one column, starts
  right of the HUD pill, and ends above the ticker when there is room; a very
  short screen lets it reach the control bar and states `SWIPE OR SCROLL · MORE
  BELOW`. Drag or the wheel scrolls the overflow.
- The feed updates during play, half-time and extra time without taking input
  away from the pitch ([Live tactics](tactics), [DR-20261210-04](dr-20261210-04)).

## Momentum footer

The match-stats card ends in a momentum reading, painted on desktop and phone
metrics alike ([DR-20261125-02](dr-20261125-02)). The stat rows above it keep
their geometry; the card grows by the footer.

| Part | What it shows |
|------|---------------|
| Rule + `MOMENTUM` | A divider under the last stat row, labelling the footer |
| Track | A two-sided bar with a centre mark; the home side fills leftwards from the centre, the away side rightwards, each by its **own** `0..1` level in its own lightened club colour |
| Reading | `MCI ON TOP` (≥ 0.66), `MCI PRESSING` (≥ 0.28) or `EVEN` — quiet spells and level spells both read `EVEN` |

- The two levels are independent, so the meter is **never** a 100% split: an
  end-to-end spell can fill both halves, and a quiet one fills neither.
- It is paint only — not a door, never over the ticker or the control bar — and
  it changes no decision ([Open play](open-play)).
- A short phone design space keeps a five-row window (three below 400 points tall)
  and puts a vertical up/down rail on the card's right edge, so every row is one
  tap away; the footer stays, because a broadcast reads momentum at a glance.

## Bottom strip rule

The commentary ticker **never** covers a control:

- ticker rect = `(24, vp.y − 126, min(620, vp.x − 48), 52)`
- control bar = `(vp.x/2 − 510, vp.y − 66, 1020, 46)` on desktop (nine doors);
  a touch/compact bar carries ten and derives its width from the viewport
- the two are read from `scripts/ui/hud_layout.gd` and a layout test asserts they never intersect, at any supported viewport.

Anything else anchored to the bottom (the "simulating · next chance" chip, the intro card) sits above the ticker, never over it.

- **Measured ticker fit.** The ticker fits its body against the font's measured
  width inside the panel's inner padding and cuts at a word boundary with an
  ellipsis; it never guesses a character count. Season-aware copy puts the event
  and stake first (`GOAL! B. Šeško — AGG 2–1, MUN AHEAD`,
  `YELLOW! J. Rodri — 5TH BOOKING, MISSES NEXT LEAGUE MATCH`) so a narrow phone
  keeps the stake.
- **No popup duplication or rewind side effects.** A season narrative line
  never repeats on the 3.4-second `GOAL` popup card (the gold ticker carries it),
  and season-aware triggers never change which moments rewind in Highlights,
  Goals Only or Full Match.

## Match views

The broadcast has three views and one preference
([DR-20261125-20](dr-20261125-20)):

| View | Between moments | What rewinds it |
|------|-----------------|-----------------|
| **Highlights** (default) | 24× fast-forward | a shot, a penalty, a corner, a card or a goal |
| **Goals only** | 24× fast-forward | a scored goal — a converted penalty and an own goal included; shots, corners, cards and a missed penalty stay in the sim |
| **Full Match** | the player's speed (1×, 2×, 4×, 8×) | nothing: the match plays through |

- **A replay is a playback, not a second try.** A live rewind plays the frames
  the match actually produced back, then resumes from the real moment the
  chance happened ([DR-20261127-07](dr-20261127-07)). The engine stands still
  for the clip, so the chance is shown once: a shot that was saved is shown
  being saved, and a goal stays on the board.

- **Cycle.** Highlights → Goals only → Full Match → Highlights, from the bar's
  mode door or `H`. The door prints the view it is on; the gold rule under it
  marks Highlights, the view a cold start opens in.
- **Remembered.** The choice is saved to `user://prefs.cfg` under `ui/match_mode`
  the moment it changes, and restored on the next launch and the next match. It
  is a player preference, not season state; the launcher's `--clear-cache`
  returns it to Highlights.
- **Same fast-forward budget.** Goals only sims at the Highlights rate — nothing
  new is simulated, only the moments that rewind change. Inside a stored report
  clip, `SKIP` still ends the clip and hands the report back.
- **`SKIP` runs to the next whistle.** A press arms a skip: the engine runs on
  inside one frame budget per frame until play stops at the match's own
  landmark — the half-time whistle, the extra-time break or full time. While it
  runs the door reads `STOP` and stays lit, and the status line reads
  `SKIPPING · TO HALF TIME` / `TO FULL TIME`. A second press, or `PAUSE`, stops
  it, and pressing `SKIP` while paused resumes the match and skips. Chances
  crossed by a skip play no live rewind but still cut their report clips, so a
  skip is never interrupted by its own highlights
  ([DR-20261128-05](dr-20261128-05)).
- **Report clips are mode-agnostic.** A watched season fixture stores one clip
  per goal whichever view the player is watching in; the capture runs before the
  director decides whether to replay.

## HUD show/hide

The broadcast can be cleared to the pitch ([DR-20261125-13](dr-20261125-13)). The
choice is one preference, reachable three ways, and it never costs the score:

| Way | How |
|-----|-----|
| Pill | Bottom-left, above the ticker: `HIDE HUD` / `SHOW HUD`. It is painted in every state and never slides |
| Key | `U` toggles the same state |
| Settings | The **MATCH HUD** switch on the [Settings](ux/settings) sheet reads and writes the same pref |

- **What leaves.** The fixture panel, the match-stats card with its momentum
  footer, the manager card, the live dugout window, the commentary ticker, the
  play-state line, the control bar and the player dossier. The top row lifts and
  the bottom strip drops over 0.22 s. Hiding the HUD closes the dugout.
- **What stays — the pitch's own action.** Everything happening on the grass is
  painted whether the chrome is up or gone, at full strength and with no fade
  ([DR-20261127-04](dr-20261127-04)): the kit tokens, their **shirt numbers**,
  the **near-ball surnames** (under the same name/zoom rules as always), the
  ball and its trail, the focus ring and the named official.
- **What stays — the match's own events.** The scoreboard (score, clock, half,
  possession), the goal card, the half/full-time whistle card, the opening team
  sheet, the paused banner, the simulating chip (`NEXT CHANCE` in Highlights,
  `NEXT GOAL` in Goals only) and the `◀ REPLAY` flag. A hidden HUD still tells
  the player what is happening.
- **A kept card carries the press its doors lost** ([DR-20261126-11](dr-20261126-11)):
  on a phone, a hidden chrome's full-time card plays again on a tap and its
  paused banner resumes the match on a tap, and both say so. The pill's press is
  read before every band's, so no card can take the corner back.
- **Never blocking.** The slide is drawn, not waited on: the match keeps
  ticking under it, and a hidden band's doors stop answering presses the moment
  it is fully off.
- **Remembered.** The choice is saved to `user://prefs.cfg` under `ui/hud_visible`
  and restored on the next launch and the next match. Chrome is shown until the
  player turns it off; the launcher's `--clear-cache` resets it.

## Opening team sheet

At kick-off the opening team sheet names the competition, venue, both clubs,
their formations and their managers. When a stake applies it grows by one row
(96 to 118 design units) and adds a centred gold subtitle such as
`1ST v 2ND · TITLE SIX-POINTER` or `LEVEL ON AGGREGATE`.

- The card is clamped inside the safe band between the scoreboard, including its
  possession strip, and the HUD toggle pill or ticker; it never intersects
  either.
- On a short phone where the taller card does not fit that band, the stakes
  subtitle drops first so the club names, formations and managers stay intact.
- It sits on the always-visible event layer, so it survives `HIDE HUD`.
- It holds for 5.5 seconds of real screen time and fades over 2 seconds after
  sliding in, so Highlights and Goals Only 24x viewers can read the stakes. It
  dismisses immediately on `SKIP`, goal, half time, extra-time break, shootout,
  full time, stored report goal clips and live highlight rewinds.

## The whistle card

Half time and full time are one card — the **whistle card** — centred over the
pitch ([DR-20261125-04](dr-20261125-04)). It reads the score, and the goals that
made it.

| Part | Contents |
|------|----------|
| Title | `HALF TIME` or `FULL TIME` |
| Score | `2 – 1` |
| Clubs | `MCI · IPS` on desktop metrics |
| Goal rows | One row per goal, with the minute and the scorer; own goals are marked `(OG)` |
| Consequence | One soft-gold line between the goal rows and the hint, ellipsized to one line: `AS IT STANDS: HOM LEAD 2–1 ON AGG`, `AGG 1–1 · EXTRA TIME DECIDES IT`, `HOM THROUGH · AWY OUT`, or `MUN UNBEATEN IN 6` |
| Hint | `SECOND HALF STARTS SHORTLY`, `PRESS R TO PLAY AGAIN` on a keyboard, `TAP PLAY AGAIN` on a phone whose bar is up, `TAP THE CARD TO PLAY AGAIN` on a phone with the chrome hidden, or the season's `TAP` / `PRESS SPACE TO RETURN TO THE SEASON` ([DR-20261126-11](dr-20261126-11), [DR-20261126-20](dr-20261126-20)) |

- **Desktop** lists the goals in two columns: the home side left, the visitors
  right, one goal per line (`44' FODEN`), up to eight rows.
- **Phone** metrics list two short entries per row, each carrying its club
  (`MCI 44' FODEN · IPS 61' SOARES`), up to four rows — there is no column to
  imply the side on a narrow card.
- The card grows by the rows it lists and is **capped** between the scoreboard
  and the commentary ticker: it never covers either, and a side with more goals
  than the band holds ends its last row with `+n` rather than dropping them.
- With nothing to list — a 0-0, or a band too short for a row — it is the plain
  result card. On the narrowest landscape handset the card squeezes into the band
  it has, keeping the title and the score and dropping the goal rows and the hint.
- A watched league fixture keeps this card until the player dismisses it
  ([DR-20261125-03](dr-20261125-03)), so the summary is read, not glimpsed.
- **Consequence squeeze ladder.** The card prioritises, in order: the title,
  score and action hint; as many goal rows as the band holds; and the consequence
  line only when it still fits without removing a goal row or growing past the
  band. On a squeezed card or a high-scoring phone match the consequence drops
  before any goal row or hint, and a squeezed card never paints a clipped hint
  below its edge.
- **Phase truth.** Half time states stakes as provisional only (`AS IT STANDS: …`,
  `LEVEL ON AGGREGATE`) and never a settled streak or final finish. The
  extra-time break shows live knockout or aggregate stakes (`AGG 1–1 · EXTRA TIME
  DECIDES IT`). A live shootout and an abandoned match print no consequence. Full
  time states settled outcomes — club streaks, knockout progression or
  elimination using the shootout winner when penalties decided the tie, and cup
  wins — while same-day league positions stay `AS IT STANDS: …`.
- **A hidden HUD's card is the door it names** ([DR-20261126-11](dr-20261126-11)).
  With the chrome fully gone the bar's `PLAY AGAIN` has left with it, so a phone's
  full-time card says `TAP THE CARD TO PLAY AGAIN` and the whole card answers the
  tap; a shown bar still reads `TAP PLAY AGAIN`, and the desktop keeps
  `PRESS R TO PLAY AGAIN` because a key never leaves. A held league result keeps
  its own tap to the season, and a squeezed card that prints no hint takes no
  press.

## States

| State | Feedback |
|-------|----------|
| Highlights · simulating | pulsing "SIMULATING · NEXT CHANCE" chip; status line `HIGHLIGHTS · SIMMING 24x`; speed button reads `SIM` |
| Highlights · live / replay | status line `HIGHLIGHTS · LIVE`; replay banner; ticker gains `◀` |
| Goals only · simulating | pulsing "SIMULATING · NEXT GOAL" chip; status line `GOALS ONLY · SIMMING 24x`; speed button reads `SIM` |
| Goals only · live / replay | only scored goals rewind; status line `GOALS ONLY · LIVE`; replay banner; ticker gains `◀` |
| Full Match | status line `FULL MATCH · <n>x`; the chosen speed runs the match; no replay |
| Paused | `PAUSED` banner and status; with the chrome hidden its banner resumes the match on a phone ([DR-20261126-11](dr-20261126-11)) |
| Menu / quit confirm | The shell covers the paused match; `Esc` asks before quitting |
| Half / full time | centred whistle card: score, the goals that made it, and the hint; `R` replays, or the card itself on a phone whose chrome is hidden ([DR-20261126-11](dr-20261126-11)) |
| Full time | status line `FULL TIME · MATCH OVER` and no simulating chip; `PAUSE`, the speed door and `SKIP` are dimmed and answer nothing (their keys too), while the restart door reads `PLAY AGAIN`, takes the gold and still restarts — as do `MENU`, `LEAGUE`, `CAMERA`, the mode door and `TEAMS` (a watched league fixture's whistle keeps none of them; see the two league rows below); the ticker keeps the whistle line ([DR-20261126-20](dr-20261126-20)) |
| League watch · live | the bar and the fixture card carry no way to reseed or rebind the match: `CHANGE TEAMS` / `TEAMS` / `T` and `RESTART` / `R` keep their places, dim and answer nothing, print no key and are refused by the router; `PAUSE`, the speed door, `SKIP`, the mode door, the camera, `LEAGUE`, the club names and `MENU` are untouched, and `MENU` is the season's own way out ([DR-20261128-14](dr-20261128-14)) |
| League watch at full time | the same card, kept until the player dismisses it: `SPACE` / a tap returns to the season, and `R` does not restart a fixture already in the ledger. The card owns every press and every key, so the whole bar — the never-hiding HUD pill included — is painted dead: no door is gold, no key hint is printed, and a press there falls through to nothing ([DR-20261125-03](dr-20261125-03), [DR-20261127-02](dr-20261127-02)) |
| Manager acts | commentary line, log entry and the manager card, which fades or opens the live dugout |

## Platform notes

- All chrome is drawn in the HUD's own canvas and scales with the viewport; the ticker width, control bar, manager card and dugout window are the only fixed budgets.
- The `MENU` door sits on the bar on every platform (phone bars also carry `TEAMS`); there is no hover-only exit.
- A phone opens every match in the **follow** camera; the desktop opens wide. `C` / the `CAMERA` door switches either way on both platforms ([DR-20261125-13](dr-20261125-13)).
- Menu music never plays under the match; leaving the match stops it before the shell reopens.
- The mode door prints the full view name (`GOALS ONLY`) on both platforms; the
  compact bar keeps the same three labels at its own width
  ([DR-20261125-20](dr-20261125-20)).
- No hover-only affordance: every button has a keyboard shortcut printed on it; the manager card is tappable anywhere on its surface.
- With the chrome hidden, the paused panel carries a real `RESUME` door beside
  `PAUSED` on every platform: the panel was keyboard-only before, so a phone
  reader had no visible control and a desktop reader had to guess `SPACE`.
- On a phone the system Back key opens the menu — the match pauses and `RESUME MATCH` waits — instead of asking to quit; the menu's own back then raises the confirm ([UX](ux#the-phones-back-key), [DR-20261128-01](dr-20261128-01)).
