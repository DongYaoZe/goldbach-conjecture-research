# G713 RESULT — product-of-two moving Rankin–Selberg Gram covariance attack for I30

Date: 2026-08-31
Durable child: `goldbach-g713-260831`

## Verdict

\[
\boxed{\textbf{STRUCTURAL ADVANCE + SINGLE-RS-COVER NO-GO; I30 STILL OPEN}}
\]

G713 does **not** close I30. It sharpens the post-Route319/Route344 problem in three rigorous ways.

1. The two positive Rankin–Selberg self-Grams produced by the Pascadi–Thorner two-moving PSD inequality do **not** need to be separated by Cauchy/Hölder: their pointwise product is exactly one positive semidefinite Schur/Kronecker-product Gram on the pair index. Thus the common physical `k` covariance can be retained algebraically.
2. A universal reduction of this product Gram to **one ordinary standard Rankin–Selberg Gram** is impossible already at `p^2`: a single standard RS `p^2` Gram has at most two Schur features, hence rank at most `2`, while the product of two independent GL2 RS `p^2` Grams can have rank `4`. PSD domination cannot overcome this rank mismatch.
3. Route344's exact `sqrt(w_chi)` normalization is not neutralized by Gauss-character Parseval alone. On the prime residual cell `v=p,(S,p)=1`,
   \[
   \sum_{\chi\bmod p}|A_p(\chi;\alpha)|^2=1,
   \qquad
   \sum_{\chi\bmod p}|A_p(\chi;\alpha)|^2w_\chi
   =\frac{1+p^2(p-2)}{(p-1)^2}\sim p.
   \]
   Therefore the full repaired-overlap power ledger still requires an explicit physical normalization compensation audit.

Pascadi–Thorner's two-moving PSD theorem is primary-source valid, but their power-saving large sieve is a one-moving-family quadratic norm with optional fixed partner. Humphries–Yang's 2026 GL2 x GL2 spectral reciprocity is also primary-source valid and highly relevant methodologically, but its stated amplified reciprocity does not furnish the moving-pair I30 operator norm with common `q,r,d,k`, moving cusps/characters/levels and unequal Fourier dilations.

The shortest surviving theorem target is therefore a **direct large sieve / relative trace / vector-valued spectral-reciprocity estimate for the moving Schur-product RS Gram**, after the repaired Route344 normalization has been restored through the physical transform.

**I30 remains OPEN. Goldbach remains OPEN.**

---

## 1. Starting interface

Route319 supplies two independent balanced spectral sides sharing

\[
\boxed{q,r,d,k}.
\]

Its inherited coefficient-blind energy coordinate is

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\tag{1.1}
\]

so the inherited missing gain is

\[
\boxed{P^{1/2+2\delta}}.
\tag{1.2}
\]

The literal same-`b` diagonal is `P^(5+o(1))`, hence subcritical for `delta<1/4`.

Repaired Route344/G684 changes the source-facing overlap packet. On one side put

\[
v=\frac q{(q,sc)},\quad c=hc_0,\quad S=sh,\quad(c_0,v)=1.
\]

The residual phase is

\[
e_v(\alpha c_0)
=\sum_{\chi\bmod v}A_v(\chi;\alpha)\overline\chi(c_0),
\qquad
A_v(\chi;\alpha)=\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)},
\tag{1.3}
\]

with

\[
\sum_\chi |A_v(\chi;\alpha)|^2=1.
\tag{1.4}
\]

For primitive parent `chi*` of conductor `d_chi`, the source-legal character-wise data are

\[
L_\chi=Sd_\chi,
\qquad
g_\chi=(S,d_\chi),
\qquad
w_\chi=\frac{d_\chi}{g_\chi}.
\tag{1.5}
\]

Drappeau's general-cusp Kuznetsov formula has geometric normalization `1/c` and spectral normalization `sqrt(mn)rho(m)rho(n)`. Under the Route344 cusp dilation the exact packet therefore carries both

\[
k\mapsto w_\chi k
\quad\text{and}\quad
\sqrt{w_\chi}.
\tag{1.6}
\]

Thus the repaired two-sided object has coherent `chi_+,chi_-`, character-wise levels, moving cusp numerator packets, generally unequal indices `w_{chi+}k,w_{chi-}k`, exact `sqrt(w)` normalization, and Maass/holomorphic/Eisenstein spectra.

G684 explicitly declined to re-certify the old global energy exponent after this normalization repair. Accordingly (1.1)–(1.2) remain the hostile Route319 target, but on the full repaired overlap sector the numerical deficit is conditional on a future power-neutral restoration audit.

---

## 2. Pascadi–Thorner: genuine two-moving PSD algebra, but not the needed large sieve

Primary source checked directly:

`outputs/G697/sources/V4_PascadiThorner_LargeSieve.tex`.

Proposition `prop:inequality-RS-covers(ii)` allows two finite moving families `S1,S2`. In the ordinary RS case it gives, for each ideal `n`,

\[
\left|\sum_{\pi_1\in S_1}\sum_{\pi_2\in S_2}
 v(\pi_1)w(\pi_2)\lambda_{\pi_1\times\pi_2}(n)\right|^2
\le G_+(n)G_-(n),
\tag{2.1}
\]

where both `G_+` and `G_-` are positive self-Gram kernels.

This is genuinely two-moving; neither family is frozen.

But the power-saving Theorem `thm:large-sieve-general` in the same source is of the shape

\[
\sum_{\pi\in S}
\left|\sum_n a(n)\lambda^\circ_{\pi\times\pi_0}(n)\right|^2,
\tag{2.2}
\]

with one moving family `S` and fixed partner `pi0`. It does not estimate the I30 product

\[
\sum_k G_+(k)G_-(k)
\tag{2.3}
\]

while the common DFI variables remain attached.

**Classification:** primary-source verified.

---

## 3. Exact nonseparated product-Gram reformulation

Write the two PSD kernels abstractly as

\[
G_+=F_+F_+^*,\qquad G_-=F_-F_-^*.
\]

Then the Schur product theorem has the explicit feature realization

\[
\boxed{
G_+\circ G_-=(F_+\odot F_-)(F_+\odot F_-)^*,
}
\tag{3.1}
\]

where `odot` is the row-wise tensor/Khatri–Rao feature product. Entrywise the pair-family kernel is simply

\[
(G_+\circ G_-)_{(x,y),(x',y')}
=G_+(x,x')G_-(y,y').
\tag{3.2}
\]

Hence the product of the two PT self-Grams is itself one PSD Gram on the pair index. This keeps the common physical `k` and proves that a plus/minus Cauchy separation is not algebraically necessary.

However, (3.1) does not reduce feature dimension; generically it multiplies it. The `p^2` calculation below makes that obstruction exact.

**Classification:** proved linear-algebra lemma.

---

## 4. New `p^2` rank obstruction

At an unramified prime, the standard Rankin–Selberg prime-square coefficient has the Cauchy/Schur decomposition

\[
\lambda_{\Pi\times\widetilde\Pi'}(p^2)
=s_{(2)}(A_\Pi)\overline{s_{(2)}(A_{\Pi'})}
+s_{(1,1)}(A_\Pi)\overline{s_{(1,1)}(A_{\Pi'})}.
\tag{4.1}
\]

There are exactly two partitions of `2`. Therefore for **any degree** of `Pi`, every finite standard RS family Gram at `p^2` has

\[
\boxed{\operatorname{rank}H\le2.}
\tag{4.2}
\]

Now choose two legitimate tempered spherical GL2 local parameters:

\[
(i,-i),
\qquad
(e^{i\pi/6},e^{-i\pi/6}).
\]

Their degree-2 Schur feature vectors are respectively

\[
u=(-1,1),\qquad v=(2,1).
\tag{4.3}
\]

The corresponding two-point one-side RS Gram is

\[
K=
\begin{pmatrix}
2&-1\\
-1&5
\end{pmatrix},
\qquad
\det K=9,
\qquad
\operatorname{rank}K=2.
\tag{4.4}
\]

For two independent sides, the product Gram is `K tensor K`, hence

\[
\boxed{\operatorname{rank}(K\otimes K)=4.}
\tag{4.5}
\]

If `0<=A<=B` are PSD, then `ker(B) subset ker(A)`: for `Bx=0`,

\[
0\le x^*Ax\le x^*Bx=0.
\]

Thus `rank(A)<=rank(B)`. A rank-at-most-2 standard RS Gram therefore cannot PSD-dominate the rank-4 product Gram.

Consequently

\[
\boxed{
\text{there is no universal single-standard-RS PSD cover of the two-RS product Gram.}
}
\tag{4.6}
\]

This is a local no-go for the simplest reduction strategy. It does **not** rule out a vector-valued/multi-kernel RS theorem, pair-family trace formula, or direct Schur-product-Gram large sieve.

**Classification:** proved local no-go lemma.

---

## 5. Natural GL4 tensor lift also fails pointwise

With the same two feature vectors, the product of the two self-RS `p^2` coefficients is

\[
(1+1)(4+1)=10.
\tag{5.1}
\]

For the natural tensor Satake set, the degree-2 Schur features are

\[
s_{(2)}(u\otimes v)
=u_{(2)}v_{(2)}+u_{(1,1)}v_{(1,1)}=-1,
\]

\[
s_{(1,1)}(u\otimes v)
=u_{(2)}v_{(1,1)}+u_{(1,1)}v_{(2)}=1.
\tag{5.2}
\]

Hence the GL4 tensor-lift self-RS prime-square coefficient is

\[
|-1|^2+|1|^2=2.
\tag{5.3}
\]

Therefore

\[
\boxed{10>2.}
\tag{5.4}
\]

So the natural tensor lift is not a universal coefficientwise positive cover of the product Gram, even in a tempered unramified model.

`outputs/G713/checker.py` reproduces this exactly.

---

## 6. Route344 width factor is not killed by character Parseval

Take an odd prime residual modulus

\[
v=p,\qquad(S,p)=1.
\]

The principal character has conductor `1`, `w=1`, and `|tau|^2=1`. Each of the `p-2` nonprincipal characters is primitive of conductor `p`, so `w=p` and `|tau|^2=p`.

Thus ordinary Gauss Parseval is exactly

\[
\frac1{(p-1)^2}
+(p-2)\frac p{(p-1)^2}=1.
\tag{6.1}
\]

But the exact source-normalized factor is `sqrt(w)`, so the squared packet mass is

\[
\sum_\chi |A_p(\chi;\alpha)|^2w_\chi
=
\frac{1+p^2(p-2)}{(p-1)^2}
=p+O(1).
\tag{6.2}
\]

Therefore

\[
\boxed{
\text{character Parseval alone does not make the Route344 width normalization power-neutral.}
}
\tag{6.3}
\]

This does not prove a final `p` loss: a compensating geometric/Bessel/physical normalization may exist elsewhere. It proves that the compensation must be explicitly exhibited.

**Classification:** exact proved local guardrail.

---

## 7. Humphries–Yang 2026 spectral reciprocity audit

Primary arXiv source checked directly:

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`.

Humphries–Yang, *Rankin–Selberg Subconvexity via Spectral Reciprocity*, proves explicit GL2 x GL2 reciprocity with precise conductor/test-vector control. Theorem `thmA` is a regularized identity between twisted and dual cusp/Eisenstein/constant/residual moments for fixed automorphic input data. Their amplified form, including Corollary `cor4.2` and Theorem `thm4.4`, inserts an auxiliary Hecke amplifier.

This is a genuine modern product-GL2 spectral reciprocity mechanism. But its theorem shape is not the I30 operator:

- it does not sum over two independently moving Route344 spectral families as one quadratic pair-family norm;
- its amplifier is not the common physical `k` Schur-product kernel;
- it does not accept the linked `q,r,d,k`, coherent character packets, moving generalized cusps, character-wise levels, and unequal `w_+k,w_-k` and return the required `P^(1/2+2delta)` saving.

So it remains a methodological direction, not a source-legal closure of G713.

**Classification:** primary-source theorem-shape no-go.

---

## 8. Exact successor theorem after G713

After a legal local-vector-to-RS conversion, do **not** separate the two self-Grams. The operator to control is schematically

\[
\mathcal G(k)=
G_+\big(w_{\chi_+}k;q,r,d,\chi_+,u_+,L_+\big)
\circ
G_-\big(w_{\chi_-}k;q,r,d,\chi_-,u_-,L_-\big),
\tag{8.1}
\]

and then

\[
\boxed{\sum_k\mathcal G(k)}.
\tag{8.2}
\]

A successful theorem must retain:

1. both independent balanced physical arrays;
2. common `q,r,d,k`;
3. coherent `chi_+,chi_-` Gauss packets;
4. levels `S_+d_{chi+}`, `S_-d_{chi-}`;
5. moving cusp numerator packets;
6. unequal Fourier dilations `w_{chi+}k,w_{chi-}k`;
7. exact `sqrt(w_chi)` source normalization;
8. Maass, holomorphic and Eisenstein spectra;
9. inherited gcd/localizer/one-count conditions;
10. one fixed adversarial Goldbach target.

Conditional on a future proof that repaired Route344 restoration is power-neutral globally, (8.2) must save

\[
\boxed{P^{1/2+2\delta}}
\]

relative to the inherited raw energy to reach

\[
P^{11/2-2\delta+o(1)}.
\]

No audited theorem from Pascadi–Thorner, Drappeau, Humphries–Yang, or the cited project ancestry supplies this estimate.

---

## 9. Classification table

| Claim | G713 status |
|---|---|
| Route319 inherited `P^6 -> P^(11/2-2delta)` ledger | **HOSTILE-CERTIFIED ANCESTRY** |
| same-`b` diagonal `P^5` | **SUBCRITICAL** |
| Route344 repaired `chi`, level, cusp, `w_chi k`, `sqrt(w_chi)` packet | **SOURCE-AUDITED INPUT** |
| PT two-moving PSD RS inequality | **YES / PRIMARY SOURCE** |
| product of the two PSD self-Grams is exactly one Schur-product Gram | **YES / PROVED** |
| one standard RS `p^2` Gram has rank `<=2` | **YES / PROVED** |
| two independent GL2 RS `p^2` Grams can have product rank `4` | **YES / PROVED** |
| universal single-standard-RS PSD cover of product Gram | **NO / PROVED RANK OBSTRUCTION** |
| natural GL4 tensor lift pointwise dominates product Gram | **NO / EXPLICIT TEMPERED COUNTEREXAMPLE** |
| Gauss Parseval alone neutralizes `sqrt(w_chi)` | **NO / EXACT PRIME-CELL CHECK** |
| Humphries–Yang gives explicit GL2 x GL2 spectral reciprocity | **YES / PRIMARY SOURCE** |
| current HY theorem is the required moving-pair I30 large sieve | **NO** |
| full repaired-overlap `P^6` ledger already re-certified | **NO / REQUIRES NORMALIZATION AUDIT** |
| Schur-product Gram controlled at inherited target scale | **OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 10. Reproducibility and source ledger

Exact diagnostic files:

- `outputs/G713/checker.py`
- `outputs/G713/checker.txt`

The checker verifies rank `2`, product rank `4`, tensor comparison `10>2`, exact Parseval `1`, and the width-weighted mass `~p`.

Source hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
12d7b9e353be223317dfc5ca880d7d576bb0a7ea421ae8a50eb055db84641346  tasks/G713.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
c4a669e680c4f5c2a0c391a7adfe65b69a70259a4f7d2805d2925d3f85a3050a  outputs/G684/RESULT.md
bc970df2f38144a7632f39a87acdca837dcfc96c39d0e6a447759ff8fc276166  outputs/G697/RESULT.md
98a4649086e2b9c0e39d7d5fd6066ab798738d0a9af753445308a73108c4424f  outputs/G702/RESULT.md
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G697/sources/V4_PascadiThorner_LargeSieve.tex
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca  outputs/G713/sources/hy2606/GL_2x_GL_2.tex
```

No withdrawn/corrected theorem is used positively. No Lean/lake. No push.

## Bottom line

The post-PSD I30 wall is now a concrete Schur-product Gram operator problem. Positivity can be retained without separating the two spectra, but the feature space genuinely grows: at `p^2`, the product has rank `4` while one standard RS Gram has rank at most `2`. This blocks the simplest ordinary-RS/tensor-lift reduction.

Simultaneously, the repaired Route344 width factor is not erased by character Parseval, so the complete overlap-sector power ledger must still be restored before the inherited numerical deficit is advertised as an all-cell certified exponent.

\[
\boxed{\textbf{I30 OPEN. Goldbach OPEN.}}
\]
