# G913 RESULT — end-to-end physical Stage-B closure after G861

Date: 2026-09-01  
Durable child: `goldbach-g913-260901`  
Logical session: `s_5f07a0671406b133417ae942`

## Executive verdict

\[
\boxed{\textbf{PASS: the prime-residual physical Stage-B theorem closes after G861.}}
\]

G861 supplies precisely the coefficient-structure statement missing from the G724/G752 theorem interface. When it is carried through the full major/minor argument, while imposing G814's repaired off-shell/main-functional legality criterion, no new Stage-B obstruction remains.

The closure is only the **singular-series-centered prime-residual Stage B**. The signed arithmetic-main Stage A remains open. Consequently whole U1 equality and binary Goldbach remain open.

The theorem-facing packet preserves:

- one fixed adversarial sufficiently large even target `N`;
- the exact one-count selectors;
- the globally valid cross-slope Möbius projector before arc separation;
- the hard von Mangoldt weight `Lambda(n)`;
- the physical root-number/reciprocity chronology, with no sign reused after positivity;
- the Route342/G671 conditioned singular-series/archimedean main;
- no target averaging.

---

## 1. Frozen inputs and dependency gate

The principal frozen inputs were independently read and hash-checked:

- G861, `7382e5f6385fd0d8adf5991937fb38c17434aae2d1404c94728c9e2251b1a8f`;
- G724, `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`;
- G752, `6fcc04bfbb6cde1f702ceb64d1f1e988125306ee74b9403135ea5e547201795b`;
- G814, `7c1e8419c993d7dc83414b101f52ce86a6390102e08ed99116bbcec33c467e11`.

For physical-main and chronology checks G913 also read frozen G671, G706, G583, G603 and the hostile-certified Route342 synthesis. G812 was read only as comparison evidence after the independent G913 reconstruction; it is not needed as a premise.

No unfinished sibling is promoted to theorem status.

---

## 2. Exact physical geometry and Stage-B target

On one fixed compact strict prime-residual U1 equality cell put

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=N^{\beta-1/2},
\]
\[
R=H^2=N^{2\beta-1},\qquad G=N^{3/2-2\beta},\qquad D=H^3=P/G,
\]
with
\[
\frac9{16}<\beta<\frac7{12}.
\]

After the material gcd descent,

\[
h_i=e a_i,\qquad (a_1,a_2)=1,\qquad c=k/e\ne0,
\]
\[
A=a_2r_1,\qquad B=a_1r_2,
\]
and the affine-prime incidence is

\[
\boxed{Ap_1-Bp_2=cn},
\qquad p_1,p_2\asymp G,\quad n\asymp P\text{ prime},\quad A,B\asymp D.
\tag{2.1}
\]

G724's scale relations give

\[
P^{1/3}<D<P^{3/7},\qquad D<G<P,
\]
and
\[
\frac{D^2}{P}=P^{1-2\theta}\le P^{-1/7+o(1)}
\]
in the usual `G=P^theta` parameterization. In the original `N` exponent, `D^2/P=N^{5\beta-3}`, whose strict-strip endpoint is `N^{-1/12}` at `beta -> 7/12`.

Route342/G671 separates the nonzero-shift packet into a signed arithmetic main and the singular-series-centered fluctuation

\[
\mathcal R_{SS}^{E}
=\sum_\omega W_\omega
\left(\mathcal I_\omega-\mathfrak S_{E,\omega}\mathcal V_{E,\omega}\right).
\tag{2.2}
\]

G913 concerns only (2.2), namely Stage B. Stage A is not absorbed into the argument below.

---

## 3. Literal coefficient after G861

G861 returns to the pre-black-box physical packet and proves that the broad notation `w_n` had retained more possible dependence than actually occurs. Up to already-certified power-sparse exceptional layers, the generic theorem-facing coefficient may be written

\[
\begin{aligned}
W_{\rm gen}(A,p_1;B,p_2;n)
={}&\Lambda(n)\omega_P(n)
J_A(A)J_B(B)
T_A(N;A,p_1)T_B(N;B,p_2)\\
&\times 1_{(A,B)=1}1_{(AB,c)=1}
C_A(A,p_1)C_B(B,p_2)\\
&\times \Psi\!\left(\frac AD,\frac{p_1}G;\frac BD,\frac{p_2}G;\frac nP\right).
\end{aligned}
\tag{3.1}
\]

Every layer in (3.1) is needed in the audit.

### 3.1 One-count selector

Because

\[
R^2>D
\iff 2(2\beta-1)>(3\beta-3/2)
\iff \beta>1/2,
\]
a slope `A~D` cannot contain two distinct residual primes `r,r'~R`. Hence each populated slope has at most one physical residual-prime representation. The exact one-count mask is therefore

\[
\boxed{J_A(A)J_B(B)},
\tag{3.2}
\]
with no hard-`n` dependence.

### 3.2 Hard-prime unit/target layer

All supported material, residual, giant and slope variables lie below `n~P` by a fixed power. For prime `n`, hard-prime unit conditions are automatic unless `n|N`. Since `P>N^{1/2}`, the fixed target has at most one prime divisor in the hard box. The exceptional coordinate

\[
E_N(n)=1_{n\mid N}
\]
has support at most one and is power-small at the Stage-B scale.

Moreover, since `A,B<n`,

\[
\boxed{(AB,cn)=1\iff(AB,c)=1.}
\tag{3.3}
\]
Thus the remaining local exclusions are bounded-`c` data and cost only finitely many projective components.

### 3.3 Cross-slope coprimality

Before major/minor separation one must retain the globally valid identity

\[
\boxed{
1_{(A,B)=1}=\sum_{d\ge1}\mu(d)1_{d\mid A}1_{d\mid B}.
}
\tag{3.4}
\]

G752 proves

\[
\|F_{A,d}\|_2^2,\ \|F_{B,d}\|_2^2
\ll \frac Pd L^{O(1)},\qquad L=\log N,
\]
so the absolute projective restoration is

\[
\sum_{d\ll D}|\mu(d)|
\|F_{A,d}\|_2\|F_{B,d}\|_2
\ll P L^{O(1)}\sum_{d\ll D}\frac1d
\ll P L^{O(1)}.
\tag{3.5}
\]

On exact incidence one can sharpen to divisors `d|c`, since `(A,B)|cn` and `(A,B)<n`; however G913 does **not** insert that incidence-only identity into separate arc integrals. Equation (3.4) is the theorem-facing projector.

### 3.4 Prime diagonal

If `p_1=p_2=p`, then (2.1) gives

\[
p(A-B)=cn.
\]
For sufficiently large `N`, `p<n`, `(p,n)=1` and `p>|c|`, so this is impossible. Thus no exact prime diagonal creates a hidden moving hard-`n` selector.

### 3.5 Signs/root numbers

On the prime-residual pair

\[
\mu(r_1)\mu(r_2)=+1.
\]
This is not used as cancellation. G671's chronology is preserved: the Gauss/root-number phase remains in the linear character expansion until it reconstructs the reciprocal kernel; only in the same-character quadratic Gram does the normalized phase meet its conjugate and become `1`. It is never reused later as a source of gain.

Hence G861's main structural conclusion is literal: on the generic Stage-B cell there is no positive-density discontinuous hard-`n` family. The long arithmetic coordinate is the intended

\[
\boxed{\Lambda(n)\omega_P(n)\times\text{controlled smooth/BV data}.}
\tag{3.6}
\]

---

## 4. Reciprocal phase and the G814 legality guardrail

G814 proves that equality of two weights on the **integer** incidence shell alone is insufficient. A legal G724 extension must satisfy:

1. exact lattice-shell agreement;
2. G724 coefficient/projective admissibility;
3. equality of the theorem main with the pre-existing Route342/G671 physical main up to the allowed error;
4. one fixed chosen extension must be used for both major and minor analysis.

This guardrail is decisive.

Frozen G706 gives the exact reciprocal collapse on the live affine relation. The pair of modular phases cancels, while the archimedean pair becomes

\[
\boxed{
\Phi_{N,k}(q_1,q_2)
=e\!\left(-\frac{Nk}{q_1q_2}\right).
}
\tag{4.1}
\]

Since `q_i~Q_0=N^{1/2}` and `k=O(1)`, (4.1) has bounded normalized variation on each fixed cell and no hard-`n` frequency.

G814 explicitly certifies the **phase-only** replacement by (4.1): Route342/G671's physical affine volume already uses the legally reassembled reciprocal factor on the real characteristic shell. Therefore replacing only the old reciprocal representation by (4.1), retaining every other physical selector exactly, is main-compatible.

G913 chooses precisely this legal extension. It does not claim arbitrary shell replacement.

---

## 5. Smooth projective decomposition after the discrete selectors

After (3.2)--(4.1), every nonexceptional nonprojected joint factor is fixed-dimensional smooth/local data. G583/G603 and the maintained `C^{12}`/Abel normalization give fixed-polylog derivative/variation budgets, with arbitrary-log or stronger tails after the maintained material truncation.

For every fixed `E>0`, on each normalized compact cell one may write

\[
\Psi(x,y,z)
=\sum_{\rho\le L^{C(E)}}a_\rho
u_\rho(x)v_\rho(y)t_\rho(z)
+O(L^{-E}),
\tag{5.1}
\]

where the total coefficient/seminorm mass is `L^{O_E(1)}` and every `t_rho` is a controlled smooth function of `z=n/P`. This may be obtained by fixed-dimensional tensor Fourier truncation or by the equivalent Abel/Stieltjes superposition.

Tensoring (5.1) with the exact projector (3.4) yields

\[
W_{\rm gen}
=\sum_{d,\rho}\mu(d)a_\rho
U_{d,\rho}(A,p_1)V_{d,\rho}(B,p_2)
\Lambda(n)\omega_P(n)t_\rho(n/P)
+W_{\rm err}.
\tag{5.2}
\]

G724's injectivity of `Ap` gives

\[
\|F_{A,d,\rho}\|_2^2,
\|F_{B,d,\rho}\|_2^2
\ll \frac Pd L^{O_E(1)},
\]
so

\[
\boxed{
\sum_{d,\rho}|a_\rho|\mathcal T(t_\rho)
\|F_{A,d,\rho}\|_2\|F_{B,d,\rho}\|_2
\ll P L^{C_E}.
}
\tag{5.3}
\]

This is the G752 projective `L^2` requirement. There is no polynomial slope-rank restoration.

The uniform error in (5.1) satisfies, using the two exact sidewise Parseval bounds and the trivial long-prime mass,

\[
\boxed{
\mathcal E_{\rm count}(W_{\rm err})
\ll P^2L^{-E+O(1)}.
}
\tag{5.4}
\]

Because the approximation is uniform on the **whole normalized box**, not merely at integer solutions, the corresponding continuous real-shell/singular-integral error has the same or smaller bound:

\[
\boxed{
\mathcal E_{\rm main}(W_{\rm err})
\ll P^2L^{-E+O(1)}.
}
\tag{5.5}
\]

Equations (5.4)--(5.5) are the missing G814 approximation-control check. They distinguish the G913 construction from an arbitrary on-shell extension.

---

## 6. Prime-Fourier admissibility

Each long coordinate in (5.2) is

\[
\boxed{
\Lambda(n)\omega_P(n)t_\rho(n/P),
}
\tag{6.1}
\]

with smooth support and fixed-polylog normalized derivative bounds. It is not an arbitrary bounded sequence.

Primary/current sources checked directly:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252. The paper explicitly studies smoothed von-Mangoldt exponential sums
  \[
  S_\eta(\alpha,x)=\sum_n\Lambda(n)e(\alpha n)\eta(n/x),
  \]
  and gives the needed strong minor/tail control for sufficiently smooth weights; fixed-order partial summation transfers the finite family (6.1).
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897. The paper develops rigorous major-arc estimates for controlled smooth prime sums near rationals of small denominator and supports the componentwise major expansion used here.

The current arXiv pages were rechecked on 2026-09-01; no withdrawal notice or superseding correction was visible. G913 uses these papers only for the smooth von-Mangoldt class, never for arbitrary hard-prime coefficients.

Thus for every fixed `M`, uniformly over the polylog projective family,

\[
\sup_{\alpha\in\mathfrak m}
\left|
\sum_{n\asymp P}\Lambda(n)\omega_P(n)t_\rho(n/P)e(cn\alpha)
\right|
\ll P L^{-M}\mathcal T(t_\rho).
\tag{6.2}
\]

---

## 7. Minor arcs

For one separated component G724 places the strong `L^infty` saving on the independent hard-prime sum and the two slope-prime families in exact `L^2`:

\[
|\mathcal C_{\rho,\mathfrak m}|
\le
\|E_{t_\rho}\|_{L^\infty(\mathfrak m)}
\|F_{A,\rho}\|_2\|F_{B,\rho}\|_2.
\]

Summing (5.3) and using (6.2),

\[
\boxed{
|\mathcal C_{\mathfrak m}|
\ll P^2L^{-M+C_E}+P^2L^{-E+O(1)}.
}
\tag{7.1}
\]

Both `M` and `E` are arbitrarily large fixed constants. Therefore the minor arcs are

\[
\boxed{O(P^2L^{-A})}
\tag{7.2}
\]

for any prescribed fixed `A`, after all fixed projective seminorms are charged.

This is exactly the gain G724 could not attach before G861 because the old broad `w_n` notation did not certify the source class of the moving hard-prime coordinate.

---

## 8. Major arcs and physical-main compatibility

G724 proves that if both scaled short-prime frequencies `A alpha` and `B alpha` lie in their polylog small-denominator major arcs, then `alpha` lies on one ordinary global polylog major arc. Polynomial slope height creates no extra major geometry.

For every retained component of (5.2), all three prime factors are now in the controlled smooth/local source class. Apply the ordinary componentwise major-arc expansions to the **same** extension used in §7.

The outer arithmetic selectors are unchanged off shell: in particular (3.4), not the incidence-only finite projector, is retained. The only modified reciprocal representation is (4.1), which G814 certifies to agree with the physical real-shell factor. The remaining smooth approximation is uniform on the real shell, with main error (5.5).

Therefore the componentwise principal term sums to the already-fixed Route342/G671 conditioned physical main:

\[
\boxed{
\mathcal C_{\mathfrak M}
=
\mathfrak S_E\mathcal V_E
+O(P^2L^{-A})
}
\tag{8.1}
\]

for any fixed prescribed `A`, after increasing the source precision beyond the fixed projective/restoration exponent.

Combining (7.2) and (8.1),

\[
\boxed{
\mathcal I_{\rm physical}
-
\mathfrak S_E\mathcal V_E
\ll P^2L^{-A}.
}
\tag{8.2}
\]

This is the full end-to-end G814 legality check: shell equality, theorem admissibility, main compatibility, and common-extension major/minor analysis all hold.

---

## 9. Restoration to the physical Stage-B normalization

The intermediate Lambda-weighted aggregate has natural scale `P^2=(DG)^2`. All remaining physical cell/dyadic/material/local restoration costs in the audited route are fixed powers of `L`; no polynomial slope factor remains outside the two `L^2` norms.

Since (8.2) has **arbitrary fixed logarithmic room**, choose `A` larger than the complete fixed restoration exponent plus the desired margin. Then for some fixed `delta>0`, the prime-residual physical Stage-B packet satisfies the required parent bound

\[
\boxed{
|\mathcal R_{SS}^{E}|
\ll Q_0P(\log N)^{-4-\delta}
}
\tag{9.1}
\]

with the exact parent normalization/restoration charged once.

No target average is used anywhere in this deduction.

---

## 10. What is and is not closed

### Closed at this interface

- G813/G861 moving-discrete-family blocker;
- physical coefficient attachment to the G724/G752 projective theorem;
- hard-prime prime-Fourier admissibility;
- cross-slope gcd projector with arc-legal logarithmic cost;
- G814 off-shell/main-functional compatibility;
- prime-residual singular-series-centered Stage B.

### Still open

G671's signed arithmetic main

\[
\mathcal M_{\rm arith}^{E}
=\sum_\omega
(\mathfrak S_{E,\omega}-1)W_\omega\mathcal V_{E,\omega}
\]

is a separate Stage-A obligation. No Möbius sign, root number, `k<->-k` symmetry, hard-prime average, principal projector or `k=0` term is reused to cancel it.

Thus

\[
\boxed{
\textbf{Stage B CLOSED; Stage A OPEN; whole U1 equality OPEN; binary Goldbach OPEN.}
}
\]

---

## 11. Claim classification

| claim | G913 status |
|---|---|
| strict U1 prime-residual affine geometry | frozen hostile-certified input |
| `R^2>D`, sidewise one-count | proved elementary/exponent lemma |
| only discontinuous hard-`n` exception is `1_{n|N}` with support <=1 | G861 frozen input + scale check |
| `(AB,cn)=1 iff (AB,c)=1` on generic prime cell | proved elementary |
| global Möbius projector (3.4) | exact identity |
| its projective restoration is logarithmic | G752 frozen theorem + harmonic sum |
| incidence-only `d|c` projector used in separate arc pieces | **NO** |
| residual Möbius/root-number reused for cancellation | **NO** |
| reciprocal pair collapses to (4.1) | G706 frozen exact input |
| phase-only extension is real-shell/main compatible | G814 frozen theorem |
| remaining coefficient has fixed-polylog smooth projective decomposition | proved from G861 + maintained `C^{12}`/Abel class |
| approximation controls both count and theorem main | proved by whole-box uniform error + product-mass bound |
| scalar hard-prime coordinates are smooth von-Mangoldt sums | exact from decomposition |
| Helfgott minor/major source class applies to these smooth coordinates | literature-dependent, primary/current checked |
| minor arcs `O(P^2 L^{-A})` for every fixed A | proved from G724/G752 + above inputs |
| major main equals Route342/G671 physical main up to `O(P^2 L^{-A})` | proved after G814 legality audit |
| prime-residual physical Stage B | **CLOSED at this interface** |
| Stage A | **OPEN** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 12. Diagnostics

`outputs/G913/CHECKER.py` checks finite/exponent identities only:

- strict-strip scale inequalities;
- `R^2>D`;
- `D<G<P` and `D^2/P` power saving;
- exact finite Möbius projector identity;
- incidence gcd sharpening;
- exact prime-diagonal obstruction in sample scale-separated cases;
- harmonic rather than polynomial gcd restoration.

It returns `G913 diagnostics PASS`. These finite checks are diagnostic only and are not substitutes for the analytic proof.

No Lean/lake command was run. No push was performed. All G913 writes are under `outputs/G913/`.
