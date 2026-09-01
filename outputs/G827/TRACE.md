# G827 TRACE

## T0 — assignment and scope

Task: `tasks/G827.md`, “Average Korolev-Changa inverse-prime bound over material h”.

Hard constraints observed:

- fixed adversarial even `N`;
- no target averaging used as a positive substitute;
- no Lean/lake;
- no push/reset/rebase/clean;
- writes restricted to `outputs/G827`;
- physical `h` mask retained;
- unfinished siblings were not used as mathematical inputs.

A durable Local Shell logical session was started and bound to durable child `goldbach-g827-260901`.

## T1 — governing files and frozen predecessors

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G827.md`;
- frozen G742, G790, G794, and the relevant G789 context.

Hash checks before use:

- G742 actual = recorded = `3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e`;
- G790 actual = recorded = `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- G794 actual = recorded = `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`.

Key inherited normalization:

`Q=N^(1/2), P=Q^beta, H=Q^(2 beta-1), P^2=QH, 4/7<beta<7/12`.

After G790 coherent contraction:

`F_d(h)=sum_{p~P} b(p) e_d(C_d h inv(p))`, with top divisor `d=r~Q` coefficient exactly `1` in the divisor shell.

The nonzero primitive-character support implies `(Nhsp1p2,r)=1`, so on the physical block `(h,r)=1`; G742 also retains `(h,s)=1` exactly.

## T2 — independent primary-source audit

Searched current literature/web and opened the official MathNet record and full-text PDF for:

M. A. Korolev and M. E. Changa, *New Estimate for Kloosterman Sums with Primes*, 2020.

The official current record confirms:

- arbitrary integer modulus `q`;
- `T_q(X)=sum' Lambda(n)e_q(a inv(n))`, `(a,q)=1`;
- range `q^(1/2+eps) <= X <= q^(3/2)`;
- Theorem 1 five-branch fixed-power estimate.

The PDF page containing Theorem 1 was visually inspected. The paper remains live in the 2026 MathNet archive; no erratum, correction, or withdrawal notice for this article was found.

Also inspected the PDF page containing the reciprocal-energy lemmas:

- Lemma 2 (Heath-Brown):
  `I_2 <= X^2 q^delta (X^(3/2)/sqrt(q)+1)` for reciprocal four-term congruence;
- Lemma 3 (Bourgain-Garaev):
  `I_k <= C_k (log X)^(k^2) X^k (X^(2k-1)/q+1)`.

The page visibly confirms that the congruences are in **inverse residues**.

## T3 — pointwise Korolev–Changa baseline

Use the already hostile-certified specialization

`alpha_K=(29-5 sqrt(33))/8 = 0.0346483459...`

`kappa=alpha_K/20 = 0.001732417295...`

so on the top shell

`|F_r(h)| << P Q^(-kappa+o(1))`.

Positive summation over the `H` physical h-values gives

`H P Q^(-kappa+o(1))`.

To remove G794's missing H-restoration, the h-summed object needs to be `<= P Q^o(1)` at power level.

Residual pointwise loss exponent:

- beta=4/7: `1/7-kappa = 0.14112472556...`;
- beta=7/12: `1/6-kappa = 0.16493424937...`.

## T4 — exact L2 orthogonality

On `d=r~Q`, eventually `2P<r`. Distinct dyadic primes give distinct inverse residues modulo r.

Therefore exactly

`sum_{u mod r}|F(u)|^2 = r sum_p |b_p|^2`.

Put the exact mask into

`c_h=a_h 1_(h~H)1_((h,sr)=1)`.

Then

`|sum_h c_h F(h)| <= H^(1/2) (r sum|b|^2)^(1/2)`.

At power level this is `(H Q P)^(1/2)=P^(3/2)` because `H=P^2/Q`.

Comparison:

- trivial h restoration: `HP=Q^(3 beta-1)`;
- L2: `Q^(3 beta/2)`;
- L2/trivial: `Q^(1-3 beta/2)`, exponent from 1/7 down to 1/8.

Thus L2 is worse than trivial throughout M2.

The additive large sieve gives `(r+H)sum|b|^2`; since `H<<r`, it reproduces the same conductor obstruction.

## T5 — fourth moment from the paper's reciprocal-energy lemma

For the prime subset, weighted reciprocal additive energy is bounded by the all-integer `I_2` up to fixed logs.

Complete fourth moment:

`sum_{u mod r}|F(u)|^4 <= r P^2 r^delta (P^(3/2)/sqrt(r)+1) L^C`.

Since `P^(3/2)/sqrt(r) -> infinity` in M2,

`sum |F|^4 <= P^(7/2) r^(1/2+delta)L^C`.

Hölder on the physical short interval:

`S_h <= H^(3/4) P^(7/8) r^(1/8+delta/4)L^C`.

At `r~Q` this has exponent `19 beta/8 - 5/8 + o(1)`.

Relative to trivial `HP`, loss exponent is

`(3-5 beta)/8`.

Across M2:

- beta=4/7 -> `1/56 = 0.017857...` worse than trivial;
- beta=7/12 -> `1/96 = 0.0104167...` worse than trivial.

Break-even with trivial is beta=3/5, outside M2.

Relative to the full-H target `P`, loss exponent is `(11 beta-5)/8`:

- lower edge `9/56 = 0.160714...`;
- upper edge `17/96 = 0.177083...`.

Full-H payment by this mechanism would require beta<=5/11, impossible in M2.

## T6 — higher moments from Bourgain-Garaev

For fixed k>=3, on `r~Q`, `P^(2k-1)/r >>1`.

Thus

`sum_{u mod r}|F(u)|^(2k) <= P^(3k-1)L^C_k`.

Hölder gives

`S_h <= H^(1-1/(2k)) P^((3k-1)/(2k))L^C_k`.

Relative to `HP`, ratio

`(P^(k-1)/H)^(1/(2k))`.

For k=3, using `P^2=QH`, this is exactly `Q^(1/6)` worse than trivial. It deteriorates for k>=4.

Therefore the special k=2 Heath-Brown input is the only close moment, and it still fails.

## T7 — interpolation and masks

Combining any finite p-moment with the KC L-infinity cap cannot beat the minimum endpoint L1 bound; the log exponent is affine under interpolation.

All finite-moment endpoints are worse than trivial, while KC pointwise saves `Q^-kappa`. Hence KC pointwise remains best.

Mask audit:

- `(h,s)=1` and `(h,r)=1` are kept in the physical coefficient;
- enlarging a nonnegative moment to all residues is an upper bound, not a deletion in the original sum;
- exact Mobius expansion of `(h,s)=1` costs only polylog because `s<=L^B`.

Thus the negative result is not caused by dropping the mask.

## T8 — source bilinear lemma mismatch

Korolev-Changa's proof also has bilinear phases of inverse-product type `e_q(a inv(mn))`.

The physical phase is `e_d(C h inv(p))`.

Setting m=h would invert h and give the wrong phase. Reparameterizing m=inv(h) mod d destroys the required dyadic interval geometry. No legal direct attachment was found.

## T9 — classification

Proved no-go for:

- complete h orthogonality;
- additive large sieve;
- the paper's available reciprocal-energy L4 mean;
- its higher L^(2k) means;
- interpolation of those with the KC pointwise theorem.

Best tested bound on the dangerous top shell is still the original pointwise KC bound summed over H.

Not ruled out:

- new short-h reciprocal-prime restriction/dispersion theorem;
- joint h x p1 x p2 theorem;
- cancellation across signed divisor shells;
- exact mask-aware h-Poisson.

No target averaging over N was used.

M2 OPEN. Goldbach OPEN.

## T10 — diagnostic exponent checker

`CHECKER.py` records and checks all rational edge exponents and the KC numerical constant. Finite computation is diagnostic only; the inequalities in RESULT.md are symbolic.

## T11 — completion

Final hash/freeze/scope/secret/durable-completion evidence is appended after validation. RESULT.md is not modified after freezing.


### Final validation and durable completion evidence

Final frozen `RESULT.md` SHA-256:

`433a1303600478faf044d41cd06d8f35ffac3330dd8d0fd2631689fef72e2002`

`RESULT.sha256` records the same digest and `RESULT.md` is read-only.

Pre-completion validation:

- `python outputs/G827/CHECKER.py`: `ALL_G827_DIAGNOSTICS_PASSED`;
- UTF-8 hygiene: PASS for RESULT/TRACE/CHECKER;
- scoped `git diff --check -- outputs/G827 tasks/G827.md`: clean;
- child-owned writes are only under `outputs/G827`;
- secret scan on `outputs/G827/**`: no findings;
- no Lean/lake; no push/reset/rebase/clean.

`lws child-complete goldbach-g827-260901` succeeded:

- durable task status: `completed`;
- completion ref: `sha256:433a1303600478faf044d41cd06d8f35ffac3330dd8d0fd2631689fef72e2002`;
- generation: `0`;
- protocol revision: `1`;
- legacy task state: `COMPLETED`.

The frozen RESULT is not modified after this point.
