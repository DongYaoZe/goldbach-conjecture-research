# G387 RESULT — Fouvry–Shparlinski exponents suffice conditionally; the exact balanced selector is the live obstruction

Date: 2026-08-30
Durable child: `goldbach-g387-260830`

## Verdict

**Negative completion certificate with a positive conditional transfer lemma.**

For the G356 primitive squarefree all-small factorization

\[
u=de,
\qquad
u^{1/3}\le d,e\le u^{2/3},
\qquad(d,e)=1,
\qquad
\kappa(u)=\kappa(d)\kappa(e),
\]

the published Fouvry–Shparlinski Section-2 reciprocal/Cayley estimates are already quantitatively strong enough to cross the Route125 H5 Bettin–Chandee wall **if** the exact one-pair-per-product selector can be represented with sufficiently low Fouvry–Shparlinski row-cutoff complexity.

At the root scale

\[
A=N^{1/2},\qquad M=N^\beta,
\]

an `N^{\rho+o(1)}` decomposition of the exact selector into legal FS pieces would give

\[
\boxed{
\mathcal T_{\Xi}
\ll N^{5/8+2\beta/3+\rho+o(1)}
}
\tag{387.1}
\]

uniformly over the **entire** G356 balanced-factor envelope. Hence a polylogarithmic / `N^{o(1)}` selector decomposition would delete the primitive all-small core throughout

\[
\boxed{\beta<9/16,}
\tag{387.2}
\]

well beyond the certified BC wall `beta=10/19` and beyond the present `13/24` peeled-prime component scale.

But the exact G356 selector is a genuinely coupled arithmetic predicate in `(d,e)`. Fouvry–Shparlinski Lemma 2.4 permits an inner coefficient depending on the inner reciprocal variable only, while outer dependence of the inner support is only through a terminal cutoff. No legal `N^{o(1)}` row-cutoff decomposition of the canonical selector was found or derived. Replacing the selector by all balanced factorizations introduces a nonseparable multiplicity correction `1/r_B(de)`, so that relaxation is not a valid black-box application.

Thus G387 does **not** delete the H5 all-small core. It sharply relocates the missing theorem from an exponent problem to a **selector-interface problem**.

Goldbach remains **OPEN**.

---

## 1. Exact selector-coupled target and Route125 normalization

The primitive nonzero Route125 block after the G356 balanced factorization has the form

\[
\boxed{
\mathcal T_\Xi
=
\frac1H
\sum_{j\asymp H}
\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\kappa(d)
\sum_{e\asymp E}\kappa(e)\Xi(d,e)
W(a,d,e,j)
 e_a(Nj\bar d\bar e),
}
\tag{387.3}
\]

with

\[
DE\asymp M,
\qquad
M^{1/3}\lesssim D,E\lesssim M^{2/3},
\qquad
H\asymp AM/N.
\]

`Xi(d,e)` is the exact deterministic G356 selector choosing one balanced pair for each physical squarefree all-small `u=de`; it is not an unrestricted balanced convolution.

Route125's Poisson prefactor is

\[
P_0\asymp N/(AM),
\]

and therefore

\[
\boxed{P_0H\asymp1.}
\tag{387.4}
\]

Equivalently the normalized target (387.3) carries `1/H`; a theorem uniform in the reduced numerator handles all material frequencies with no positive power loss from the `j` family.

The Route125 zero mode is already closed by the hostile-certified parent infrastructure. G387 concerns only this primitive nonzero H5 core.

---

## 2. Primary source: exact Fouvry–Shparlinski interface

Primary source independently read:

Étienne Fouvry and Igor E. Shparlinski,
**On a ternary quadratic form over primes**, Acta Arith. 150.3 (2011), 285–314,
DOI `10.4064/aa150-3-5`.

Cached primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

### Lemma 2.3, printed p.294

If `J_K(q)` is the Cayley reciprocal energy, then

\[
\boxed{
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon.
}
\tag{387.5}
\]

### Lemma 2.4, printed p.295

The source studies

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|,
\tag{387.6}
\]

where `(a,q)=1`, `L,M<=q`, `1<=M_ell<=M`, and crucially the complex coefficient `beta_m` depends on **`m` only**. It proves

\[
S\ll\|\beta\|_\infty q^\varepsilon
\min\left\{
q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
q^{1/4}L^{3/4}J_M(q)^{1/4},
q^{1/4}M^{3/4}J_L(q)^{1/4}
\right\}.
\tag{387.7}
\]

### Corollary 2.5(a), printed p.295

For `q^{1/3}<=L,M<=q`,

\[
\boxed{
S\ll\|\beta\|_\infty q^\varepsilon L^{15/16}M^{15/16}.
}
\tag{387.8}
\]

### Corollary 2.6, printed pp.295–296

For `L,M<=Q`, the third branch of Lemma 2.4 plus Lemma 2.3 gives

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
}
\tag{387.9}
\]

Applying the same published Lemma 2.4/Lemma 2.3 Hölder step to the second branch gives the symmetric derived bound

\[
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
\tag{387.10}
\]

Equation (387.10) is a direct derivation from the primary lemmas, not a separately numbered published corollary.

---

## 3. Conditional selector-transfer lemma

### Lemma G387.A — FS row-selector transfer

Assume that after the already-certified Route125 smooth/Mellin separations, the exact selector-weighted block (387.3) is a linear combination of at most

\[
N^{\rho+o(1)}
\]

pieces such that on each piece:

1. the inner arithmetic coefficient is a one-variable sequence of sup norm `N^{o(1)}`;
2. the outer-variable dependence of its inner support is a terminal cutoff `m<=M_ell`, or a bounded difference of such cutoffs;
3. the remaining smooth tensor weights cost only `N^{o(1)}`;
4. the primitive reduced-numerator and coprimality conditions of Route125 are retained.

Then, at `A=N^{1/2}` and for the full G356 balanced range,

\[
\boxed{
\mathcal T_\Xi
\ll N^{5/8+2\beta/3+\rho+o(1)}
}
\tag{387.11}
\]

as long as `beta<3/5` with fixed margin.

### Proof ledger

Put

\[
t=\min(\log_N D,\log_N E),
\qquad
\beta/3\le t\le\beta/2.
\]

Orient the smaller factor as the source variable `L=N^t` and the larger as the source variable `M=N^{\beta-t}`. Corollary 2.6 gives the exponents

\[
E_1=\frac54\alpha+\frac34\beta-\frac14t,
\qquad
E_2=\alpha+\frac34\beta+\frac14t.
\]

Over the whole balanced interval these are bounded by

\[
\max\left\{
\frac54\alpha+\frac23\beta,
\alpha+\frac78\beta
\right\}.
\]

At `alpha=1/2` and `beta<3/5`, the first term dominates, giving (387.11) after the `N^{rho+o(1)}` selector decomposition loss. The normalized frequency family costs no additional power by (387.4). QED conditionally on the selector decomposition.

Thus the allowed selector-complexity exponent is

\[
\boxed{
\rho<\frac38-\frac23\beta.
}
\tag{387.12}
\]

In particular, `rho=0` gives the exact conditional frontier

\[
\boxed{\beta<9/16.}
\]

At representative points the remaining exponent margins are

\[
\beta=10/19:\quad 1-E=11/456,
\]

\[
\beta=8/15:\quad 1-E=7/360,
\]

\[
\beta=13/24:\quad 1-E=1/72.
\tag{387.13}
\]

So even at `beta=13/24`, a selector decomposition of complexity `N^{rho+o(1)}` with `rho<1/72` would suffice.

---

## 4. Two further FS exponent frontiers

These are useful independent checks that the obstacle is not the reciprocal exponent itself.

### 4.1 Fixed-q Corollary 2.5

For a legal FS-admissible selector piece, the G356 balanced sizes in H5 satisfy

\[
A^{1/3}<D,E<A
\]

with fixed margin in the current root range. Hence Corollary 2.5(a) gives

\[
\mathcal T_\Xi
\ll N^{\alpha+15\beta/16+\rho+o(1)}.
\tag{387.14}
\]

At `alpha=1/2,rho=0`, this reaches

\[
\boxed{\beta<8/15.}
\tag{387.15}
\]

### 4.2 First Lemma-2.4 branch + both Cayley energies

Summing the first branch of Lemma 2.4 over `q~Q` and using Lemma 2.3 on both energies by Hölder gives

\[
\sum_{q\sim Q}S_q
\ll N^{o(1)}
\left[
Q^{9/8}(LM)^{3/4}
+Q(L^{3/4}M+LM^{3/4})
+Q^{7/8}LM
\right].
\tag{387.16}
\]

Over the full balanced envelope the power exponent is

\[
\max\left\{
\frac98\alpha+\frac34\beta,
\alpha+\frac{11}{12}\beta,
\frac78\alpha+\beta
\right\}.
\]

At the root, the binding H5 term is `1/2+11 beta/12`, hence this route reaches

\[
\boxed{\beta<6/11.}
\tag{387.17}
\]

again beyond `10/19`, though weaker than G387.A.

---

## 5. Exact factor-selection multiplicity and why the selector cannot be dropped

For squarefree all-small `u`, define

\[
\mathcal B(u)
=\{d\mid u:u^{1/3}\le d\le u^{2/3}\},
\qquad
r_B(u)=|\mathcal B(u)|.
\]

Every `d in B(u)` has `(d,u/d)=1`, so multiplicativity on the squarefree support gives

\[
\kappa(d)\kappa(u/d)=\kappa(u).
\]

Therefore the exact balanced symmetrization is

\[
\boxed{
\kappa(u)
=
\frac1{r_B(u)}
\sum_{d\in\mathcal B(u)}
\kappa(d)\kappa(u/d).
}
\tag{387.18}
\]

This identity is useful because it restores **all** factor-selection multiplicities rather than pretending that an arbitrary balanced split is unique.

But it also isolates the live obstruction. Replacing G356's canonical selector by all balanced pairs requires the correction

\[
\boxed{w_B(d,e)=1/r_B(de).}
\tag{387.19}
\]

Although

\[
1\le r_B(u)\le\tau(u)=N^{o(1)},
\]

`w_B(d,e)` is a genuinely coupled arithmetic weight. Fouvry–Shparlinski Lemma 2.4 does **not** allow the inner coefficient `beta_e` to depend on the outer variable `d` through `r_B(de)`.

The multiplicity is arithmetically nontrivial. For example,

\[
\boxed{r_B(30)=2,\qquad r_B(70)=4,}
\tag{387.20}
\]

although both `30` and `70` are squarefree all-small integers with exactly three prime factors. Thus `r_B` is not even reducible to a simple function of `omega(u)`.

`CHECKER.py` verifies (387.18) for all squarefree all-small `u<5000` and verifies (387.20) exactly.

Dropping the selector or `1/r_B(de)` is not justified by the fact that it is bounded by `N^{o(1)}`: in a signed exponential sum there is no monotonicity permitting one structured coefficient to be replaced by another bounded one.

---

## 6. Family ledger: what is and is not responsible for the loss

The following layers do **not** consume the missing fixed power once an FS-admissible selector piece is available.

- **Squarefree / all-small restrictions:** these are one-variable restrictions on `d` and `e`; they can be kept inside the relevant one-variable coefficient/support.
- **Coefficient size:** on squarefree support `|kappa(n)|=2^{omega(n)}<=tau(n)=N^{o(1)}`.
- **Coprimality `(d,e)=1`:** expanding
  \[
  1_{(d,e)=1}=\sum_{r\mid d,e}\mu(r)
  \]
  gives absolutely summable powers. Corollary 2.5 gains `r^{-15/8}`; the two Corollary-2.6 terms gain `r^{-5/4}` and `r^{-7/4}`.
- **Poisson frequencies:** the `j` count is canceled by the normalized `1/H`, and the source bound is uniform/maximal in the reduced numerator.
- **Dyadic/Mellin separations:** only `N^{o(1)}` pieces arise.
- **Source size conditions:** for `beta<3/5`, every balanced factor satisfies `D,E<A`; for `beta>1/2`, every balanced factor exceeds `A^{1/3}`, so both Corollary 2.5(a) and Corollary 2.6 are in their legal ranges with fixed margins.

Thus in the primitive all-small core the first live black-box obstruction is exactly the **two-variable selector dependence**.

---

## 7. Why collapsing a balanced factor is fatal

If one freezes one balanced residual as an outer family count and applies a one-residual reciprocal estimate to the other, the most favorable balanced endpoint exponent is

\[
\boxed{5/8+5\beta/6.}
\tag{387.21}
\]

Already at `beta=1/2`,

\[
5/8+5/12=25/24>1.
\]

So both balanced residuals must be monetized inside the same reciprocal/Cayley step. This verifies quantitatively the task's instruction not to collapse one residual before invoking Section 2.

Reciprocity does not remove the issue either: taking `d` or `e` as a new modulus leaves a simultaneous CRT phase involving the other residual, while taking `de` as the modulus simply recombines the original `u` variable and destroys the balanced-factor interface.

Generic Hölder/Cauchy applied to the coupled selector produces selector-weighted Cayley energies rather than the unweighted `J_K(q)` of Lemma 2.3. A bound for those weighted energies would itself be a new theorem.

---

## 8. Exact missing gain and the quarter-power question

Relative to G356's optimistic coefficient-blind two-factor orthogonality scale

\[
N^{3/4+\beta/2+o(1)},
\]

suppose a selector-aware theorem produces an additional uniform saving `N^{-sigma}`. Then power saving is equivalent to

\[
3/4+\beta/2-\sigma<1
\iff
\boxed{\beta<1/2+2\sigma.}
\tag{387.22}
\]

The exact required gains are

\[
\boxed{
\begin{array}{c|c}
\text{target }\beta & \text{sufficient }\sigma\\ \hline
10/19 & >1/76\\
8/15 & >1/60\\
13/24 & >1/48
\end{array}}
\tag{387.23}
\]

Therefore a **quarter-power saving is vastly more than sufficient**. In the current root H5 strip through `beta=13/24`, any uniform selector-aware saving slightly exceeding `N^{-1/48}` over the G356 separated scale would suffice.

More importantly, if the selector can instead be put into the published FS architecture at `N^{o(1)}` complexity, **no new reciprocal exponent is needed at all**: Corollary 2.6 already reaches `beta<9/16`.

---

## 9. Classification

- G356 balanced factorization and exact target (387.3): **project-proved input**;
- Fouvry–Shparlinski Lemmas 2.3/2.4 and Corollaries 2.5/2.6: **primary-source literature facts**;
- symmetric Corollary-2.6 orientation (387.10): **proved derivation from the published lemmas**;
- conditional FS row-selector transfer (387.11), giving `beta<9/16` at zero selector cost: **proved conditional lemma**;
- fixed-q conditional frontier `beta<8/15`: **proved conditional lemma**;
- first-branch Cayley-energy conditional frontier `beta<6/11`: **proved conditional lemma**;
- exact balanced multiplicity identity (387.18): **proved lemma / finite-checked**;
- canonical G356 selector is already known to have `N^{o(1)}` FS row-cutoff complexity: **NO**;
- replacing it by all balanced pairs without correction is legal: **NO**;
- existing Fouvry–Shparlinski Section 2 directly deletes the exact selector-coupled all-small core: **NO**;
- missing reciprocal exponent is at least a quarter power: **NO; far smaller fixed gains suffice**;
- complete H5 all-small anatomy deletion: **OPEN**;
- Goldbach conjecture: **OPEN**.

The sharp next theorem target is a Fouvry–Shparlinski-strength reciprocal/Cayley estimate for the **specific canonical or symmetrized G356 balanced selector**, or a proof that this selector admits a sufficiently low-complexity row-cutoff decomposition. That interface, rather than a stronger generic reciprocal exponent, is the first precise missing ingredient exposed by G387.