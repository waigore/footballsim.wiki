# Substitutions

In-match replacements. Parent: [Match](match).

## Rules (current)

| Rule | Value |
|------|-------|
| When | Second half only (`half >= 2`) |
| Limit | 5 per side (`subs_left`) |
| Schedule | Home minutes ≈ 62 / 71 / 80; away ≈ 58 / 68 / 78 |
| Who off | Most tired eligible outfield (stamina + slight position error) |
| Who on | Bench entry matching role family when possible; else first eligible |
| Keeper | If no on-field GK (sent off) and a bench GK exists → emergency GK sub first |

Substitute inherits the replaced player’s formation slot (`role`, `base`, position). Fresh stamina 1.0. Emits `substitution` event.

**Out of scope today:** tactical board / user-triggered subs; first-half subs; concussion / extra allotted stoppage beyond the global second-half formula.
