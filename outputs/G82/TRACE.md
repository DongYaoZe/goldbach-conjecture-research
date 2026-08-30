# G82 TRACE — hostile audit of G80 PNT-averaging obstruction

Date: 2026-08-29
Durable child: `goldbach-g82-260829`
Logical session: `s_fcb3b5f6e8d4b92193bf025f`
Session run: `r_7659939eb99c75539c23ee16`

Scope discipline: only `outputs/G82` is written by this child. No Lean/lake command was run. No push was performed.

## 0. Session / protocol setup

Started a NEW durable logical Local Shell MCP session in Goal mode, then bound it with

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g82-260829 --session-id s_fcb3b5f6e8d4b92193bf025f`

Binding succeeded.

Read:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G82.md`
- predecessor task/results G70, G74, G78, G79, G80, G81
- both Route006 formulations:
  - `synthesis/PARENT_ROUTE_006_BV_signed_scalar_criterion.md`
  - `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`
- `synthesis/PARENT_ROUTE_014_budgeted_one_hole_extremizer.md`
- `synthesis/PARENT_ROUTE_053_reciprocal_high_divisor_log_difference.md`
- support chain needed to reconstruct the canonical cell:
  - `synthesis/PARENT_ROUTE_035_canonical_omega4_two_dimensional_upper_sieve.md`
  - G54 and G57 results
- G80 TRACE as an audit trail, not as authority.

## 1. Primary-source checks actually used

Checked theorem statements / source formulas directly rather than relying only on predecessor summaries.

1. **J. Wu, Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2** (arXiv:0709.3764 / published version):
   - Lemma 2.2 is a one-sided inequality.
   - Its `-2 Upsilon_7` coefficient and U7 ordered support are as recorded by G70/G79.
   - In the proof, a nonnegative term is explicitly dropped before the final certificate, confirming that the Wu coefficient zero is not an equality that can be multiplied by a sign-changing Route006 weight.

2. **R. Li, On Chen's theorem, Goldbach's conjecture and almost prime twins II** (published 2026; source PDF used by G79):
   - checked the displayed switching/sieve section and equation (28), which gives the `1.30656 C(N)N/log^2 N` bound for Li's `S_11` functional.
   - This is a different unweighted sieve functional from the Route006 low physical remainder.

3. **Huang–Li primary TeX** (`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`):
   - checked the Goldston–Yildirim type lemma with `log N << log R` and
     `sum mu(d)/phi(d) = O(exp(-c sqrt(log R)))`.
   - This supports the legal parent workflow of removing the whole root-block mean before the physical reciprocal reorganization; it does not give factor-restricted mean cancellation.

4. **Assing–Blomer–Li, Uniform Titchmarsh divisor problems** (`literature/assing_blomer_li_2005.13915.tex`):
   - Theorem `thm-a`: shifted `Lambda * tau` has an explicit nonzero main term plus arbitrary logarithmic saving in the error.
   - Theorem `PrimeAp`: strong AP distribution with specific modulus/residue structure.
   - Neither says the ordered quarter-quarter-half prime cell has zero physical density.

5. **Maynard II, Well-factorable estimates** (cached primary text):
   - checked the well-factorable / triply well-factorable hypotheses and the fixed-residue nature of Theorem 1.1.
   - It does not directly cover a growing Goldbach residue `a=N` with the needed selector.

6. **Maynard III, Uniform residue classes** (cached primary text):
   - Theorem 1.1 has complete residue uniformity but requires a factor near the `x^(1/10)` scale.
   - Theorem 1.2 obtains a good error with genuine three-factor modulus geometry.
   - The balanced rough semiprime `p1 p2`, with both factors `x^(1/4+o(1))`, has the wrong divisor geometry.

7. **Fouvry–Radziwill** (`literature/fouvry_radziwill_1811.08672/FouvryRadzi7.tex`):
   - checked Corollary `corollary4` for `Omega(n)=k`, `k>=2`, and Proposition `pr:prep`.
   - Their centered almost-prime distribution leaves the natural main density; the paper explicitly notes the prime `k=1` analogue is not handled by that corollary.

8. **Iwaniec, The large sieve with prime moduli** (Rev. Mat. Iberoam. 38 (2022)):
   - Theorem 2 has true-order `Q^2/log D`, under rough-support conditions, with `D=Q/sqrt(N)`.
   - Theorem 4 reaches `Q^2/log Q` at `N=Q^2` only after inserting the crop `1-log n/log N` plus its support condition.
   - These are discrepancy/large-sieve estimates, not a mechanism to cancel a sign-definite physical main density.

9. **Lichtman, Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier** (cached primary text):
   - checked Theorem 1.2 / normalization table: the `3.3907` Goldbach upper-bound constant is a different sieve functional, not a constant for G80's isolated low remainder.

10. **Runbo Li 2026, Primes in arithmetic progressions to large moduli and refinements of Harman's sieve** (arXiv:2602.20917, current v6 metadata/source interface checked):
   - relevant flexible-modulus results are of the fixed-residue type emphasized in G81; they do not by themselves give the varying-target `a=N` theorem required for the fixed-target cell.

The PNT averaging proof itself only needs the ordinary prime number theorem in fixed-ratio intervals (equivalently the PNT plus partial summation / Chebyshev theta asymptotics), not any of the above deep AP theorems.

## 2. Reconstruction of the exact Route053 low object

On squarefree Route006 support, write

`m=N-n=kd`.

The physical ordered coefficient is exactly

`-mu(d) log d`,

and the triangular moving endpoint is equivalent to

`d>alpha`, where `alpha=sqrt(N)/(log N)^L`.

For the canonical ordered three-prime complement

`m=p1 p2 p3`, `p1<p2<p3`,

with `p1p2>alpha` and `p3>alpha`, the two mutual-high ordered terms are

- `k=p3, d=p1p2`: `-log(p1p2)`;
- `k=p1p2, d=p3`: `+log p3`.

Their Route053 pair is `log(p3/(p1p2))`.

The remaining high-divisor terms have complementary moduli `k=1,p1,p2`:

- `k=1, d=p1p2p3`: `+log(p1p2p3)`;
- `k=p1, d=p2p3`: `-log(p2p3)`;
- `k=p2, d=p1p3`: `-log(p1p3)`.

They sum exactly to

`-log p3`.

Therefore the isolated canonical low physical remainder after the whole root mean is handled is

`L_low(N) = - sum_C Lambda(N-p1p2p3) log p3`,

where `C` retains the canonical ordering/squarefree/root support and exact Route006 moving endpoints. This is an uncentered physical remainder; no factor-restricted `-1/phi(k)` mean is being silently introduced.

## 3. Hostile support test of G80's four-prime boxes

G80 chooses, for large `X`, independent primes

- `p1 in [0.60 X^(1/4), 0.61 X^(1/4)]`,
- `p2 in [0.70 X^(1/4), 0.71 X^(1/4)]`,
- `p3 in [0.45 X^(1/2), 0.46 X^(1/2)]`,
- `q  in [1.00 X, 1.01 X]`,

and defines

`m=p1p2p3`, `N=m+q`.

Independent recomputation:

- `m in [0.189000, 0.199226] X`;
- `N in [1.189000, 1.209226] X`;
- target interval width `0.020226 X`;
- number of even targets `<= (0.010113+o(1)) X`.

### Order / squarefree / canonical geometry

For large X all four primes are odd, so N is even. The p1 and p2 intervals are disjoint and quarter-scale, while p3 is half-scale; hence

`p1<p2<p3`

and the factorization is squarefree and canonically ordered. Unique factorization plus disjoint boxes removes any label ambiguity.

The Wu/U7 lower exponent is

`g=1/2-3/11.49 = 0.238903394256...`.

Since `1/4-g = 0.011096605744...>0`, the selected `p1` (and hence p2) exceeds `N^g` by a fixed power for all large X. The U7 upper condition `p2<(N/p1)^(1/2)` has exponent `1/4<3/8` and is satisfied with enormous room. Thus the boxes are not merely heuristic `N^(1/4)` boxes; they sit inside the stable canonical ordered support eventually.

### Root band / moving endpoint

`p1p2 in [0.42,0.4331] sqrt(X)` and `p3 in [0.45,0.46] sqrt(X)`.

Since `N~X`, for fixed L both exceed

`alpha(N)=sqrt(N)/(log N)^L`

and are below `K=N/alpha=sqrt(N)(log N)^L` for large X. Hence both mutual-high orientations really occur.

For the low terms, the actual high divisors are

- `m ~ X`,
- `p2p3 ~ X^(3/4)`,
- `p1p3 ~ X^(3/4)`.

Each exceeds alpha by a power. Therefore the exact moving endpoint does not remove any of `k=1,p1,p2`.

### Coprimality and proper prime

Because `q>X>m`, q is distinct from p1,p2,p3 and

`gcd(m,N)=gcd(m,m+q)=gcd(m,q)=1`.

Thus the primitive sector condition is automatic and `N-m=q` is a proper prime, not a prime-power/gcd degeneration.

### Mutual coefficient

Independent constants:

`1.039021... <= p3/(p1p2) <= 1.095238...`.

So `log(p3/(p1p2))=O(1)` on the selected family while the low coefficient is `-log p3=-(1/2+o(1))log X`.

No support mismatch was found.

## 4. Singular factor audit

Fix `A=p1p2` and consider the two prime forms

`L1(t)=t`, `L2(t)=N-At`.

On the primitive sector `(A,N)=1`, the number of roots mod an odd prime ell is

- 2 if `ell` does not divide `AN`;
- 1 if `ell|AN`.

At ell=2, because A is odd and N is even, there is one root.

Thus the standard two-form singular series is exactly

`S(A,N)=2 C2 * product_{ell|AN, ell>2} (ell-1)/(ell-2)`,

with `C2=product_{ell>2}(1-1/(ell-1)^2)` under this convention.

This verifies G80's local factor. It is positive and may have a Goldbach-type `N` correction growing slowly with the small-prime support of N.

Crucially, **this singular factor is not used in the PNT averaging lower bound at all**. The average proof defines N from independent primes and counts genuine contributions directly. So no unproved prime-pair asymptotic or singular-series lower bound is hidden in the obstruction.

## 5. Exact summation interchange / collision audit

For N in the target interval,

`-L_low(N) = sum_C Lambda(N-p1p2p3) log p3 >= 0`.

All sums are finite. Restrict to the selected four-prime boxes. Every selected quadruple produces a legal term with `N=m+q` and weight

`(log q)(log p3)>0`.

Therefore

`sum_{N even in T_X} (-L_low(N))`

is at least the sum of `(log p3)(log q)` over all selected quadruples.

No injectivity of the map quadruple -> N is needed. If several different triples give the same N, they are different summands of `L_low(N)` and should add. Conversely, for fixed `(N,p1,p2,p3)`, q is forced to be `N-p1p2p3`, so a selected contribution is not counted twice as the same summand.

Thus the finite interchange / reindexing is exact and safe; nonnegativity makes the restriction an inequality in the correct direction.

## 6. Independent PNT average

Fixed-ratio PNT gives

`#I1 = (0.04+o(1)) X^(1/4)/log X`,

because the interval width is `0.01 X^(1/4)` while `log(X^(1/4))=(1/4)log X`. Similarly

`#I2 = (0.04+o(1)) X^(1/4)/log X`.

Chebyshev-theta PNT gives

`sum_{p3 in I3} log p3 = (0.01+o(1)) X^(1/2)`,

`sum_{q in Iq} log q = (0.01+o(1)) X`.

Therefore

`sum_N (-L_low(N)) >= (1.6e-7+o(1)) X^2/log^2 X`.

The even target count is `(0.010113+o(1))X`, hence for some even N in the interval

`-L_low(N) >= (1.582122...e-5+o(1)) X/log^2 X`.

Since `N<=1.209226X` and `log N/log X ->1`, the asymptotic coefficient in `N/log^2 N` units is still positive (`~1.308e-5` before shrinking for the o(1)). For example, after taking X sufficiently large one may choose a very conservative absolute constant such as `c=10^-6`.

### Infinitely many *distinct* N

This is the one sentence G80 should have made explicit. The existence of one target for every sufficiently large real X does not, by itself, syntactically state distinctness. Repair it by taking

`X_j=2^j`.

The corresponding target intervals

`[1.189 X_j, 1.209226 X_j]`

are pairwise disjoint (indeed the threshold ratio is only `1.209226/1.189 = 1.0170109...`). For every sufficiently large j the PNT argument supplies an even `N_j` in the j-th interval, hence the N_j are distinct and

`L_low(N_j) <= -c N_j/log^2 N_j`.

This is a minor omitted explicit subsequence argument, not a flaw in the obstruction.

## 7. Attempted refutations and disposition

1. **Wrong canonical box?** Refuted. The boxes eventually satisfy the U7/Wu ordered-factor and root-band inequalities with power room.
2. **Ordering / repeated-prime overcount?** Refuted. Disjoint prime boxes give strict order and squarefree support.
3. **Primitive/gcd exception?** Refuted. `q>X>m` forces gcd 1.
4. **Moving endpoint lost under rectangularization?** Refuted. Every relevant high divisor satisfies `d>alpha` directly.
5. **Sign error in low recombination?** Refuted. Exact sum is `-log p3`.
6. **Tuple collisions invalidate the N average?** Refuted. Collisions create additional distinct summands at the same N; they do not cause illegal overcount.
7. **Hidden prime-pair conjecture / singular-series lower bound?** Refuted. The construction uses four independent prime boxes and the ordinary PNT only.
8. **PNT constant arithmetic error?** Refuted. Independent calculation reproduces `1.6e-7` total coefficient and `1.5821e-5` pigeonhole coefficient.
9. **Average only gives finitely many repeated N?** Repaired explicitly by disjoint geometric X_j.
10. **Does this prove a lower bound for every fixed N?** No. It proves infinitely many N / failure of a uniform all-even little-o, which is strictly weaker than a pointwise all-N lower bound.

## 8. G81 conflict

G81 correctly shows that existing fixed-target AP/sieve theorems do not prove a lower bound of main scale for an arbitrary prescribed N, and correctly identifies the parity-sensitive prime-pair bottleneck in that fixed-target formulation.

But it then concludes that `R_low=o(N/log^2 N)` is “not mathematically refuted.” That conclusion is wrong **if the statement means the uniform/asymptotic all-even claim G80 actually attacked**.

A uniform statement

`L_low(N)=o(N/log^2 N)` as even `N->infinity`

means that the normalized ratio tends to zero along *every* sequence of even N. G80's PNT average, once the support checks above are made and the disjoint X_j sentence is supplied, produces an infinite sequence with normalized negative magnitude bounded below by a positive constant. That is a direct mathematical refutation.

G81's fixed-target caveat remains true for stronger/different claims:

- no main-scale lower bound is proved for every sufficiently large even N;
- no such bound is proved for a prescribed arbitrary N;
- no such bound is proved along the hypothetical Goldbach-counterexample subsequence.

The error is conflating those stronger fixed-target statements with the uniform all-even little-o statement.

## 9. Parent-facing scope

What is proved:

- isolated canonical low physical remainder cannot be declared uniformly `o(N/log^2 N)` over even N;
- infinitely many admissible even N have a negative main-scale low remainder;
- the Route053 reciprocal root pairing transports, rather than destroys, the derivative logarithm.

What is not proved:

- a lower bound of this size for every fixed N;
- a lower bound on hypothetical Goldbach counterexamples;
- a universal one-sided constant comparable to or exceeding the Route010/014 budget `2 e^gamma log 2 = 2.4690906498...`;
- that cross-sector signed cancellation is impossible;
- Goldbach.

The appropriate parent conclusion is therefore: **the isolated-low-remainder little-o subroute is dead, but a larger signed reorganization or genuinely counterexample-specific estimate remains logically open.**
