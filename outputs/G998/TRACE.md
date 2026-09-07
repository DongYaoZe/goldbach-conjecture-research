# G998 TRACE ? canonical M2 survivor / theorem-equivalence integration

Date: 2026-09-01
Durable child: `goldbach-g998-260901`
Logical session: `s_a3629bd0b5942401a9b60d0a`
Goal plan: `4ad42bea8879452e9497a1fb95c00a98`

## T00 ? protocol and durable binding

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G998.md` before mathematical work. G998 is not STRICT BLIND. The task requires fixed adversarial sufficiently large even `N`, no target averaging substitute, exact one-count/sign chronology, and explicit classification of frozen/provisional/project/literature claims. Only `outputs/G998` may be written. No Lean/lake and no push.

Started a fresh Goal-mode logical session and bound it successfully to

`goldbach-g998-260901`.

## T01 ? dependency gate

Required G998 inputs G873/G874/G875/G925--G937 were inventoried and hashed before integration.

Frozen/read-only at the gate:

- G873 `43d63c38c30594a7c8bb9bf8df0e6742d8e74c2f3ead1946cfeb7a3dc35a0b46`
- G874 `a8d8f6c274473198dc89cb630154fa287135a77167b96083cd8cddf806f73b2f`
- G875 `3e053cca908fe3ecd3f822ce504b68bb1ce8a3633c98a25b5883584299b962af`
- G926 `38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f`
- G927 `a7f89ea04ec8343071527ff3a21eb520eaaf3837d3d4e6e2b6a75d53ee2704e3`
- G928 `6ff67d81cca6e343797387e7ded92f4b1dad067805a5d84bd6302f4801e19b93`
- G930 `b1fe1b7d87901dfb2d6d266e4c3f45433b37b352c2171a4955a081d9c4746924`
- G932 `fe509b690f41372e258d488ffdfedc253c092a395228d280f2f32f15f9efa507`
- G933 `4c47a5b181067e17e8de53cbebbed2c3b3e620b4e98ed84adf952902cf725af4`
- G935 `36dc6b386a97d7f48af3612be56a996730c7e6a9f02ea40f7d989709311c14a2`
- G936 `c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3`
- G937 `efc76d90d4301907bad10ee35f80566e27b5dfaa0d4f641d985dbb7c45fde74f`

Writable/nonfrozen, hence provisional only:

- G925 `b2a8169586fe9bfa1f8e855c93d460b6cafe86422ed2554efc224c6432611c09`
- G929 `1057c32c3f629049c88b6c50d7e8e33db775decc3da37ebba641729dc80dfbc4`
- G931 `4af1b4ba150c114f89bdd59a95fe08b9270b077566f08933d9e2889fc16e1048`
- G934 `0f85cd7e6f3f7d403d32afe48b72b4c68b50510195cfc9a2b95f331615d95845`

These four were never promoted directly. Their useful structural points were either independently rederived or left provisional.

## T02 ? frozen bridge/core reads

To remove dependence on the provisional integrators, directly read frozen:

- G826 `10841c303568df01ff63e554fedd0329c0716b80546b5341d7633cdac64ed8e1`
- G867 `352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0`
- G868 `215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a`
- G876 `6de4852db7daf0ea3e2519cde09753e83959f19c4136c2d9d0b5ddf862c7a45c`
- G828 `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`
- G871 `ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b`
- G878 `4e578f8c328948d680f18ee08266aef2ab5ae68c5f1651456721a4b5070704f1`

The exact G826 dictionary is controlling:

`r_core=vD`, `D=xy` only after centering, `s=gw`, `Gamma=Avg`, `q=Gamma tcwxy`, and the localizer is unchanged by the mask-aware Poisson transform.

## T03 ? independent retained-v tail

Goal: reproduce the mathematically useful G925 localization without relying on G925's writable state.

Frozen G868 gives, before the fixed restoration budget,

`|S_D| << P sqrt(H D) / log P`.

G826 supplies exact `1/phi(v)`, `(v,D)=1`, `r=vD`, and near-primitive scale `D~Q/(sv)`. Using `P/sqrt(H)=sqrt(Q)`, the positive family envelope becomes

`sqrt(Q)/log P * sum_s 1/phi(s) sum_v 1/phi(v) sum_{D~Q/(sv),(D,v)=1} sqrt(D)`.

Elementary inclusion-exclusion:

`#{n<=X:(n,v)=1}=X phi(v)/v+O(tau(v))`

implies

`sum_{D~X,(D,v)=1} sqrt(D) << X^(3/2)phi(v)/v + X^(1/2)tau(v)`.

With `X=Q/(sv)`, the main term after `1/phi(v)` is exactly

`(Q/s)^(3/2) v^(-5/2)`.

Thus the global main tail is

`Q^2/log P * sum_s 1/(s^(3/2)phi(s)) * sum_{v>V}v^(-5/2) << Q^2/log P V^(-3/2)`.

For the error, squarefree `phi(v)>=sqrt(v/2)` and `sum_{v<=Y}tau(v)/v << log^2 Y`, yielding only `Q/log P * L^{O(1)}` globally.

After G868's Route125 `+L` and fixed `L^{C_rest}` restoration, for each requested `R` choose a fixed `B_v(R)` satisfying `(3/2)B_v > C_rest+R+O(1)`. Then `v>L^{B_v(R)}` is arbitrary-log negligible.

This is a new G998 proof, not a citation of G925.

## T04 ? geometry integration

G873 uses the same complement `e=r/D=v`. Its frozen power survivor is `v<=H^(1/3)` plus `P^+(v)<=H/v^3`. Since every fixed log-power is `o(H^c)`, the G998 polylog `v` collar is smaller and makes the G873 complement conditions automatic asymptotically.

G874/G928 proves the exact hard-active projection `H_B=C_D^circ-S_B`, hereditary small-active deletion, and no new active-divisor tau loss. This is used as proof allocation/bookkeeping, not an analytic theorem family.

Safe chronology:
1. delete coherent shell families first;
2. exact G826 Poisson/centering on remaining shells;
3. then apply G875 active deletions.

G875 leaves the piecewise active collar

- `x<X_KC`: `Gamma x>J L^-B`, `tcwy<<HL^B`;
- `x>=X_KC`: `Gamma x^(1-delta_K)>J L^-B`, `tcwy<<HL^B x^-delta_K`.

The clean `v=1`, `Gamma=1`, `x~Q` face survives because `delta_K=0.000433104...<eta`.

## T05 ? theorem class P

Define the centered semiprime residue variance

`V_d=sum_r |F_d(r)-T12/phi(d)|^2`.

Exact multiplicative Plancherel:

`V_d=1/phi(d) sum_{chi != chi0}|P1(chi)P2(chi)|^2`.

So centered variance and mixed same-character cross-fourth are identical.

Grouping by integer product `c_n` and using product length `P^2=dH` gives exact shifted-product identity

`V_d=sum_{|k|<<H} E_k - |T12|^2/phi(d)`.

Hence a `V_d` upper bound is exactly a centered aggregate short-shift asymptotic.

Normalize `X_i(chi)=|P_i(chi)|^2/B_i`. Then `V_d/(B1B2)=phi(d)^-1 sum X1X2`; Markov gives the joint-large-spectrum intersection bound, and dyadic integration conversely recovers `V_d` up to logarithms. Thus G935 is another coordinate of P.

Frozen G937 shows direct mask-aware h-Poisson + positive Cauchy returns `sqrt(d H V_d)`. It is also P.

## T06 ? P saturation

For equal prime weights, P is the self fourth moment. Since `P<d`, exact nonprincipal second moment and Cauchy give a lower floor `V_d >> P^2/log^2P` on nondegenerate symmetric cells. Therefore uniform variance exponent `B>2` is impossible in the standard prime normalization.

But the linear bound square-roots `V_d`, and G927's full ledger requires `B>=2+2(C_sp+delta)` to leave a robust final negative log after the Route125 physical log and restoration. Hence the generic diagonal-strength self-fourth theorem is log-exhausted.

This is not a universal lower bound for every unequal mixed pair. Any extra mixed cancellation would itself be a stronger new covariance theorem.

## T07 ? theorem class R

Before complete Parseval, keep the inverse-prime sample

`M_d^samp=sum_{p2}|A_d(bar p2)|^2`.

Frozen G933 gives `M_d^samp=n2 E_d + D_d`, where the density main is power-smaller than `dE_d`, and

`D_d=sum_{k!=0} C_d(k) muhat_d(k)`.

Sample Parseval gives `sum|muhat|^2=d n2(1-n2/d)`. The G933 matrix energy bound is therefore a genuine pre-completion route.

Exact additive Parseval also gives

`sum_x ||A_d(x)|^2-E_d|^2 = d sum_{k!=0}|C_d(k)|^2`.

This is a centered additive fourth moment of the `(h,p1)` Fourier polynomial, distinct from the multiplicative semiprime fourth moment P. R retains room for logarithmic gain because its density main is power-small relative to complete Parseval.

## T08 ? theorem class S

Frozen G876 common-space compression gives

`A_{N,j}(p1,p2)=sum_d mu(d) W_{d,j}(1_{d|N-jp1p2}-1/phi(d))`.

Centered divisor covariance, whole-block Kloosterman pullback, and same-character cross-conductor covariance are exact coordinates of this same signed object.

Frozen G930 gives the exact positive CRT covariance and primitive-conductor diagonalization. Shared gcd M?bius signs square away; an odd dyadic top shell contains a primitive `b=1` lift with no cross-lift sign cancellation. G876 independently shows `mu(d)` is merely a unitary gauge while levels remain orthogonal. Thus a successful S theorem must obtain cancellation before a positive level norm.

## T09 ? factor entropy classification

Frozen G926: fixed `omega(d)<=K` sectors have genuine `1/log Q` sparsity, but fixed omega has constant M?bius sign. High omega does not imply theorem-legal balanced factor entropy. A general-modulus multilinear implementation requires theorem-prescribed independent anti-concentrated factors and the necessary volume `2 beta gamma k<1`.

Therefore factor entropy is a possible proof mechanism inside S, not a third canonical theorem family.

## T10 ? provisional siblings

- G925: useful tail independently reproved.
- G929: shell-first chronology independently derived from frozen G826/G873/G875/G928.
- G931: classified only provisionally as an S implementation.
- G934: classified only provisionally as an R implementation/no-go.

No proved G998 statement uses any of these four as evidence.

## T11 ? diagnostic

Created `CHECKER.py` and `CHECKER.txt`. It checks only finite/exponent sanity:

- `P^2=QH`;
- retained-v `v^-5/2` and `Q^2` exponents;
- numerical `V^-3/2` tail bound;
- `delta_K<eta` on M2;
- P's `B>2` robust-log requirement;
- shifted-product relative-error exponent;
- primitive top lift `b=1` geometry;
- a toy signed-cancellation vs positive-energy countermodel.

Recorded output ends:

`G998 exact/exponent diagnostics PASS`.

## T12 ? final classification before freeze

Canonical geometric survivor for each requested final `R`:

- `1<=v<=L^{B_v(R)}`;
- exact `q=Gamma tcwxy~Q`, `Gamma=Avg`;
- G875's piecewise hard-active collar;
- literal primitive/full-active `v=1,x~Q` core remains.

Canonical analytic classes:

- **P** completed per-level centered variance/fourth moment: exact/equivalent formulations, but generic self-fourth is diagonally saturated and log-exhausted.
- **R** restricted inverse-prime sampling matrix before complete Parseval: genuinely distinct and live.
- **S** signed cross-level centered covariance before positivity: genuinely distinct and live.

Minimal successor set: **S or R**. High-Omega factor entropy is a method inside S; G874/G928 is bookkeeping; G931/G934 are provisional implementations.

M2 remains OPEN. Goldbach remains OPEN.

## T13 — pre-freeze hostile audit

Re-ran CHECKER: PASS. Verified G868 directly supports the Route125 +L / 1/log P cancellation and the remaining fixed positive polylogarithmic tensor/localizer budget. Re-read the class-P saturation section: the lower floor is explicitly restricted to symmetric nondegenerate legal prime cells and no impossibility claim is made for every unequal mixed pair. Corrected one notation typo (log P \asymp L). No mathematical claim changed. RESULT is now ready to freeze.

