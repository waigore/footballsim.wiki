# Restarts

Dead-ball set pieces and judgement while `phase == restart`. Parent: [Match](match).

## Kinds and base delay

| Kind | Base delay | Stoppage event? | Notes |
|------|------------|-----------------|-------|
| Kick-off | 1.6s | no | No shape wait; short pass forward; opponents outside centre circle |
| Throw-in | 1.5s | yes | Nearest eligible taker |
| Goal kick | 2.4s | no | GK takes; short if style possession > 0.58 else long |
| Corner | 3.2s | yes | Lofted cross; opponents held 9.15m |
| Free kick | 2.8s (foul path may use 2.6) | yes | Shoot / cross / short; wall distance |
| Penalty | 3.6s | yes | Best SHO/OVR outfield taker; no shape wait; always taken from the penalty mark |

Every penalty — a foul or a handball in the box — is placed on the penalty mark
(`PEN_D` at the defending goal's end, halfway across), never at the point of
contact ([Handball](handball), [DR-20261201-05](dr-20261201-05)). The referee
closes on the mark for the whistle.

An offside free kick is **indirect**: the taker never shoots from it, only
passes or crosses ([DR-20261201-03](dr-20261201-03), [Open play](open-play)). A
direct goal kick, throw-in or corner that a teammate receives cannot be offside.

## Judgement (hold until set)

After the base delay, the taker may **hold** in 0.3s steps until his side looks set or patience runs out.

- **Picture:** among outfield teammates within 42m of the restart, share whose error to target ≤ 8.5m and speed ≤ 3 m/s.
- **Ready needed:** `0.45 + read*0.35` where `read` mixes PAS/OVR and home factor.
- **Patience:** up to **4.5s** extra, scaled by restart kind, late-game score margin, and clock remaining. Kick-off and penalty **never** wait.
- If the picture stops improving for ≥1.2s, the taker proceeds early.

Proven by `tests/test_restart_judgement.gd`.
