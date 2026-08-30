# G513 TRACE — M1 exceptional / low-conductor character audit

## Durable session

- Durable child: `goldbach-g513-260830`.
- Logical session: `s_d51c547d93cda8827fd10d1b`.
- Active run: `r_db534cf3ac0b8b3560e61f4e`.
- Goal plan: `23d92ef900f844f6b0976bc7431aed26`.
- The first guessed dispatch `goldbach-g513-260831` was absent; inspection of the task batch showed G513 is registered in the `260830` batch, and binding then succeeded.
- Writes confined to `outputs/G513/`.
- No Lean/lake. No push/reset/rebase/clean.

## Task decoded

G513 asks whether G496's exact low primitive-conductor remainder
\[
E_{<K}=\sum_{d<K}d^{-1}N^{o(1)}\sum_{\chi(d)}^*|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)|^2
\]
can be eliminated by separating principal, real/quadratic, exceptional/Siegel and complex primitive characters for the **actual** prime-product coefficient.

No blindness fence is stated. G511/G512 outputs were absent when checked; no sibling result was imported.

## Project sources read

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_197_hostile_certified_M1_short_frequency_resonance.md`.
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`.
- `synthesis/PARENT_ROUTE_210_wave17_live_map.md`.
- `synthesis/PARENT_ROUTE_220_wave18_live_map.md`.
- `outputs/G454/RESULT.md`.
- `outputs/G461/RESULT.md`.
- `outputs/G496/RESULT.md`.
- `outputs/G497/RESULT.md` and selective TRACE lines for the induced Gauss identity / q-dependence guardrail.
- task packets G496/G497/G511/G512/G514 and later adjacent packets only to delimit interfaces.

## Exact physical reduction

On one Route125 tensor component the p,t1 coefficient is a product. Therefore a primitive character sum factors exactly. With X=PT1=QK,

`E_chi/(QX) = (K/d)*(|P_chi|/P)^2*(|T1_chi|/T1)^2*N^o`.

This yields the danger threshold `U_chi V_chi > sqrt(d/K)` and is the main physical refinement over the arbitrary-sequence G496 repair.

Principal d=1 is absent because Delta_q is centered. The separate Ramanujan packet is not folded back into E_<K.

## Primary literature audit

### Vaughan

Checked Robert C. Vaughan's author lecture notes `Math 571 Chapter 6: The Bombieri–Vinogradov Theorem`, dated 13 Jan 2025.

- Theorem 2: character Siegel–Walfisz for q <= (log x)^A,
  `psi(x,chi)-delta(chi)x <<_A x exp(-c sqrt(log x))`.
- Theorem 4 Basic Mean Value:
  `T(x,Q) << (x+x^(5/6)Q+x^(1/2)Q^2)(log xQ)^3`, where the sum is over primitive characters and includes `sup_{y<=x}|psi(y,chi)|`.
- Next-page remark: the middle term can be replaced by `x^(4/5)Q` by working harder.

The sup-y formulation is enough for bounded-variation/partial-summation transfer to the smooth prime weights in the certified tensor cell.

Derived on d~D:
`sum d^-1 sum* |L_chi|/L << N^o(D^-1+L^-1/6+D L^-1/2)`.
Using `U^2 V^2 <= min(U,V) N^o` gives the RESULT dyadic E_D bound.

### Landau–Page

Checked Ford–Maynard–Tao, `Chains of large gaps between primes`, arXiv:1511.04468, Lemma 2.1. It gives the standard alternative: a zero near 1 obeys the normal zero-free separation, except for at most one character at the scale; if exceptional, it is real quadratic and unique. This justifies isolating at most one genuine Page/Siegel character, but not identifying every dangerous prime-sum bias with that one character.

## Strict interior witness

Used exact rational values

- beta=349/600,
- tau=13/40,
- epsilon=1/1000,
- a=49/200,
- m-=51/200,
- m+=49/150,
- b=101/300,
- sigma1=61/250,
- sigma2=19/1500,
- kappa=69/1000.

All strict M1 inequalities hold and tau+sigma1+sigma2=beta.

For the Vaughan middle term:
- printed exponent excess `kappa-tau/6 = 89/6000 > 0`;
- even improved source-noted excess `kappa-tau/5 = 1/250 > 0`.

Thus current mean-value input fails by a genuine fixed power on an interior cell, not only at an equality collar. The formal hostile-top limiting gaps are 1/36 and 1/60.

## Character-type decisions

1. Principal: eliminated exactly by centering.
2. Polylog complex: arbitrary-log small by SW.
3. Polylog real/quadratic, including a possible exceptional conductor in that size range: arbitrary-log small by SW (ineffective threshold accepted; no effective finite closure claimed).
4. Mesoscopic complex: not eliminated; Vaughan aggregate is insufficient on some strict cells.
5. Mesoscopic ordinary real/quadratic: same.
6. Exceptional Page/Siegel: at most one, but positive-energy upper bound can retain K/d and repaired covariance can retain sqrt(K/d). No separate physical negligibility theorem found.

G497's imprimitive Gauss identity was stress-checked conceptually here: it cancels the lift Mobius factor but leaves a q-dependent nonresonant coefficient array. Therefore one cannot replace the physical lift family by a free standalone character sum without changing the theorem-facing object.

## Scope decision

G513 is a negative closure certificate, not a proof that a dangerous character exists. It proves only that current audited theorems do not force E_<K down to QX throughout fixed-power M1.

The sharp live band is `(log N)^B << d < K`, plus a possible unique quadratic exceptional member. If K itself is polylogarithmic, SW deletes the complete low-conductor range.

## Validation plan

- exact rational checker `checker.py`;
- unfinished-marker/trailing-space scan;
- `git diff --check -- outputs/G513`;
- scoped git status;
- secret scan;
- freeze RESULT read-only;
- write `RESULT.sha256` sidecar;
- durable-complete with the exact SHA-256.

## Freeze checkpoint

RESULT.md frozen after validation. SHA-256: $hash. Sidecar: RESULT.sha256. RESULT will not be modified after this point.

