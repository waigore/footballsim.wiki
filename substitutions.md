# Substitutions

A substitute enters at his own carried condition, not fresh, so a tired bench body is not a reset ([Match](match#stamina), [Stamina constraints](stamina-constraints)).

In-match replacements chosen by each club's AI manager under IFAB limits. Parent: [Match](match). Managers are described in [AI](ai); their tactics board is [Live tactics](tactics).

## Rules (current)

| Rule | Value |
|------|-------|
| Who decides | The club's real manager (`MatchManager`), from fatigue, cards and game state |
| When | At a stoppage (any dead ball), at half-time, or when an injury forces one |
| Named bench | The match's own cap from the competition rules (nine in the FA Cup, twelve where the regulations allow it); only those players may come on. It holds eligible, available non-starters only: a side starting with seven to ten fit bodies names an empty bench, and no ineligible, injured or suspended body ever sits on it or comes on |
| Limit | The match's own changes per side (`subs_left`, `sub_limit`): **5** unless the competition says otherwise |
| Windows | The match's own stoppages per side (`window_limit`): **3** unless the competition says otherwise; changes at the same stoppage share one window, and a side on its final stoppage may still make another change while that stoppage already holds the window; every distinct stoppage (restart, goal, open-play red card, open-play injury) advances the stoppage token so an earlier stoppage's window never returns |
| Half-time | A free window: changes at the interval do not consume one |
| Extra-time breaks | Both breaks after 90 and after the first extra period are free: changes there spend no stoppage |
| Who off | The outfielder with the highest need: `1 − stamina`, plus 0.22 when he is a defender and the side is chasing (losing past 65 minutes), plus 0.06 when booked. A side whose best need is at or below 0.10 makes no tired-legs change. Never a body already brought on (`id ≥ 200`) |
| Who on | Same law for ordinary and injury changes: the unused named-bench body in the job group with the highest condition-adjusted overall (`overall − (1 − condition) × 30`, heavy penalty below 0.40), otherwise the best unused outfield body; ties by lower shirt number then earlier named-bench order. Job groups: `RCB`/`LCB` → `CB`, `RDM`/`LDM` → `CDM`, `RWB` → `RB`, `LWB` → `LB`. Nobody who already appeared comes on again |
| Emergency keeper | If no on-field keeper remains and a bench keeper exists, he comes on. This change is exempt from the **window** count (it still spends one of the five), so a side is never left without a keeper |
| Stand-in keeper | With no bench keeper or no change left, the keeper slot is refilled at the next dead ball by the highest-`def` remaining on-field outfielder (ties `phy`, `overall`, shirt number). The promotion spends neither a change nor a window, and the side plays on with ten |

The keeper slot is never empty. The XI names its keeper before kick-off (see [Season — Lineups](season)) and the engine reads the gloves from that slot, not from the card's position, so a stand-in keeper keeps every keeper behaviour: he stands in goal, takes goal kicks and the punt, may handle in his own area, is never a challenge target, is skipped by the fatigue-injury roll, is last in the shootout order and is credited with his saves. His saves use his own card's glove bars. Whenever the slot empties, the bench keeper or the stand-in above fills it ([DR-20261201-06](dr-20261201-06)).

A substitute inherits the replaced player's role, formation slot, position **and shirt** — so he stands where the man he replaced stood ([Seating by shirt](tactics#seating-by-shirt), [DR-20261220-01](dr-20261220-01)). A promoted stand-in keeper takes shirt `1` and the keeper slot, and his old outfield shirt stays empty until the next shape change compacts the actives into `1..N`. A red card or unreplaced injury leaves the shirt empty; the remaining players keep their shirts until the manager changes formation. He enters at his own carried condition, clamped to 0.25–1.0 — never reset to full. The engine emits one `substitution` event per change with the manager's name, window number, batch size and batch index. A batch of two or three emits a `double change` / `triple change` commentary headline and a short follow-on line for each later change, and the manager card groups the batch into one `DOUBLE CHANGE` or `TRIPLE CHANGE` card: one `<On> on for <Off>` row per change and a single `<subs_made>/<sub_limit> changes · window <n>/<window_limit>` line. A break appends ` · at the interval` or ` · at the extra-time break`. Single ordinary changes read `CHANGE`; an injury replacement carries the injury reason and both names and reads `INJURY CHANGE`. A new stoppage closes the old window even after a goal or an open-play red card, and a batch earns one added-time credit for the stoppage whose window it opens.

## Extra time bench budget

A competition's own regulations decide what extra time adds. The engine stores one `bench` block per competition (a round may override it) and reads it at match setup. The extra change and/or stoppage is granted only when extra time actually begins, so a round that settles on penalties after 90 grants nothing. Unused changes and stoppages carry into extra time.

| Competition | Named | Changes | Stoppages | Extra time adds |
|-------------|-------|---------|-----------|-----------------|
| FA Cup (FAC) | 9 | 5 | 3 | +1 change, +1 stoppage |
| Carabao Cup (EFLC) | 9 | 5 | 3 | +1 change, +1 stoppage (only rounds that play extra time) |
| Community Shield (CS) | 9 | 5 | 3 | none (penalties after 90) |
| Copa del Rey (CDR) | 12 | 5 | 3 | +1 change, +1 stoppage |
| Supercopa (SCE) | 12 | 5 | 3 | +1 change, +1 stoppage |
| DFB-Pokal (DFBP) | 9 | 5 | 3 | +0 change, +1 stoppage |
| DFL-Supercup (DFLS) | 9 | 5 | 3 | none (penalties after 90) |
| Coppa Italia (CI) | 12 | 5 | 3 | +1 change, +1 stoppage |
| Supercoppa Italiana (SCI) | 12 | 5 | 3 | +1 change, +1 stoppage |
| UEFA Champions/Europa/Conference League | 12 | 5 | 3 | +1 change, +1 stoppage (the leg that can settle the tie) |
| Leagues (default) | 9 | 5 | 3 | none |

The live-tactics board's three-change cap is unchanged: extra time grants bench changes and stoppages, never a fourth board change.

## Injury changes

An [injured](injuries) player leaves at once and cannot return. One knock is one injury event.

- **Outfielder.** The replacement uses the same bench pick as any other change and spends one change and one window, first half included. An open-play knock starts its own stoppage, so two knocks spend two windows; two changes at one dead-ball whistle still share one. A change or window is spent only when a body actually comes on. Half-time and extra-time breaks stay free.
- **Keeper.** The keeper slot skips the outfield window check. With a change left and an unused bench keeper, the bench keeper comes on at once — one change, no window. With no bench keeper or no change, the injured keeper leaves and the stand-in takes the gloves at the dead ball for no change and no window ([DR-20261201-06](dr-20261201-06)).
- **No replacement.** The player goes off and the side plays short. The single injury line states the real reason — no change left, no stoppage left, or no eligible bench body — and the real headcount, never a hard-coded ten. The referee does not add a special injury window.
- **The viewer.** The referee's whistle is the acknowledgement. When a replacement comes on, exactly one injury line and one change line are logged; the change line carries the injury reason and both names so the ticker never hides that he left hurt. The dugout card marks it `INJURY CHANGE`.

Either way he takes no further part: the match report never lists a card, goal or assist for him after the minute he went off. A red card or an injury that takes a side below seven on the pitch ends the match at once as an abandon ([Match](match), [DR-20261201-11](dr-20261201-11)); the side off the pitch never keeps a lead.

## Timing

- There is **no fixed-minute schedule**; the old home 62/71/80 and away 58/68/78 lists are retired.
- **Tired-legs floors.** No ordinary fatigue change before 2700 s of clock (half-time) or at a new stoppage within 200 s of the side's last substitution stoppage. Later changes inside the same batch share that stoppage's window and skip the 200 s floor; half-time and the extra-time breaks skip both floors.
- **Batched changes.** At a stoppage, half-time or the extra-time break the AI manager may make zero to three changes in one visit. Change one rolls the normal trigger; each follow-on needs 0.24 or more (otherwise the batch stops), rolls `(0.18 + (need − 0.24) × 0.90 + bonus) × (0.70 + sub_style × 0.60) × step_decay`, and is capped at 0.85, with bonuses 0.12 when losing, 0.10 at a break and 0.15 on the side's final window, and step decay 0.55 for the third change. The batch stops on a failed roll, an empty pool or the reserve. Each pick takes the current highest-need outfielder and the normal like-for-like bench choice.
- **Late reserve.** Before 4800 s (80 minutes) of normal time, ordinary changes leave one change in reserve for a later injury or keeper cover. Injury replacements and emergency keeper changes may still use that last change; the reserve lifts from 4800 s.
- **Trigger roll.** Trigger probability is `(0.02 + need × 0.12) × (0.60 + sub_style × 0.80) + urgency`, capped at 0.85; follow-on rolls share that cap. Need adds 0.25 at a break and 0.18 when losing; conceding adds urgency 0.05 and a red adds 0.08.
- Injury replacements ignore the tired-legs floors and may fire in the first half.
- A typical match sees two or three changes per side, spread across the second half, with the occasional double change at one stoppage ([DR-20261220-03](dr-20261220-03)).

## Out of scope

- Concussion substitutions and additional permanent concussion replacements.
- Extra allotted stoppage for injuries beyond the global second-half added-time formula ([Added time](added-time)).
- Player-triggered substitutions (the viewer watches; it does not manage).

## Constraints

The bench, change and window budget is proved by
[Substitutions constraints](substitutions-constraints): window sharing and
stoppage-token hygiene are `C-SUB-03`, the injury-substitution spend is
`C-SUB-04`, the unified bench order and no re-entry are `C-SUB-08`, the two
injury causes are `C-SUB-09`, entry condition is `C-SUB-10`, who-off is
`C-SUB-11`, the tired-legs floors and roll caps are `C-SUB-12`, the eligible
fit named bench and empty short bench are `C-SUB-13`, and the AI batch cap,
follow-on need floor and late reserve are `C-SUB-14`.
