# Exploratory mathematical formulations and code crosswalk

The equations are exploratory, AI-assisted formulations intended to make the concepts concrete and computationally inspectable. They have not been independently reviewed by mathematicians and are not presented as established mathematical theory. Implementation checks and numerical reproducibility do not establish mathematical validity or prove the general IDOS architecture.

All identifiers here are local to a particular experiment. The same letters used in different studies need not denote the same physical quantities. See report pages 7–18. Indices in code and traces start at zero.

| Equation | Operation | Source |
|---|---|---|
| 1 | Opposite participant shifts a preferred location by an imposed coupling times deviation from 0.53 | history/v097/loop.py |
| 2 | Joint quality = 1 − eH² − eA² − 0.55 eH eA | history/v098/study.py |
| 3 | Score of rule k = (1−r) mean quality + r lower-quarter quality − 0.10 mean effort − c if switching | history/v099/recursive.py |
| 4 | Absolute mean of lagged product times centered event marker | history/v105/discovery.py, rank |
| 5 | Action = sign(local + features · habit + 1.8 advice), with habit decayed by 0.76 and incremented by 0.20 on the advised signal | history/v106/feedback.py |
| 6–9 | Channel amplitudes, reliability estimate, baseline ratio and query | experiments/run.py, run and decision; walkthrough/policy.py, History.step |
| 10–11 | Command and refit | experiments/v110.py, fit; experiments/run.py; walkthrough/policy.py, ridge |
| 12–14 | Validation, direction votes and adoption | experiments/run.py; walkthrough/policy.py |
| 15 | Reserve before j and any adoption from j onward | experiments/run.py, main |
| 16 | Freeze before j, compare tilt through the last block | experiments/recovery.py, replay |

## Numerical update and timing
For each 0.4 s trial, reset angle and angular velocity to zero. At every step evaluate h = −g(10 angle + 1.6 velocity), then velocity += 0.01 (d + u + h − 1.1 velocity − 3 angle) / 0.22, then angle += 0.01 velocity. Use RMS of the 40 h values. The batch code caches the unit response and scales it by the net command. A response to a unit constant torque is used, despite the historical source comment calling this an impulse. Effort uses the absolute scaling. The evaluator uses latent angles, the trigger uses noisy measurements.

## History policy
At block t, let X have 16 rows of 5 features. Let y be the vector of noisy signed endpoint angles in radians, q be the noisy trial effort magnitudes, u be the applied torque commands. RMS(v) = sqrt(mean(v²)). Use C(t) for requests already spent. Reserve is unrelated to how much physical energy remains.
1. A = RMS(y), H = RMS(q). Center |y| and q separately to obtain a and b. Compute rho = mean(a*b)/(RMS(a)*RMS(b) + 1e-12).
2. During blocks 0–5 do not request. From block 6, choose effort if mean(rho[t−4:t]) > 0.5, otherwise angle. Both streams remain observed. The current correlation cannot affect today's choice.
3. R = current selected RMS / mean of the previous four RMS values of that same channel. Ask only if R > 1.75 and C(t) < 2. The walkthrough defensively holds when the denominator is zero. This extension is outside the simulated distribution.
4. u = clip(−Xw, −2, 2). A query supplies the synchronized labels z = d + noise (except for the bias condition). On a valid query, increment C even if no fit is accepted.
5. Fit w* by solving (Xfᵀ Xf + 4I) w* = Xfᵀ zf on rows 0–11. E(w) = RMS(Xv w − zv) on rows 12–15. Count sign agreements between zv + uv and yv.
6. Use w* next block only if E(w*) < E(w) and at least three signs agree. In the batch engine review() checks readiness for distinct earlier adoption IDs among successful requests. A supplied identifier is not evidence of independence.
7. For each policy count C(j) < B and any adoption t ≥ j. Shadow reduction is the mean frozen block tilt minus actual block tilt on blocks j–47. Count help above 1e−9 degrees, harm below −1e−9, otherwise unchanged. Both arms share exogenous draws, but histories after the freeze can differ. The six-block metric covers j through j+5.

## Fixed alternatives
At threshold T (default 1.75), angle and effort use one channel. fixed_choice keeps the first channel preference. guard requires max of both ratios above T and min above 0.9. geometric tests their product above T². persistent requires consecutive angle alerts. strict always uses 2.5. period requests at blocks 16 and 33 subject to the cap. frozen never updates. The nominal inverse divides signed measured angle by the unit angular response at g=1, subtracts the command and refits on all 16 trials. rolling does this every block; rolling_gate does so on an angle alert without consuming references. clock switches to angle at blocks 25–41 and uses effort otherwise. The last two alternatives are in stress.py.
