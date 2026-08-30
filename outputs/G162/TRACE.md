# G162 TRACE — hostile audit of the symmetric two-Möbius additive-product coordinate

Date: 2026-08-29
Durable child: `goldbach-g162-260829`
Logical session: `s_d4bc6cab39c05fc1c8168ac7`
Run: `r_e611654ed7a5c272239800f6`

## Scope / discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G162.md` first.
- Wrote only under `outputs/G162/`.
- No Lean/lake. No push. No shared audit edits.
- Goal was adversarial: first try to show Route086 is only an exact repackaging; if so, locate the first theorem-invariant survivor rather than manufacture a hard-looking factor box that disappears under a legal recombination.

## Sources read

### Project routes

- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`
- `synthesis/PARENT_ROUTE_075_signed_buchstab_LP_dual_null_direction.md`
- `synthesis/PARENT_ROUTE_076_isolated_semiprime_shell_main_obstruction.md`
- `synthesis/PARENT_ROUTE_080_mixed_subpower_one_third_coordinate_bridge.md`
- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
- `synthesis/PARENT_ROUTE_083_hyperbolic_recombination_before_localization_rule.md`
- `synthesis/PARENT_ROUTE_084_adaptive_subpower_cutoff_window_candidate.md`
- `synthesis/PARENT_ROUTE_085_full_centered_minor_only_reduction.md`
- `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`

### Prior audits

Read the available requested results:

- `outputs/G126/RESULT.md`
- `outputs/G131/RESULT.md`
- `outputs/G138/RESULT.md`
- `outputs/G144/RESULT.md`
- `outputs/G145/RESULT.md`
- `outputs/G146/RESULT.md`
- `outputs/G147/RESULT.md`
- `outputs/G148/RESULT.md`
- `outputs/G150/RESULT.md`
- `outputs/G151/RESULT.md`
- `outputs/G152/RESULT.md`

`outputs/G149/RESULT.md` does not exist in this workspace; an explicit read returned `Path not found`. I did not invent a replacement.

### Primary theorem texts checked

1. Assing–Blomer–Li, local TeX `literature/assing_blomer_li_2005.13915.tex`:
   - `PrimeAp` (prime distribution averaged over moduli),
   - `TypeII` (product sequence in AP through `u_R`),
   - `thm1` (automorphic shifted convolution with a ternary product),
   - surrounding discussion of Topaçoğulları.
2. Bettin–Chandee, local compressed primary TeX `literature/bettin_chandee_1502.00769_source`:
   - theorem `thm:boundTri` on trilinear Kloosterman fractions;
   - proof outline explicitly starts by Cauchy–Schwarz and then separates diagonal/off-diagonal pieces.
3. Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997): primary theorem statement checked (Theorems 1–3); Theorem 2 is the balanced reciprocal-phase estimate. The paper explicitly begins the relevant argument with Cauchy.
4. Topaçoğulları, *The shifted convolution of generalized divisor functions*, arXiv:1605.02364 / QJM-era primary text:
   - Theorem 1.1 and Lemma 2.1 structure checked;
   - objects are `d_k(n)d(n+h)` / opened divisor variables, not arbitrary signed Möbius coefficients;
   - the difficult range is handled after Cauchy/merging variables.
5. Maynard primary source as extracted under `outputs/G127/sources/maynard_III/Uniform.tex` (source of the local `literature/maynard_2006.08250_source.tar` line):
   - Type-II propositions are modulus-averaged AP discrepancy estimates with factorization/range hypotheses;
   - balanced terms require extra residue/factorization structure.
6. Wright, local primary TeX `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`:
   - main problem is again AP discrepancy averaged over `q`;
   - source explicitly states that no fixed positive beyond-square-root delta is known for the prime convolution `alpha_m=mu(m), beta_n=log n` in that AP problem.

## T01 — exact algebra: no gain has yet occurred

Route086 uses

\[
(\mu*\log)(n)=\Lambda(n),\qquad
(\mu*G_N)(m)=\Lambda(m)+\mathfrak S(N)\mu(m),
\]

where `G_N(1)=S(N)` and `G_N(d)=log d` for `d>1`. Therefore

\[
T_N:=\sum_{ab+cd=N}\mu(a)\mu(c)\log b\,G_N(d)
=r_\Lambda(N)+\mathfrak S(N)C_\mu(N).
\]

This is an exact identity. It contains no estimate and no cancellation not already present in the two original convolutions.

Two immediate decompositions are important:

- `d=1` gives, after fully recombining `ab`,
  \[
  \mathfrak S(N)\sum_c\mu(c)\Lambda(N-c)=\mathfrak S(N)C_\mu(N).
  \]
- `d>1`, after fully summing the `c,d` factorization, is exactly `r_Lambda(N)`.

Thus the symmetric coordinate does not remove either member of the Route085 centered pair. It only expands them into divisor coordinates.

## T02 — which localizations commute with convolution

Let a smooth weight depend only on a product, e.g. `W(ab)`. Then

\[
\sum_{ab=n}\mu(a)\log b\,W(ab)=W(n)\Lambda(n).
\]

So a **product-only localization** commutes with the convolution.

By contrast, a genuine factor box `W_A(a)W_B(b)` gives the truncated coefficient

\[
\lambda_{A,B}(n)=\sum_{ab=n}\mu(a)\log b\,W_A(a)W_B(b),
\]

which is not `Lambda(n)`. Recombination is restored only after summing all factor boxes forming a partition of unity. Exactly the same warning applies to `(c,d)`.

Consequences:

1. dyadic factorization is exact only after all boxes are retained;
2. a box that appears difficult is not a robust survivor if summing an entire convolution side first makes it easy;
3. Mellin separation of a product weight is legal, but it merely rewrites the same product localization and gives no cancellation by itself;
4. Cauchy before summing the divisor decomposition destroys the Möbius sign information which Route083/G152 insist must be preserved;
5. swapping the two product sides is genuinely symmetric only in the `d>1` part. The `d=1` atom breaks the formal symmetry because `G_N(1)=S(N)` whereas `log 1=0`.

This noncommutation is the main reason a naive four-box phase diagram can overstate progress.

## T03 — exponent geometry and a genuine easy region

Consider a smooth box

\[
a\asymp A,\quad b\asymp B,\quad c\asymp C,\quad d\asymp D,
\]

in the two-macroscopic-product regime

\[
AB\asymp N,\qquad CD\asymp N.
\]

Write

\[
A=N^\alpha,\ B=N^\beta,\ C=N^\gamma,\ D=N^\delta,
\]

so, up to dyadic constants,

\[
\alpha+\beta=1,\qquad \gamma+\delta=1.
\]

For fixed `(a,c)`, put `g=(a,c)`. If `g|N`, solutions of

\[
ab+cd=N
\]

run on a one-dimensional lattice

\[
b=b_0+(c/g)t,\qquad d=d_0-(a/g)t.
\]

In the macroscopic box the available `t`-length is of order

\[
\frac{Ng}{AC}.
\]

Smooth summation in `t` therefore has a zero-frequency main plus an `O(1)` boundary/discretization error for each `(a,c)`; the two log weights cost at most `O(L^2)`. Summing this error absolutely over `a,c` gives

\[
E_{A,C}\ll AC\,L^2.
\]

Hence whenever

\[
AC\le \frac{N}{L^{3+K}}
\]

for any fixed `K>0`, the **geometric discrepancy** is `o(N/L)`. In fixed-power exponent language, every region

\[
\alpha+\gamma\le 1-\eta
\]

has a power-saving discrepancy.

Important hostile caveat: this does **not** say the box itself is negligible. Its zero-frequency arithmetic main must be retained and may cancel only after recombining other boxes. What is proved here is only that this region can be asymptotically evaluated cheaply enough; it is not the missing parity-breaking theorem.

The direct lattice method loses its automatic saving on the critical/sparse side `AC \gtrsim N`, i.e. `alpha+gamma >= 1`.

## T04 — reject the tempting false survivor `b=d=2`

If one freezes `b=d=2` before recombination, one sees

\[
(\log 2)^2\sum_{a+c=N/2}\mu(a)\mu(c),
\]

which looks like an unproved binary Möbius correlation. This is **not a theorem-invariant survivor**.

The reason is that fixing `d=2` still permits the entire first convolution `(a,b)` to be recombined. Doing so gives

\[
U_2(N)=(\log 2)\sum_c\mu(c)\Lambda(N-2c).
\]

Because `N` is even, `N-2c` is even. Therefore `Lambda(N-2c)` vanishes unless `N-2c` is a power of `2`. There are only `O(L)` such values and each has weight `O(L)`, so

\[
U_2(N)\ll L^2.
\]

The apparent `mu*mu` obstacle at `b=d=2` was created by a noncommuting factor localization and disappears under a legal, sign-preserving recombination. This is precisely the kind of false obstruction G162 was supposed to reject.

The same parity observation kills any fixed **even** `d` after recombining the first side.

## T05 — first robust d>1 survivor: the odd boundary `d=3`

Now freeze only `d=3`, but **sum the entire `(a,b)` convolution first**, which is a legal operation because no `(a,b)` factor localization is retained. One obtains

\[
U_3(N)
=(\log 3)\sum_{c}\mu(c)\Lambda(N-3c).
\]

To stay away from physical endpoints, insert a fixed smooth `w` supported, for example, in

\[
\frac1{12}\le c/N\le \frac16.
\]

Then both product sides remain macroscopic:

\[
3c\asymp N,\qquad N-3c\asymp N.
\]

The localized target is

\[
U_{3,w}(N)
=(\log 3)\sum_c\mu(c)\Lambda(N-3c)w(c/N).
\]

For even `N`, parity does not kill this: odd `c` give odd `N-3c`, so a full prime-sized family remains.

This is the first robust survivor I found. It is robust in the following precise sense:

- recombining `(a,b)` has already been done;
- any operation confined to the fixed `d=3` strip leaves a fixed-target Möbius–prime affine correlation;
- the only exact recombination that removes it is to sum across **all** `d`-factor boxes on the second product side, thereby undoing the `d` localization and reconstructing `Lambda(cd)`, i.e. returning to the original Goldbach convolution.

So `d=3` is not an artifact like `b=d=2`.

### Major/minor status

The `mu(c)` exponential sum has Davenport/Siegel–Walfisz arbitrary-log decay on the standard polylogarithmic major arcs. Thus this fixed-`d` correlation has no large forced major-arc main of the semiprime-shell type in G138. Its obstruction is a pointwise **minor/coupled** correlation.

A sufficient missing estimate for this strip is already

\[
U_{3,w}(N)=o(N/\log N),
\]

uniformly for even `N` (an arbitrary-log bound would be more than enough).

I did not find such a pointwise theorem among the cited literature.

## T06 — theorem-by-theorem hostile stress test

### ABL prime-AP theorem

ABL `PrimeAp` averages a prime discrepancy over moduli `q <= x^{1/2+delta}` with fixed residue data. The `d=3` survivor has no outer modulus family: it is

\[
\sum_c\mu(c)\Lambda(N-3c)w(c/N).
\]

Viewing the prime variable modulo `3` does not remove the Möbius weight of the affine quotient `(N-n)/3`. `PrimeAp` has no slot for that fixed-target weight. First mismatch: **wrong geometry / absent modulus average**.

### ABL Type II

ABL `TypeII` estimates a product sequence `alpha_m beta_n` inside an AP discrepancy `u_R(...;q)` and requires a modulus average. Again, no such `q`-family exists before introducing dispersion. Introducing it requires Cauchy/dispersion first, at which point the original Möbius sign is not retained linearly. First mismatch: **post-dispersion theorem, not a pre-Cauchy fixed-target estimate**.

### ABL automorphic shifted convolution

ABL `thm1` controls a Hecke eigenvalue evaluated at `rklm+f` against three dense product variables. This is not a theorem for `mu(c)Lambda(N-3c)`, nor for two arbitrary Möbius divisor factors. First mismatch: **coefficient class**.

### Topaçoğulları

The generalized shifted-divisor theorem treats `d_k(n)d(n+h)` and its opened positive divisor-variable versions. Its difficult case is handled by Cauchy and merging divisor variables. There is no arbitrary signed `mu` coefficient slot that yields the fixed-target affine correlation above. The primary theorem's uniform shift range also does not change this coefficient mismatch. First mismatch: **divisor-function structure, not signed Möbius–prime structure**.

### Duke–Friedlander–Iwaniec

DFI Theorems 1–3 bound reciprocal Kloosterman phases

\[
\sum_{m,n}\alpha_m\beta_n e(a\bar m/n)
\]

with arbitrary coefficients. The arbitrary-coefficient feature is tempting but irrelevant until a reciprocal phase has been manufactured. Their proof explicitly starts with Cauchy. `U_{3,w}` has no reciprocal phase before dispersion. Forcing the transformation means the Möbius coefficient is squared/energetically measured and a diagonal of trivial `N`-scale appears; that is not below `N/log N`. First mismatch: **the theorem starts after the sign-preserving stage we need**.

### Bettin–Chandee

BC strengthens the reciprocal-phase bound by an extra average, but the theorem input is still

\[
\sum_{a,m,n}\alpha_m\beta_n\nu_a e(\vartheta a\bar m/n),
\]

and the primary proof outline again applies Cauchy before handling diagonal/off-diagonal pieces. There is no direct map from fixed-target `mu(c)Lambda(N-3c)` to BC that preserves the Möbius sign and has a sufficiently large independent averaging family. First mismatch: **same post-Cauchy reciprocal-phase interface**.

### Maynard

Maynard's relevant Type-II statements estimate products in arithmetic progressions averaged over factorable moduli near/beyond the square-root barrier. They are not pointwise additive correlations at one prescribed target `N`. Balanced cases need further residue/factorization hypotheses. First mismatch: **modulus-averaged AP theorem rather than fixed-target additive theorem**.

### Wright

Wright likewise studies AP discrepancy averaged over `q`, with one coefficient satisfying a Siegel–Walfisz condition. The source explicitly remarks that the full prime convolution `alpha=mu`, `beta=log` is not known with any fixed beyond-square-root delta in that AP problem. More importantly for G162, Wright still does not give a pointwise estimate for `mu(c)Lambda(N-3c)`. First mismatch: **external q-average / wrong target geometry**.

## T07 — Cauchy diagonal sanity check

For the fixed-target survivor, a direct Cauchy bound gives only the natural `N` scale. Schematically,

\[
\left|\sum_{c\asymp N}\mu(c)\Lambda(N-3c)w(c/N)\right|^2
\le
\left(\sum |\mu(c)|^2\right)
\left(\sum \Lambda(N-3c)^2 |w(c/N)|^2\right),
\]

whose square root is at best about `N L^{1/2}` at this level. Even after prime-density normalization, the diagonal energy is not naturally below `N/log N`. Thus a large Cauchy step cannot be advertised as a parity break; it merely forgets the Möbius sign and moves the problem to an energy estimate.

This is consistent with Route070/G126/G152 and with the proof architecture of DFI/BC.

## T08 — is d=1 the only obstruction?

No.

- `d=1` is the explicit centered Möbius boundary from Route085.
- `d=2` is **not** a second obstruction after legal recombination; parity makes it logarithmically small.
- `d=3` leaves the fixed-target Möbius–prime correlation `U_{3,w}(N)` and survives all cited theorem interfaces checked here.

Thus the symmetric coordinate does not reduce the problem to the single atom `d=1`.

What I have **not** proved is that a fixed-power dyadic range `D=N^delta` with `delta>0` remains uncontrolled after exploiting the average over `d`. Such an average could be genuinely helpful, and the cited AP/divisor technology is designed to exploit families. Therefore the honest statement is:

> the first certified survivor is a `D\asymp1` but `d>1` odd boundary strip (already `d=3`), not a positive fixed-power-width region.

This is enough to refute the claim “only `d=1` remains,” but not enough to claim an entire `delta>0` phase is impossible.

## T09 — comparison with Route070 / G152

Globally Route086 is **equivalent, not stronger**.

- Summing `(a,b)` recovers `Lambda`.
- Summing `(c,d)` recovers `Lambda + S mu`.
- Summing both returns exactly the Route085 centered quantity.
- The `d=3` survivor, after one legal recombination, is precisely the kind of fixed-target prime-versus-Möbius correlation whose Fourier norm obstruction is already diagnosed in G152.

Route086 does remove the visually awkward “quotient remains prime” feature of the Route070 factorization, so it is a useful coordinate for testing the literature. But it pays for that cosmetic simplification by spreading prime detection over two complete Möbius divisor sums. Existing theorems then either:

1. require recombination, which returns the original Goldbach/centered problem, or
2. require Cauchy/dispersion, which loses the signs that were supposed to be new.

So Route086 is a lateral repackaging, and as a theorem-facing interface it is arguably less sharp than Route070's specifically structured signed family.

## T10 — weakest new theorem exposed by this audit

To kill the **first** robust survivor, it would suffice to prove the following much more local statement.

### Fixed-target affine Möbius–prime cancellation (minimal local form)

For one fixed odd integer `k>=3` (already `k=3` suffices) and one fixed smooth `w` supported compactly inside `(0,1/k)`, uniformly for even `N`,

\[
\sum_c \mu(c)\Lambda(N-kc)w(c/N)
=o(N/\log N).
\]

A stronger arbitrary-log version would be ideal.

This theorem is **not claimed to close all of Route086**. It only removes the earliest invariant `d>1` boundary strip. A full closure still needs either a uniform family version across the remaining `d` ranges with summable errors, or directly the Route085/G152 coupled minor theorem

\[
r_{\mathfrak m}(N)+\mathfrak S(N)C_{\mu,\mathfrak m}(N)=o(N/\log N).
\]

## Final audit verdict

- The symmetric two-Möbius formula is an exact and useful coordinate, but **no analytic gain is present in the identity itself**.
- Many apparently hard four-factor boxes are non-invariant artifacts of factor localization. `b=d=2` is an explicit example and must not be used as an obstruction.
- There is a real easy/evaluable region `alpha+gamma<1` (with the local main retained), coming from long lattice averaging.
- The first robust `d>1` survivor after legal recombination is the **odd fixed boundary `d=3`**, giving a pointwise affine Möbius–prime correlation.
- None of ABL / Topaçoğulları / DFI / Bettin–Chandee / Maynard / Wright, in the theorem forms checked, controls that object at the required `o(N/log N)` scale without first introducing the Cauchy/dispersion loss or returning to a modulus-averaged problem.
- Therefore Route086 is not a new closure route at present. It is best classified as an **equivalent repackaging that exposes a different face of the same pre-Cauchy binary barrier**.
