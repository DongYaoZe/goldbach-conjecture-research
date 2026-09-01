# G776 RESULT — physical Stage-B Gram has polylogarithmic projective rank after on-shell phase collapse

Date: 2026-09-01  
Durable child: `goldbach-g776-260901`  
Logical session: `s_9abc84fad4b333d09f7361ab`

## Executive verdict

\[
\boxed{\textbf{POSITIVE: THE PHYSICAL PRIME-RESIDUAL STAGE-B WEIGHT SATISFIES G724'S LOW-PROJECTIVE-RANK CRITERION.}}
\]

On every fixed strict physical Stage-B cell in

\[
\frac9{16}<\beta<\frac7{12},
\qquad
P=N^\beta,
\qquad Q_0=N^{1/2},
\qquad H=P/Q_0,
\qquad R=H^2,
\qquad G=Q_0/R,
\]

with bounded nonzero physical shift `k`, the exact Gram contribution may be rewritten, **without changing the exact integer solution sum**, using a weight of the form

\[
\boxed{
W^\sharp(A,p_1;B,p_2;n)
=
\sum_{\rho\in\mathcal R}
 u_\rho(A,p_1)v_\rho(B,p_2)t_\rho(n)
+O(L^{-M})
}
\tag{0.1}
\]

for every prescribed fixed `M`, where `L=log N`,

\[
|\mathcal R|\le L^{C_M},
\tag{0.2}
\]

and, more importantly, the projective norm satisfies the literal G724 criterion

\[
\boxed{
\sum_{\rho}
\mathcal T(t_\rho)
\|u_\rho\Lambda\|_2
\|v_\rho\Lambda\|_2
\ll P L^{C_M}.
}
\tag{0.3}
\]

The three ingredients are exact or already hostile-certified:

1. **On-shell reciprocal-phase collapse.** On
   \[
   h_2q_1-h_1q_2=kn,
   \qquad q_i=r_ip_i,
   \]
   the hard-`n` modular reciprocal phases cancel exactly and the two Archimedean reciprocity factors become
   \[
   \boxed{e(-Nk/(q_1q_2)),}
   \tag{0.4}
   \]
   independent of `n`.

2. **The surviving cross-side phase has logarithmic rank.** Since `q_i\asymp Q_0`, put `x_i=Q_0/q_i` on one fixed compact dyadic cell. Then
   \[
   e(-Nk/(q_1q_2))=e(-k x_1x_2)
   \]
   and its Taylor series
   \[
   e(-kx_1x_2)
   =\sum_{m=0}^{J}
   \frac{(-2\pi i k)^m}{m!}x_1^m x_2^m
   +O(L^{-M})
   \tag{0.5}
   \]
   has `J=O_M(log L)` and bounded `l^1` coefficient mass because the actual physical `k=O(1)`.

3. **Every remaining hard-`n` dependence is in the already-certified smooth/local class.** The deterministic one-count selector is independent of `n`; `(n,rp)=1` is automatic on the physical scales; the only target-forced exceptional layer `n|N` has at most one hard prime and is lower-dimensional; normalized root numbers have already canceled/reassembled at the Gram stage; and the remaining Route125 smooth amplitude has polylogarithmically controlled normalized derivatives. G418 gives a finite Fourier/Mellin tensor expansion with `L^{O(1)}` total mass and arbitrary `N^{-A}` tail, while G528 explicitly upgrades the current reciprocity/material smooth ledger from the old shorthand `N^{o(1)}` to a **fixed polylogarithmic** Abel/tensor cost.

After grouping `h_i=e a_i`, `e=(h_1,h_2)|k`,

\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad
Ap_1-Bp_2=cn,
\qquad c=k/e,
\tag{0.6}
\]

G724's residual-prime one-count rigidity implies that a given `A\asymp D=P/G` contains at most one physical prime divisor `r_1\asymp R`, and similarly for `B`. Hence the material coefficient, residual sign, exact one-count mask and one-side localizers can all be absorbed into `u_\rho(A,p_1)` and `v_\rho(B,p_2)` **without divisor-function or polynomial multiplicity**. The hostile-certified material bound

\[
|c_h|\ll (1+|h|/H)^{-12}
\tag{0.7}
\]

then gives

\[
\|u_\rho\Lambda\|_2^2,
\|v_\rho\Lambda\|_2^2
\ll DG\,L^{O(1)}
=P L^{O(1)},
\tag{0.8}
\]

and the finite tensor coefficient mass yields (0.3).

Therefore G724's simultaneous-slope minor-arc theorem applies with arbitrary logarithmic strength, and its separated major-arc attachment applies to the same tensor pieces. Consequently the hostile-certified prime-residual Stage-B singular-series-centered discrepancy is deleted with a fixed relative logarithmic saving on every strict physical cell.

\[
\boxed{\textbf{U1 PRIME-RESIDUAL STAGE B: CLOSED AT THIS INTERFACE.}}
\]

This does **not** close Stage A, the whole U1 equality problem, or binary Goldbach. In particular G706/G722's signed Stage-A constant projection remains a separate obstruction. **Goldbach remains OPEN.**

---

## 1. Frozen inputs and source gate

The decisive frozen inputs were hash-checked before use:

- `outputs/G724/RESULT.md`:  
  `60a4365c6053b3e00e0acfcfecb803a2e1da6f929a7214a7024fc228c189e728`;
- `outputs/G706/RESULT.md`:  
  `b0bfa0d3d3acd0f5d95f2db67884e7fffc25268bccfc69c1589a6d49af879611`;
- `outputs/G418/RESULT.md`:  
  `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`;
- `outputs/G528/RESULT.md`:  
  `a078c748d909975763d8f56591c95529bc509b263b61acb506e20e97b6d315af`;
- `outputs/G720/RESULT.md`:  
  `ef1308095a32a1b2b6a8fa9cad88e1d7b40ce2a25137410e8d84e10275494248`;
- `outputs/G583/RESULT.md`:  
  `6c99d57d7eeb1eb3a689a5eb508e13ea616acd435f92117d6c034875c983de1b`;
- `outputs/G482/RESULT.md`:  
  `282cf9c1ddd9a51c9baae911e9cb4a4c4ba21cc9c8f938a0956425f8d267cc34`;
- `outputs/G671/RESULT.md`:  
  `d5b99e33021fb619e1bd0d9c734793fbccf8ee471cc3afb2e74d548ed3600aaa`.

G724's positive analytic attachment was also rechecked directly against the primary sources required by the task protocol:

- H. A. Helfgott, *Minor arcs for Goldbach's problem*, arXiv:1205.5252. The paper studies smoothed von-Mangoldt exponential sums
  \[
  S_\eta(\alpha,x)=\sum_n\Lambda(n)e(\alpha n)\eta(n/x)
  \]
  and proves strong minor-arc/tail bounds.
- H. A. Helfgott, *Major arcs for Goldbach's problem*, arXiv:1305.2897. The paper gives unconditional major-arc estimates for prime Fourier sums with flexible smooth weights.

G776 imports no additional external theorem. Its new steps are elementary exact algebra plus finite-dimensional smooth approximation.

**Classification:** source gate PASS.

---

## 2. Exact Stage-B geometry

On the hostile-certified prime-residual equality component,

\[
q_i=r_ip_i\asymp Q_0,
\qquad
r_i\asymp R\ \text{prime},
\qquad
p_i\asymp G\ \text{prime},
\qquad
n\asymp P\ \text{prime},
\tag{2.1}
\]

and the nonzero Gram incidence is

\[
\boxed{h_2q_1-h_1q_2=kn,\qquad 0<|k|=O(1).}
\tag{2.2}
\]

For the prime-residual packet,

\[
(h_2r_1,h_1r_2)=(h_1,h_2)=:e,
\qquad e\mid k.
\tag{2.3}
\]

Thus `e=O(1)`. Put `h_i=e a_i`. Then

\[
A=a_2r_1,
\qquad B=a_1r_2,
\qquad c=k/e,
\tag{2.4}
\]

and dividing (2.2) by `e` gives exactly

\[
\boxed{Ap_1-Bp_2=cn.}
\tag{2.5}
\]

The slope scale is

\[
D:=P/G=HR=H^3,
\qquad A,B\asymp D,
\tag{2.6}
\]

and G724 verifies

\[
P^{1/3}<D<P^{3/7},
\qquad DG=P.
\tag{2.7}
\]

No target averaging is introduced anywhere in G776.

---

## 3. Shell-replacement lemma

The main conceptual repair to the apparent `n`-rank obstruction is that a circle-method coefficient need not retain an inconvenient off-shell extension of a weight whose values are known exactly on the affine shell.

### Lemma G776.A — exact shell replacement

Let

\[
\Delta(A,p_1,B,p_2,n):=Ap_1-Bp_2-cn.
\]

If two weights `W` and `W^sharp` satisfy

\[
W=W^\sharp\qquad\text{whenever }\Delta=0,
\tag{3.1}
\]

then

\[
\sum W\,1_{\Delta=0}
=
\sum W^\sharp\,1_{\Delta=0}
=
\int_0^1\sum W^\sharp e(\alpha\Delta)\,d\alpha.
\tag{3.2}
\]

### Proof

The first equality is termwise on the support of the indicator. The second is the exact orthogonality identity

\[
1_{\Delta=0}=\int_0^1 e(\alpha\Delta)\,d\alpha.
\]

No approximation is involved. `W^sharp` is therefore a legal theorem-facing extension of the exact physical weight from the integer solution shell.

This does not change the Route342 matching main either. Frozen G671 defines the exact Stage-A/B archimedean model by first parameterizing the same affine solution line
\[
L_1(t)=u+Bt,\qquad L_2(t)=v+At
\]
and then integrating the **exact joint physical weight along that affine line**,
\[
\mathcal V_{\Psi}=\int_I \frac{\Psi(t)}{\log L_1(t)\log L_2(t)}\,dt.
\]
Thus the physical main is an on-shell affine object, not a functional of an arbitrary off-shell modular-phase extension. Replacing the coefficient by the legally reassembled on-shell form preserves both the integer incidence and the matching weighted volume used by Route342/G671.

This matters because the modular reciprocal factors in the original one-copy packet are highly non-smooth functions of `n` off shell, but their **Gram product is identically one on shell**.

**Classification:** proved exact lemma + frozen interface match.

---

## 4. Exact elimination of the hard-prime reciprocal phase

The one-copy reciprocal packet is

\[
 e_n(-Nh\bar q)\,e\!\left(\frac{Nh}{qn}\right),
\qquad q=rp.
\tag{4.1}
\]

Retain the first copy and the conjugate of the second. From (2.2), modulo `n`,

\[
h_2q_1\equiv h_1q_2\pmod n.
\]

Since `q_i<n` on the strict equality strip, each `q_i` is a unit modulo `n`, so

\[
h_2\bar q_2\equiv h_1\bar q_1\pmod n.
\]

Therefore

\[
\boxed{
 e_n(-Nh_1\bar q_1)
 \overline{e_n(-Nh_2\bar q_2)}=1.
}
\tag{4.2}
\]

For the Archimedean factors,

\[
\begin{aligned}
\frac{Nh_1}{q_1n}-\frac{Nh_2}{q_2n}
&=\frac{N(h_1q_2-h_2q_1)}{q_1q_2n}\\
&=-\frac{Nk}{q_1q_2}.
\end{aligned}
\]

Hence

\[
\boxed{
 e\!\left(\frac{Nh_1}{q_1n}\right)
 \overline{e\!\left(\frac{Nh_2}{q_2n}\right)}
 =e\!\left(-\frac{Nk}{q_1q_2}\right).
}
\tag{4.3}
\]

Equations (4.2)--(4.3) independently recover G706's frozen exact phase-collapse lemma. By Lemma G776.A they may be used **before** the G724 major/minor split: replace the original off-shell Gram phase by the right-hand side of (4.3), which agrees with it on every integer solution.

Thus the apparently arithmetic dependence of the Gram vector on the hard prime `n` is not physical Stage-B rank. It is an artifact of the off-shell one-copy representation.

**Classification:** exact/proved.

---

## 5. Explicit low-rank decomposition of the surviving pair phase

On one fixed physical dyadic cell write

\[
x_i:=Q_0/q_i.
\]

Then `x_i` ranges in one fixed compact interval `[a,b] subset (0,infinity)` independent of `N`, and because `Q_0^2=N`,

\[
\frac{N}{q_1q_2}=x_1x_2.
\]

Consequently

\[
\Phi_k(q_1,q_2)
:=e(-Nk/(q_1q_2))
=e(-k x_1x_2).
\tag{5.1}
\]

For bounded `k`, expand the exponential:

\[
\Phi_k
=\sum_{m=0}^{J}
 \frac{(-2\pi i k)^m}{m!}
 x_1^m x_2^m+R_J.
\tag{5.2}
\]

Uniformly on the compact cell,

\[
|R_J|
\le
 e^{C_k}\frac{C_k^{J+1}}{(J+1)!},
\qquad C_k:=2\pi |k|b^2=O(1).
\tag{5.3}
\]

Taking, for example,

\[
J=\lceil C(M+1)\log L\rceil
\tag{5.4}
\]

with a sufficiently large absolute `C` gives `R_J\ll L^{-M}`. Moreover

\[
\sum_{m\ge0}
\frac{(2\pi|k|)^m}{m!}
\sup|x_1|^m\sup|x_2|^m
\le e^{C_k}=O_k(1).
\tag{5.5}
\]

So the cross-side phase has not merely polylogarithmic rank but `O_M(log L)` rank with bounded projective coefficient mass.

The boundedness of the **actual** physical `k` is essential. G776 does not silently enlarge to an uncontrolled polylogarithmic shift family and then use (5.5) with `k=L^B`.

**Classification:** explicit proved low-rank lemma.

---

## 6. Audit of every other source of hard-`n` dependence

### 6.1 One-count selector

The physical one-count representation chooses the residual/giant-prime factorization of each squarefree `q`. It is a condition on `(r,p)` (or the relevant physical factor windows), not an arithmetic code in the hard prime `n`. G482's exact selector is a bounded deterministic array independent of the theorem modulus. Thus it creates no `n`-rank.

### 6.2 Coprimality with `n`

Here

\[
r\ll R<P,
\qquad p\ll G<P,
\qquad rp\asymp Q_0<P\asymp n.
\]

Since all three are prime on the current component and live on disjoint fixed-power scales,

\[
(n,rp)=1
\]

automatically.

Similarly `A,B\asymp D<P\asymp n`, so the hard prime cannot divide a nonzero slope.

### 6.3 Primitive material numerator

Because `|h|\ll HL^B` and `H<P` by a fixed power, a hard prime `n\asymp P` cannot divide `h`. Thus `n|Nh` implies `n|N`. Since `P>N^{1/2}`, a fixed integer `N` contains at most one prime divisor in `[P,2P]`. This target-forced layer is the already-certified lower-dimensional exceptional cleanup and cannot create a positive-density projective-rank obstruction.

### 6.4 Root numbers and Möbius/kappa chronology

The normalized root-number factor cancels with its conjugate in the same-character Gram before Stage B. It is therefore unavailable as a later sign and equally unavailable as a hidden `n`-dependent phase.

The physical residual signs are retained exactly in the slope-side coefficients. On the prime-residual energy copy `mu(r_1)mu(r_2)=+1`, but G776 does not claim a cancellation from this fact and does not reuse the sign after positivity.

### 6.5 Arithmetic centering

Route342 conditions the hard prime modulus in the singular series. G682's Ramanujan coordinate then has, for every retained `d<n` with `(d,n)=1`,

\[
c_d(cn)=c_d(c).
\tag{6.1}
\]

Thus the low Ramanujan arithmetic centering itself does not reintroduce a hard-`n` high-rank mode; the remaining tail is already arbitrarily log-small after the certified truncation. G724's major-arc theorem is formulated with exactly this conditioned normalization.

### 6.6 Hard-prime Vaughan reassembly

At an earlier pre-theorem stage the hard variable may be written with a grouped asymmetric-Vaughan coefficient `eta_n`. That coefficient must **not** be treated as an arbitrary smooth multiplier. Frozen G720 closes this interface separately: on the equality hard-`n` family it is reassembled to a genuine von-Mangoldt family `Lambda(n)` with zero fixed-log cost at the natural power scale, while the complementary Type-I piece is fixed-power negligible. The remaining endpoint/localizer dependence is then transferred by the certified Abel/Stieltjes ledger. Thus the long factor entering G724 is genuinely the standard prime exponential sum with smooth/local one-variable weights, not an arbitrary `eta_n Gamma_{n,h}` family.

### 6.7 Smooth Route125 amplitude

This is the only genuine nontrivial `n` dependence left after the hard-prime reassembly. On normalized compact physical cells the amplitude has fixed-dimensional variables and normalized derivative bounds `L^{O(1)}`. G418 states the quantitative separation explicitly: for every fixed tail order `A`, a finite Fourier/Mellin tensor expansion truncated at polylogarithmic frequencies gives

- `L^{O(1)}` tensor terms / total tensor mass;
- one-variable weights in each normalized coordinate;
- tail `O(N^{-A})`;
- Abel treatment of endpoints.

G482 directly records that on each fixed `(a,b,n)` smooth box the normalized derivatives of the `n`-dependent reciprocity/smooth factor are polylogarithmic and that tensor/Mellin separation places the separated `n` factor outside the pair array. G528 further proves that in the present material/reciprocity range no uncontrolled `N^{o(1)}` is intrinsic: any fixed derivative collection costs a fixed power of `L`, so direct Abel/partial summation gives fixed polylogarithmic cost.

For completeness, the elementary approximation principle behind these project statements is recorded next.

---

## 7. Elementary finite-dimensional smooth tensor lemma

### Lemma G776.B

Let `F_N(x_0,...,x_d)` be supported on a fixed compact box and suppose that for every multi-index `alpha` with `|alpha|<=J_0`,

\[
\|\partial^\alpha F_N\|_\infty\ll L^{K_{J_0}}
\tag{7.1}
\]

for fixed `d,J_0`. For every fixed `M`, after a fixed smooth extension to a torus there exists

\[
F_N(x_0,...,x_d)
=\sum_{\nu\in\mathcal N}
 a_\nu\prod_{j=0}^d f_{j,\nu}(x_j)
+O(L^{-M}),
\tag{7.2}
\]

where

\[
|\mathcal N|\le L^{C_M},
\qquad
\sum_{\nu}|a_\nu|\prod_j\|f_{j,\nu}\|_{C^{s_j}}
\le L^{C_M}
\tag{7.3}
\]

for any prescribed fixed seminorm orders `s_j`.

### Proof sketch

Take the ordinary tensor Fourier series of the compactly supported smooth extension. Repeated integration by parts gives Fourier coefficient decay by an arbitrary fixed power of `1+|nu|`, with an `L^{O(1)}` derivative constant. Truncate each frequency at `|nu_j|<=L^B`. Choosing the fixed integration-by-parts order and then `B=B(M,d)` gives an `L^{-M}` tail. The number of retained multi-frequencies and their weighted `l^1` mass are fixed powers of `L`.

The same argument in logarithmic coordinates is a Mellin tensor expansion. No arithmetic theorem is involved.

Applied to the surviving physical one-copy smooth factor, choose `x_0=n/P`; all other normalized coordinates are placed in the one-side coefficient. Products of two such one-copy expansions remain `L^{O(1)}` in projective rank and total mass.

**Classification:** proved elementary lemma.

---

## 8. Grouping to G724 slope variables without multiplicity

After fixing the bounded divisor `e|k`, the first G724 slope is

\[
A=a_2r_1\asymp HR=D
\]

and the second is `B=a_1r_2`.

Suppose two distinct physical residual primes `r,r'\asymp R` divide the same `A\asymp D`. Then

\[
rr'\gg R^2=H^4,
\qquad
A\asymp D=H^3,
\]

which is impossible for large `N`. Therefore each populated `A` determines its physical `r_1` and hence `a_2=A/r_1`; likewise each `B` determines `r_2,a_1`.

Consequently all of the following can be placed inside a one-side array `u(A,p_1)` or `v(B,p_2)` exactly:

- `c_{h_i}` with `h_i=e a_i`;
- `mu(r_i)` and the exact residual-prime support;
- deterministic one-count membership;
- smooth one-side factors produced by Lemma G776.B;
- gcd/numerator descendants already fixed on the cell;
- the one-side factor `x_i^m=(Q_0/(r_ip_i))^m` from (5.2).

No artificial factorization of the deterministic one-count mask inside `A` is used.

---

## 9. Projective norm ledger

The hostile-certified material implementation gives

\[
|c_h|\ll (1+|h|/H)^{-12}.
\tag{9.1}
\]

Thus on the core cell the material amplitude is bounded, and its tail may be made arbitrarily log-small after the original `H^{-1}` normalization. Every retained smooth tensor factor has fixed-polylog seminorm and sup norm.

For one projective mode, exact product injectivity from G724 gives

\[
\begin{aligned}
\|u_\rho\Lambda\|_2^2
&=\sum_{A\asymp D}\sum_{p_1\asymp G}
 |u_\rho(A,p_1)|^2\Lambda(p_1)^2\\
&\ll DG\,L^{C_1}
=P L^{C_1},
\end{aligned}
\tag{9.2}
\]

and identically

\[
\|v_\rho\Lambda\|_2^2\ll P L^{C_1}.
\tag{9.3}
\]

The long-prime tensor `t_\rho(n)` is a product of finitely many smooth/local one-variable factors. Lemma G776.B and the Route125 normalization give

\[
\mathcal T(t_\rho)\le L^{C_2}.
\]

It is important to sum the **projective mass**, not merely count modes. G418/G528 plus (5.5) give a total coefficient/seminorm mass `L^{C_3}`. Therefore

\[
\sum_\rho
\mathcal T(t_\rho)
\|u_\rho\Lambda\|_2
\|v_\rho\Lambda\|_2
\ll
P L^{C_4},
\tag{9.4}
\]

which is exactly G724 (724.10).

The tensor truncation error can be taken `N^{-A}` and the phase truncation error `L^{-M}` with arbitrary fixed `A,M`; after the full natural `P^2L^{O(1)}` mass, choosing the tail orders larger than the fixed restoration budget makes both negligible relative to the requested Stage-B error.

**Classification:** G724 projective criterion VERIFIED for the physical prime-residual Stage-B cell.

---

## 10. Attachment to G724

G724 proves, for every fixed `M_0`,

\[
\sup_{\alpha\in\mathfrak m}
\left|\sum_{n\asymp P}t_\rho(n)\Lambda(n)e(cn\alpha)\right|
\ll
P L^{-M_0}\mathcal T(t_\rho)
\tag{10.1}
\]

for the standard smooth/local long-prime class, and the exact simultaneous-slope `L^2` identity

\[
\int_0^1|F_u(\alpha)|^2d\alpha
=
\sum_{A,p}|u_{A,p}|^2\Lambda(p)^2.
\tag{10.2}
\]

Using (9.4),

\[
\boxed{
\mathcal E_{\rm minor}^{\rm phys}
\ll P^2 L^{-M_0+C_4}.
}
\tag{10.3}
\]

Taking `M_0` larger than the complete fixed logarithmic restoration budget gives any required relative `L^{-delta}` saving.

G724's scaled-major intersection lemma simultaneously shows that the two polynomial slope prime factors can both be major only on an ordinary global polylog-denominator major arc. Its source-checked prime major-arc expansion is uniform for the separated smooth/local tensor pieces produced above. Route342 supplies the exact conditioned singular-series normalization. Therefore the major part reconstructs

\[
\mathfrak S_{E,\omega}\mathcal V_{E,\omega}
\]

with arbitrary fixed logarithmic precision, and (10.3) controls the complement.

Hence

\[
\boxed{
\mathcal R_{SS}^{E,\,\mathrm{prime\ residual\ StageB}}
\ll
(\text{natural Stage-B mass})\,L^{-\delta}
}
\tag{10.4}
\]

for some fixed `delta>0` (indeed for arbitrary fixed logarithmic strength after enlarging the prime minor-arc parameter), uniformly for every fixed adversarial even `N` and every compact strict Stage-B cell.

---

## 11. Hostile self-audit / nonclaims

1. **No target averaging.** `N` is fixed everywhere.
2. **No sign reuse.** Möbius/kappa/root-number signs are kept according to their chronology. The proof gets its saving from G724's long-prime minor arc, not from a sign already erased by a norm.
3. **No arbitrary factorization of one-count masks.** One-count structure is absorbed exactly into the grouped one-side slope arrays using residual-prime uniqueness.
4. **No freezing of `n`.** The entire point is to retain the full long-prime `n` sum in every tensor mode.
5. **No unjustified claim that the original off-shell modular phase is smooth.** It is removed by the exact shell-replacement lemma only because its Gram product is identically one on integer solutions.
6. **No `N^{o(1)}` hidden in the final logarithmic budget.** G418 supplies a finite `L^{O(1)}` tensor expansion; G528 explicitly states that the current material/reciprocity derivatives admit fixed-polylog Abel cost.
7. **Bounded shift only.** The proof uses the actual `k=O(1)`. An enlarged `|k|<=L^B` packet would need a separate coefficient-mass audit; it is not silently included.
8. **Scope.** This closes the prime-residual Stage-B analytic interface inherited by Route360/G724. It does not delete the separate Stage-A arithmetic constant projection and does not establish the full binary Goldbach conjecture.

---

## 12. Reusable theorem

### Theorem G776 — physical Stage-B low-projective-rank theorem

Fix a compact strict cell of the hostile-certified prime-residual U1 equality strip and a bounded nonzero physical shift `k`. After Route342 arithmetic centering and the exact gcd descent to

\[
Ap_1-Bp_2=cn,
\]

the exact physical Stage-B Gram count admits, for every fixed `M`, an on-shell-equivalent theorem-facing coefficient

\[
W^\sharp
=
\sum_{\rho\le L^{C_M}}
 u_\rho(A,p_1)v_\rho(B,p_2)t_\rho(n)
+O(L^{-M}),
\]

where every `t_\rho` belongs to G724's standard smooth/local long-prime class and

\[
\sum_\rho
\mathcal T(t_\rho)
\|u_\rho\Lambda\|_2
\|v_\rho\Lambda\|_2
\ll P L^{C_M}.
\]

Therefore G724's tensorized simultaneous-slope major/minor theorem applies and yields the required fixed-log relative asymptotic for the physical prime-residual Stage-B packet.

**Status:** `proved_lemma + inherited positive theorem attachment`.

---

## 13. Final status table

| Item | G776 verdict |
|---|---|
| exact shell replacement | **PROVED** |
| hard-`n` modular reciprocal phase on Stage-B shell | **CANCELS EXACTLY** |
| surviving Archimedean pair phase | **`e(-Nk/(q1q2))`, n-independent** |
| projective rank of surviving pair phase | **`O_M(log log N)` (hence polylog)** |
| one-count selector hard-`n` dependence | **NONE** |
| `(n,rp)=1` / slope coprimality | **AUTOMATIC on physical scales** |
| exceptional `n|N` layer | **at most one hard prime / lower-dimensional** |
| root-number chronology | **already cancels/reassembles; not reused** |
| hard-`n` grouped Vaughan coefficient | **reassembled to genuine `Lambda(n)`; complementary Type-I power-small** |
| Route125 smooth joint amplitude | **finite `L^{O(1)}` tensor rank/mass; arbitrary tail** |
| slope grouping multiplicity | **ONE-COUNT / no divisor loss** |
| G724 projective norm (724.10) | **VERIFIED** |
| G724 major/minor attachment | **PASS** |
| prime-residual Stage B | **CLOSED at this interface** |
| Stage A constant projection | **OPEN / separate** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |
