# G744 RESULT — moving Schur-product Rankin–Selberg Gram large-sieve attack

Date: 2026-09-01  
Durable child: `goldbach-g744-260831`  
Logical session: `s_aba7a9bf9890710a98020ce9`

## Verdict

\[
\boxed{\textbf{STRUCTURAL REFINEMENT + SHARPER MATRIX/PAIR-TRACE TARGET; I30 STILL OPEN}}
\]

G744 does **not** close I30. It produces two new proved algebraic lemmas/structural refinements and one more precise candidate architecture.

1. **Common-`k` Schur/Bessel lemma.** If the two moving spectral sides have common-`k` feature Grams `A` and `B`, then the tensor-feature common-`k` Gram is `A\circ B` and
   \[
   \boxed{
   \|A\circ B\|
   \le
   \min\!\left(
      \|A\|\max_k B_{kk},
      \|B\|\max_k A_{kk}
   \right).
   }
   \tag{0.1}
   \]
   Thus a vector-valued Kuznetsov treatment can beat the product of two one-family large-sieve constants **only if** one proves a power gap between a full frame norm and the largest single-`k` column mass on at least one side. Current audited one-family theorems do not provide the `P^{1/2+2\delta}` gap required by I30.
2. **DFI `r`-channel fiber structure.** After fixing every auxiliary Fourier/Mellin separation parameter, the pair coefficient operator at fixed `(q,d)` is a sum of at most `\varphi(q)` rank-one outer products indexed by the common DFI residue `r`:
   \[
   \boxed{
   \Omega_{q,d,\xi}
   =\sum_{r\bmod q}^{*}
      e_q(-rd)\,
      a^+_{q,r,d,\xi}
      (a^-_{q,r,d,\xi})^*,
   \qquad
   \operatorname{rank}\Omega_{q,d,\xi}\le\varphi(q).
   }
   \tag{0.2}
   \]
   The full operator is an integral/superposition of these fibers, so no global rank-`q` claim is made after integrating `\xi`. Still, (0.2) exposes a structured `q`-channel subspace that a generic Cartesian pair-family large sieve discards.
3. **Candidate pair-trace geometry.** The common Fourier frequency is naturally enforced by a diagonal/skew-diagonal unipotent period on `PGL_2\times PGL_2`, not by a product of two independent PBK formulas. For Route344's unequal dilations `w_+k,w_-k`, a bare skew period selects proportional indices; when `g=(w_+,w_-)>1`, an additional coherent congruence projector is required to recover the exact common-base-`k` one-count.

The repaired physical power target is unchanged:

\[
\boxed{
\mathcal E_{\rm phys}\ll P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\qquad
\text{missing gain }P^{1/2+2\delta}.
}
\tag{0.3}
\]

The possible `P^{1+o(1)}` loss produced by blindly Cauchy-separating Route344 characters and cusp labels is an **artificial spectral-majorant cost**, not part of the physical deficit. A successful theorem must retain the coherent character–cusp one-count rather than first pay that factor.

Humphries–Yang's 2026 `GL_2\times GL_2` spectral reciprocity, Hu–Petrow–Young's 2026 generalized one-`PGL_2` PBK/optimal large sieve, Pascadi–Thorner's two-moving PSD Rankin–Selberg inequality, and Drappeau's fixed-cusp large sieve are all genuinely relevant primary-source inputs, but none states the required DFI-conditioned moving pair-family common-`k` operator estimate.

\[
\boxed{\textbf{I30 OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Audited starting interface and the true deficit

Route319/G665 and the exact physical Route305/G649 packet retain the common variables

\[
\boxed{q,r,d,k}
\]

across the two balanced sides. The physical shifted-level energy can be written schematically as

\[
\mathcal E_{\rm phys}
=
\sum_{d,k}
\left|
\sum_b
\Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b)
\right|^2.
\tag{1.1}
\]

The hostile-certified coefficient-blind scale and sufficient target are

\[
\mathcal E_{\rm phys}\ll P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)}.
\tag{1.2}
\]

Thus the required off-diagonal covariance gain is

\[
\boxed{P^{1/2+2\delta}}.
\tag{1.3}
\]

The literal same-`b` diagonal is only

\[
P^{5+o(1)},
\tag{1.4}
\]

so it is subcritical for fixed `0<\delta<1/4`.

### Repaired Route344 normalization

On one repaired overlap side,

\[
v=\frac q{(q,sc)},
\qquad S=sh,
\qquad
A_v(\chi;\alpha)=\frac{\overline\chi(\alpha)\tau_v(\chi)}{\varphi(v)},
\tag{1.5}
\]

with primitive-parent conductor `d_\chi`, level

\[
L_\chi=S d_\chi,
\tag{1.6}
\]

and width/dilation

\[
w_\chi=\frac{d_\chi}{(S,d_\chi)}.
\tag{1.7}
\]

The source-normalized packet carries both `w_\chi k` and `\sqrt{w_\chi}`. G717 proves

\[
\sum_{\chi\bmod v}|A_v(\chi;\alpha)|^2w_\chi
\asymp \frac{v}{(S,v)},
\tag{1.8}
\]

while blind positive separation of both character and cusp labels has joint coefficient-square mass

\[
\sum_\chi |A_v(\chi;\alpha)|^2w_\chi\varphi((S,d_\chi))
=v^{1+o(1)}.
\tag{1.9}
\]

Since two residual conductors can together produce a crude loss as large as `P^{1+o(1)}`, it is essential to distinguish:

- the **certified physical** energy (1.2), whose true missing gain is (1.3);
- an **uncertified positively separated repaired spectral majorant**, which may be artificially larger.

G744 targets the former. It never promotes the artificial family loss into the physical deficit.

**Classification:** hostile-certified/repaired ancestry.

---

## 2. Correct pair-family versus common-`k` Gram typing

There are two related but different Grams in the problem.

### 2.1 Pair-family Gram

Let the plus moving family be indexed by `i\in I`, with features `f_i`, and the minus family by `j\in J`, with features `g_j`:

\[
G_+(i,i')=\langle f_i,f_{i'}\rangle,
\qquad
G_-(j,j')=\langle g_j,g_{j'}\rangle.
\tag{2.1}
\]

The pair feature is

\[
h_{i,j}=f_i\otimes g_j,
\]

and its Gram is

\[
\boxed{G_{\rm pair}=G_+\otimes G_-}.
\tag{2.2}
\]

If the two kernels are first lifted to the common pair index `I\times J`, then their Schur product equals (2.2). This is the G717 typing repair. A bare expression `G_+\circ G_-` is not well typed when `I` and `J` are different sets.

### 2.2 Common-`k` Gram

Now reverse the viewpoint. For each physical frequency `k`, collect the one-side spectral coefficient vector into Hilbert-space columns

\[
u_k\in H_+,
\qquad
v_k\in H_-.
\tag{2.3}
\]

Define the `k`-side Grams

\[
A_{k\ell}=\langle u_\ell,u_k\rangle,
\qquad
B_{k\ell}=\langle v_\ell,v_k\rangle.
\tag{2.4}
\]

The tensor column is

\[
h_k=u_k\otimes v_k,
\]

so

\[
\boxed{
\langle h_\ell,h_k\rangle
=A_{k\ell}B_{k\ell},
\qquad
G_k=A\circ B.
}
\tag{2.5}
\]

This second Schur product is literally well typed because both matrices are indexed by the same physical `k` set. It is the right orientation for a vector-valued/common-`k` large-sieve analysis.

**Classification:** proved linear algebra.

---

## 3. Common-`k` Schur/Bessel operator lemma

### Lemma 3.1

Let `A,B` be finite positive semidefinite matrices on the same index set. Then

\[
\boxed{
\|A\circ B\|_{2\to2}
\le
\|A\|_{2\to2}\max_k B_{kk}.
}
\tag{3.1}
\]

By symmetry,

\[
\boxed{
\|A\circ B\|_{2\to2}
\le
\|B\|_{2\to2}\max_k A_{kk}.
}
\tag{3.2}
\]

Hence

\[
\boxed{
\|A\circ B\|
\le
\min\left(
\|A\|D_B,
\|B\|D_A
\right),
\qquad
D_A=\max_k A_{kk},\ D_B=\max_k B_{kk}.
}
\tag{3.3}
\]

### Proof

Because `B\ge0`, choose a Gram factorization

\[
B_{k\ell}=\sum_j\overline{b_{jk}}b_{j\ell}.
\]

For each `j`, put

\[
D_j=\operatorname{diag}(b_{jk})_k.
\]

Then entrywise

\[
A\circ B=\sum_jD_j^*AD_j.
\tag{3.4}
\]

For any vector `x`,

\[
\begin{aligned}
x^*(A\circ B)x
&=\sum_j(D_jx)^*A(D_jx)\\
&\le \|A\|\sum_j\|D_jx\|_2^2\\
&=\|A\|\sum_kB_{kk}|x_k|^2\\
&\le\|A\|\max_kB_{kk}\,\|x\|_2^2.
\end{aligned}
\tag{3.5}
\]

This proves (3.1); interchange `A,B` for (3.2). Infinite Hilbert-space column families follow by finite truncation when the relevant operators are bounded. `\square`

### Sharpness guardrail

If only one physical column `k_0` is nonzero on both sides, then equality holds in the first bound. Therefore (3.1) by itself cannot force any cancellation; its value is that it identifies exactly what additional theorem would make vectorization useful.

### I30 consequence

Suppose a one-side large sieve gives frame bounds

\[
\|A\|\le B_+,
\qquad
\|B\|\le B_-,
\]

and let

\[
D_+=\sup_k\|u_k\|^2,
\qquad
D_-=\sup_k\|v_k\|^2.
\]

The naive separated estimate pays `B_+B_-`. Lemma 3.1 replaces this by

\[
\min(B_+D_-,B_-D_+).
\tag{3.6}
\]

Thus to obtain a factor `P^{1/2+2\delta}` relative to the separated scale by this mechanism alone, one needs, on at least one side,

\[
\boxed{
\frac{B_\pm}{D_\pm}
\ge P^{1/2+2\delta-o(1)}.
}
\tag{3.7}
\]

No audited source theorem currently supplies (3.7) for the repaired moving-cusp/character Route344 packet.

**Classification:** Lemma 3.1 is `proved_lemma`; (3.7) is an `open theorem interface`.

---

## 4. Vector-valued Kuznetsov: what it gives and what it does not

A scalar bounded operator on an `\ell^2` coefficient space extends to Hilbert-valued coefficients with the same operator norm by tensoring with the identity on the auxiliary Hilbert space. Thus a source-legal one-side Kuznetsov/large-sieve operator can, at the abstract Hilbert level, be used vector-valuedly without an extra dimensional loss.

That observation is useful but insufficient. The pair tensor column is still `u_k\otimes v_k`, and Lemma 3.1 shows that the only automatic improvement over separate norms is a full-frame versus max-column ratio.

### Drappeau comparison

G717's direct primary-source audit gives, for one repaired character-wise cusp,

\[
\mu(\mathfrak a)=\frac1{S w_\chi}.
\tag{4.1}
\]

If the base physical frequency length is `K` and the source index is `N\asymp w_\chi K`, the printed `N`-dependent large-sieve factor has the cancellation

\[
d_\chi^{1/2}\mu(\mathfrak a)N
=\frac{K\sqrt{d_\chi}}{S}.
\tag{4.2}
\]

This confirms that the explicit width should not be charged blindly. But the proposition is for a fixed source cusp; it does not give a coherent `(\chi,u)` pair-packet theorem or a power version of (3.7).

### Hu–Petrow–Young comparison

Hu, Petrow and Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum Math. Sigma 14 (2026), e27, develop a generalized **one-`PGL_2`** PBK/relative trace formula with specified nonarchimedean local components and projection-type local operators. Their Theorem 1.23 proves the optimal one-family inequality

\[
\sum_{\pi\in\mathcal F}
\left|\sum_{n\le X}a_n\lambda_\pi(n)\right|^2
\ll_\varepsilon
(|\mathcal F|+X)(XqT)^\varepsilon
\sum_{n\le X}|a_n|^2.
\tag{4.3}
\]

This primary source demonstrates substantial matrix/operator flexibility **inside one spectrum**. It does not state a two-moving-family common-`k` large sieve, and the optimal one-family constant (4.3) does not by itself prove the column-delocalization ratio (3.7).

Therefore:

\[
\boxed{
\text{vector-valued Kuznetsov is a legal packaging device, not yet the missing power-saving theorem.}
}
\tag{4.4}
\]

**Classification:** primary-source comparison + theorem-shape no-go.

---

## 5. Why a generic product PBK / pair-family large sieve is still too weak structurally

Taking a product of two one-`PGL_2` PBK formulas on

\[
G\times G
\]

with a product test function yields a spectral family indexed by a Cartesian pair. If the geometric and spectral tests also factor, the resulting operator norm factorizes into the two one-family controls. This retains positivity but creates no new common-`k` cancellation.

A hypothetical “optimal” large sieve for **arbitrary coefficients on the whole Cartesian pair family** would still be dimension/cardinality driven. It has no reason to exploit that the actual I30 coefficient matrix comes from:

- the common DFI residue `r`;
- the phase `e_q(-rd)`;
- two balanced physical arrays;
- the same physical `k`;
- coherent Route344 character/cusp packets;
- exact one-count local geometry.

Thus the useful target is not a generic large sieve for all vectors in `H_+\otimes H_-`; it is a large sieve for the **structured low-channel subspace actually populated by the DFI transform**.

This conclusion is qualitative and does not assign a new global exponent to an unrestricted product family.

**Classification:** structural no-go / theorem-interface refinement.

---

## 6. Skew-diagonal unipotent period: a candidate pair-trace geometry

Suppose, temporarily, that the two spectral forms have Fourier expansions along a common unipotent coordinate with indices `m,n`. If one integrates their product along

\[
x\longmapsto
\big(n(w_-x),n(w_+x)\big)
\subset G\times G,
\tag{6.1}
\]

then Fourier orthogonality imposes

\[
\boxed{m w_-=n w_+.}
\tag{6.2}
\]

This is exactly the type of relation needed to keep the two unequal Route344 dilations tied to one physical base frequency.

### The gcd / one-count guardrail

Write

\[
g=(w_+,w_-),
\qquad
w_+=ga,
\qquad
w_-=gb,
\qquad
(a,b)=1.
\tag{6.3}
\]

Equation (6.2) becomes

\[
mb=na,
\]

so all solutions have

\[
m=at,
\qquad
n=bt.
\tag{6.4}
\]

But the physical Route344 pair is

\[
m=w_+k=gak,
\qquad
n=w_-k=gbk,
\tag{6.5}
\]

which is only the subfamily

\[
t\equiv0\pmod g.
\tag{6.6}
\]

Therefore a bare skew-diagonal period admits extra proportional pairs whenever `g>1`. A legal pair trace must add a coherent congruence projector enforcing (6.6). Formally one may express

\[
1_{g\mid t}
=\frac1g\sum_{h\bmod g}e_g(ht),
\tag{6.7}
\]

and realize the additive phases by suitable rational/unipotent translates, but **the `h`-packet must remain coherent**. Paying `g` by a blind positive split can recreate exactly the normalization/family loss that Route344 warns against.

### Character dependence

The widths `w_{\chi_+},w_{\chi_-}` vary with the coherent Gauss-character packet. Hence one fixed skew embedding does not handle the whole repaired cell. The natural candidate is a finite matrix/superposition of local skew periods indexed by

\[
(\chi_+,u_+;\chi_-,u_-),
\]

with the exact Gauss coefficients and cusp labels retained before positivity.

This is a plausible **pair-relative-trace architecture**, not a proved automorphic theorem. No current audited PBK formula is being reinterpreted as already providing it.

**Classification:** exact Fourier-selection lemma + `candidate` architecture.

---

## 7. Humphries–Yang spectral reciprocity audit

Primary source re-opened directly:

`outputs/G713/sources/hy2606/GL_2x_GL_2.tex`  
SHA-256 `1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca`.

Humphries and Yang, *Rankin–Selberg Subconvexity via Spectral Reciprocity* (2026), prove an explicit `GL_2\times GL_2` spectral reciprocity identity. In the source:

- Theorem `thmA` relates twisted cusp/Eisenstein moments to dual constant/cusp/Eisenstein/residual moments as meromorphic functions.
- Section 4 fixes automorphic input data `\pi,\pi'` and introduces a Hecke amplifier through auxiliary primes and translates.
- Corollary `cor4.2` is the amplified reciprocity identity.
- Theorem `thm4.4` evaluates the regularized identity at the central parameters used for subconvexity.

This is methodologically close to what G744 wants: a nontrivial spectral identity can move a product-`GL_2` problem to a dual side while retaining structured local data.

However, the stated source theorem does **not** accept as an input:

1. two independently moving Route344 spectral families;
2. their character-wise moving levels `S_\pm d_{\chi_\pm}`;
3. moving generalized cusps `u_\pm`;
4. the common DFI variables `q,r,d,k`;
5. unequal Fourier indices `w_{\chi_+}k,w_{\chi_-}k`;
6. the full coherent character/cusp one-count packet;
7. an arbitrary pair coefficient matrix arising from both balanced physical arrays;

and then return the I30 quadratic operator norm with the gain (1.3).

Applying the current reciprocity **form by form** and then positively summing the moving pair family would discard precisely the covariance that G744 must save.

The viable HY-inspired research direction is therefore to build a new reciprocity formula whose local test data encode the coherent skew pair period of §6 and whose dual-side estimates are uniform over the DFI moving packet. That would be a genuinely new theorem, not a black-box corollary of the current source.

**Classification:** primary-source theorem-shape no-go; adaptation remains `open`.

---

## 8. Matrix-valued amplification

The phrase “matrix-valued amplifier” can mean two different things here.

### 8.1 Separable matrix amplification

An amplifier of the form

\[
\mathcal A_+\otimes\mathcal A_-
\tag{8.1}
\]

acts independently on the two moving families. Its norm factorizes, so absent a new structured endpoint it reproduces the separate-spectrum barrier. It does not use the common `r,d,k` as a nonseparable object.

### 8.2 Nonseparable pair amplification

A useful amplifier would act directly on the pair feature space and favor the DFI-populated low-channel matrices while suppressing generic Cartesian directions.

G713/G717 gives a local warning. At `p^2`, one ordinary standard Rankin–Selberg Gram has rank at most `2`, while the product of two independent GL2 self-Grams can have rank `4`; the natural GL4 tensor lift also fails coefficientwise domination on an explicit tempered example. Thus a genuine local pair amplifier cannot simply compress back to one ordinary standard-RS two-feature channel.

Hu–Petrow–Young shows that finite-rank projection operators and rich local test functions are compatible with a one-`PGL_2` PBK framework. What is missing is the **nonseparable pair trace** whose local operator acts on the tensor feature space and is still geometrically analyzable with the Route344 moving cusp/character data.

Designing such an amplifier and proving its off-target norm is essentially another formulation of the missing pair large sieve, not a shortcut around it.

**Classification:** separable amplifier `no-go`; nonseparable amplifier `open candidate`.

---

## 9. Operator interpolation cannot create the missing power from critical endpoints

Suppose one has two operator estimates for the same normalized I30 map with power exponents `a_0,a_1`:

\[
\|T\|_{E_0\to F_0}\ll P^{a_0+o(1)},
\qquad
\|T\|_{E_1\to F_1}\ll P^{a_1+o(1)}.
\tag{9.1}
\]

Any ordinary geometric/log-convex interpolation bound has exponent

\[
(1-\theta)a_0+\theta a_1.
\tag{9.2}
\]

Therefore if every available endpoint is at the coefficient-blind critical scale, interpolation cannot produce a new exponent below all endpoints. A successful interpolation route must first supply a genuinely stronger endpoint.

Lemma 3.1 identifies one possible endpoint: a bound involving `B_+D_-` instead of `B_+B_-`. But without a power column-delocalization theorem of the form (3.7), that endpoint is not known to beat the critical scale.

Thus “operator interpolation” is not an independent source of the required `P^{1/2+2\delta}`; it can only propagate a saving obtained elsewhere.

**Classification:** proved elementary exponent guardrail.

---

## 10. The common DFI `r` gives a fibered low-rank pair operator

The coefficient-preserving DFI separation of G649 starts from

\[
F=s_+c_+-s_-c_--d=0
\]

and gives

\[
\boxed{
 e_q(rF)
=e_q(-rd)e_q(rs_+c_+)e_q(-rs_-c_-),
}
\tag{10.1}
\]

with

\[
q\ll P^{1/2+o(1)}.
\tag{10.2}
\]

After a legal Fourier/Mellin separation of the smooth delta weight, fix **all** auxiliary transform parameters `\xi`. The plus and minus one-side transforms then factor for each `r`. Write their spectral coefficient vectors as

\[
a^+_{q,r,d,\xi}\in H_+,
\qquad
a^-_{q,r,d,\xi}\in H_-.
\tag{10.3}
\]

The pair coefficient operator at this fixed fiber is

\[
\boxed{
\Omega_{q,d,\xi}
=
\sum_{r\bmod q}^{*}
 e_q(-rd)\,
 a^+_{q,r,d,\xi}(a^-_{q,r,d,\xi})^*.
}
\tag{10.4}
\]

Every summand has rank at most one. Consequently

\[
\boxed{
\operatorname{rank}\Omega_{q,d,\xi}\le\varphi(q)\le q.
}
\tag{10.5}
\]

This is the central new structural refinement of G744.

### Important qualification: fiber rank, not global rank

The full delta decomposition integrates/sums over `\xi`. A superposition of rank-`q` fibers can have much larger algebraic rank. Therefore (10.5) is **not** promoted to a global rank-`q` theorem. Any use of (10.5) must carry the transform norm and perform the `\xi` integration honestly.

### Why bare `d`-orthogonality does not solve it

When the energy square is opened, the explicit phases suggest

\[
e_q((r'-r)d).
\tag{10.6}
\]

If all other factors were independent of `d`, summing `d` over many complete residue blocks would diagonalize `r,r'`. But the actual one-side vectors in (10.3) depend materially on `d` through:

- the Kloosterman numerator `A\bar d`;
- the DFI/delta smooth transform;
- inherited localizers and gcd masks;
- the repaired cusp/character realization.

Thus G744 does **not** replace the `d`-sum by `r=r'`. The needed theorem is a joint matrix large sieve in `(d,r,k)` for a **d-varying low-channel family**.

### Quantitative significance and limitation

At the top DFI scale,

\[
q=P^{1/2+o(1)}.
\tag{10.7}
\]

So recovering an ideal full `q` of orthogonality/low-rank gain would sit at the square-root scale. But the required physical gain is

\[
P^{1/2+2\delta}.
\tag{10.8}
\]

Therefore even a perfect `P^{1/2}` top-scale `r` gain is only **borderline** and still needs an additional fixed `P^{2\delta}` saving. Smaller-`q` dyadic cells need correspondingly more compensation.

The common `r` structure is hence a serious narrowing of the target, but not an I30 deletion.

**Classification:** (10.5) `proved_lemma at fixed transform fiber`; global analytic exploitation `open`.

---

## 11. Sharpened successor theorem

The shortest surviving spectral target after G744 is not “one larger standard RS family” and not a generic Cartesian pair large sieve. It is a **DFI-conditioned coherent pair-matrix large sieve / pair relative-trace theorem**.

A schematic source-facing form is as follows. After fixing an admissible repaired p-adic cell and retaining all auxiliary transform variables, prove uniformly that

\[
\begin{aligned}
&\sum_{d,k}
\left|
\sum_{q\ll P^{1/2+o(1)}}\frac1q
\sum_{r\bmod q}^{*}e_q(-rd)
\sum_{\substack{\chi_+,u_+\\\chi_-,u_-}}
C^+_{\chi_+,u_+}C^-_{\chi_-,u_-}
\right.\\
&\hspace{42mm}\left.
\times
\big\langle a^+_{q,r,d,\chi_+,u_+},
U^+_{w_{\chi_+}k}\big\rangle
\big\langle a^-_{q,r,d,\chi_-,u_-},
U^-_{w_{\chi_-}k}\big\rangle
\right|^2\\
&\hspace{25mm}
\ll P^{11/2-2\delta+o(1)}.
\end{aligned}
\tag{11.1}
\]

Here (11.1) is schematic notation, not a claim that all source normalizations have already been absorbed into the displayed symbols. A final theorem must explicitly preserve:

1. the fixed adversarial Goldbach target;
2. both independent balanced physical arrays;
3. common DFI `q,r,d,k`;
4. the phase `e_q(-rd)`;
5. exact Gauss coefficients `A_v(\chi;\alpha)`;
6. character-wise levels `S_\pm d_{\chi_\pm}`;
7. generalized-cusp labels `u_\pm`;
8. unequal dilations `w_{\chi_+}k,w_{\chi_-}k`;
9. the exact `\sqrt{w_\chi}` source normalization and its compensating source factors;
10. Maaß, holomorphic, and Eisenstein spectra;
11. inherited gcd/localizer/far-frequency trims;
12. the one-count packet, with no Cauchy-separated character/cusp multiplicity;
13. the auxiliary Fourier/Mellin transform norm;
14. no reuse of physical Möbius/kappa/root-number signs after the inherited positive energy step.

A pair-relative-trace realization should additionally incorporate the skew-diagonal frequency selector of §6 and its `gcd(w_+,w_-)` congruence projector.

No audited current theorem proves (11.1).

---

## 12. Route-by-route decision table

| Direction | G744 decision |
|---|---|
| Keep product of two moving PSD self-Grams without plus/minus Cauchy | **YES / Route366 preserved** |
| Reduce pair Gram to one standard RS coefficient | **NO / G713-G717 rank obstruction** |
| Natural GL4 tensor lift pointwise covers it | **NO / explicit G713 counterexample** |
| Common-`k` tensor-feature Gram is a Schur product | **YES / proved** |
| Schur/Bessel bound `||A∘B|| <= ||A|| max diag(B)` | **YES / new proved lemma** |
| Vector-valued Kuznetsov alone forces the I30 saving | **NO** |
| A one-family column-delocalization ratio `>=P^(1/2+2delta)` is known | **NO / OPEN** |
| Product of two independent PBK formulas creates covariance | **NO / factorizes** |
| Generic Cartesian pair-family large sieve is the right final theorem | **NO / too unstructured** |
| Skew-diagonal pair period enforces proportional Fourier indices | **YES / exact Fourier orthogonality** |
| Bare skew period preserves exact base-`k` one-count when `gcd(w_+,w_-)>1` | **NO / needs congruence projector** |
| Humphries–Yang current reciprocity is the required moving pair large sieve | **NO / source-shape mismatch** |
| HPY operator-valued local PBK gives pair-spectrum covariance | **NO / one PGL2** |
| Separable matrix amplification closes I30 | **NO** |
| Nonseparable tensor-feature amplifier is ruled out | **NO / OPEN candidate** |
| Interpolation of only critical endpoints creates a new power | **NO** |
| Fixed-transform-fiber DFI pair operator has rank `<=phi(q)` | **YES / new proved structural lemma** |
| Bare `d`-sum gives exact `r` orthogonality in actual I30 | **NO** |
| A perfect top `q~P^(1/2)` gain alone reaches `P^(1/2+2delta)` | **NO / borderline, misses `P^(2delta)`** |
| DFI-conditioned coherent pair-matrix theorem (11.1) known | **NO / OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 13. Diagnostic

`outputs/G744/checker.py` is a dependency-free finite diagnostic. It checks representative two-column instances of Lemma 3.1, a sharp one-column case, and a toy two-`r`-channel rank-one-sum determinant. Final output:

```text
G744 CHECKER PASS
500 random 2-column Schur-multiplier inequalities checked
one-column sharpness checked
toy two-r-channel 3x3 determinant vanishes
```

The first attempted checker used NumPy, which is not installed; no package was installed and the environment was not modified. The final checker uses only the Python standard library.

Finite checks are diagnostic only. The mathematical claims used in the result are proved algebraically above or imported from explicitly identified primary sources.

---

## 14. Provenance

Project inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
ee2e1261a3fce4fec849f6a90fbf1ce3956925470e0599430af51b67c9063ffa  tasks/G744.md
1d292d84efe357ddaa6f7c65afa79b6887c26b9e17f2e7256ff02b160436629f  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
21fcd83f9a03b0f0bced2ee8bb893504014feb43a276eda10521c2ac6e997941  synthesis/PARENT_ROUTE_344_repaired_candidate_I30_padic_spectral_interface.md
de60b9f415c5b500d6523fcc2d2c3e61edd58fd0c2392e1ad8feab0d00a47a8b  synthesis/PARENT_ROUTE_366_repaired_candidate_I30_Schur_product_Gram.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
59e8e40138b90c1b9a774b758c19a41dafedbe6d0ca2fda1b02a86bc6b37fb34  outputs/G665/RESULT.md
721b65e86d28c971678a49fa76334901e983c80bb377e1e4eab6ebc745e36098  outputs/G713/RESULT.md
7455f96ad4031eb6bc51883c4ece70b828a16895a93219a585969c245d489063  outputs/G717/RESULT.md
```

Primary local sources:

```text
4998504f027df388cb17e132caeaee0b86d6f5b534306edd7b2f23fa1f35baeb  outputs/G713/sources/V4_PascadiThorner_LargeSieve.tex
871f1f293d2a72d940e8660804ff000b2a64de87d0098ba2aafcb5eccf69b763  outputs/G56/drappeau_src/divtm-siegel.tex
1388f414f561e39a60c5574a95fa25a61bfe0b34c7c0c81fe5abfe20f6fb4eca  outputs/G713/sources/hy2606/GL_2x_GL_2.tex
```

Fresh published primary source checked on 2026-09-01:

- Yueke Hu, Ian Petrow, Matthew P. Young, *A generalized PGL(2) Petersson/Bruggeman-Kuznetsov formula for analytic applications*, Forum of Mathematics, Sigma **14** (2026), e27, DOI `10.1017/fms.2026.10176`, arXiv `2411.05672`; Theorem 1.23 and the local projection-operator framework were inspected.

No withdrawn/corrected theorem is used positively. No target averaging was introduced. No Lean/lake command was run. No push was performed. G744 writes only under `outputs/G744`.

---

## 15. Bottom line

Route366 survives, but the most useful next theorem is now narrower than “a moving Schur-product RS large sieve” in the abstract.

The pair covariance has **two pieces of exploitable structure that should be kept simultaneously**:

1. common-`k` tensor columns, whose Gram obeys the Schur/Bessel bound (3.3);
2. a DFI-generated `q`-channel factorization, whose fixed-transform fibers have rank at most `\varphi(q)`.

Neither gives the missing power automatically. Current one-family large sieves do not prove enough column delocalization; bare `d`-orthogonality is invalid because the spectral vectors move with `d`; and an ideal top-scale `q` saving would still be only square-root-sized, short of `P^{1/2+2\delta}` by a fixed `P^{2\delta}`.

The strongest surviving route is therefore a **nonseparable pair trace / matrix large sieve that couples the low-`r` DFI channels with the common-`k` Schur feature, while keeping the Route344 character–cusp packet coherent and enforcing the exact unequal-dilation one-count**.

That theorem is not presently available in the audited literature or project ancestry.

\[
\boxed{\textbf{I30 remains OPEN.}}
\]

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
