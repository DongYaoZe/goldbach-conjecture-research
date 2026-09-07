# G977 RESULT — joint Poisson analysis of the literal A0 physical coefficient

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Task: `G977 — Poisson large-sieve theorem for the A0 physical coefficient`.  
Final verdict: **SHARP NEGATIVE FOR A COEFFICIENT-ONLY POISSON/LARGE-SIEVE CLOSURE; NEW EXACT CENTRAL-DUAL REDUCTION. A0 REMAINS OPEN.**  
Goldbach status: **OPEN**.

## 1. Executive conclusion

G977 keeps the two actual Stage-A Poisson factors coherent on the exact determinant shell instead of replacing them by arbitrary bounded coefficients. This does reveal substantially more structure, but it does **not** supply the missing fixed negative logarithm by itself.

The key new fact is an exact joint Fourier representation. On one smooth physical cell, after all same-scale material cutoffs are absorbed into the actual coefficient, write

\[
B_i(h;q_i,\mathbf z_i)
 =H_i^{-1}\phi_i(h/H_i;\mathbf z_i),
\qquad
\phi_i(x;\mathbf z_i)=\widehat W_i(x)U_i(x;\mathbf z_i),
\tag{977.1}
\]

where `H_i=q_i/F_i\asymp H`, `U_i` contains only the already-present oriented/smooth Stage-A material test, and `\mathbf z_i` denotes compact normalized outer parameters. For the G917 determinant

\[
h_2q_1-h_1q_2=ec\,n,
\qquad q_i=r_ip_i\asymp Q_0,
\tag{977.2}
\]

real Fourier inversion of the delta shell and Poisson summation in the two material variables give, before the primitive `(a_1,a_2)=1` restoration,

\[
\boxed{
\sum_{h_1,h_2}
B_1(h_1;q_1)\overline{B_2(h_2;q_2)}
\delta(h_2q_1-h_1q_2-ec n)
=
\int_{\mathbb R}
S_1(-tq_2;q_1)
\overline{S_2(-tq_1;q_2)}
e(-tec n)\,dt,
}
\tag{977.3}
\]

with the exact one-copy transformed coefficient

\[
\boxed{
S_i(\theta;q_i)
:=\sum_h B_i(h;q_i)e(h\theta)
=
\sum_{m\in\mathbb Z}
\widehat\phi_i\bigl(H_i(m-\theta);\mathbf z_i\bigr).
}
\tag{977.4}
\]

The critical identity from G722/G917 is

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad
H=P/Q_0=N^{\beta-1/2},\qquad HQ_0=P\asymp n.
\tag{977.5}
\]

Now restrict the dual variable to the unavoidable central window

\[
|t|\le \frac1{3Q_0}.
\tag{977.6}
\]

Since `|tq_i|<=1/3+o(1)`, every `m\ne0` term in (977.4) is at distance `\gg H` and is rapidly negligible. Put `u=Pt` and

\[
\lambda_1=\frac{H_1q_2}{P},\qquad
\lambda_2=\frac{H_2q_1}{P},\qquad
\nu=\frac nP;
\]

all three lie in fixed compact positive ranges on the maintained strict cell. The central dual packet is therefore

\[
\boxed{
\mathcal K_{\rm cent}
=
\frac1P\int_{|u|\le H/3+o(H)}
\widehat\phi_1(\lambda_1u;\mathbf z_1)
\overline{\widehat\phi_2(\lambda_2u;\mathbf z_2)}
e(-ec\nu u)\,du
+O_A(P^{-1}H^{-A}).
}
\tag{977.7}
\]

By Schwartz decay the integral can be extended to `\mathbb R`, at arbitrary power cost:

\[
\boxed{
\mathcal K_{\rm cent}
=
\frac1P\,
\mathcal J_{e,c}(\lambda_1,\lambda_2,\nu;\mathbf z_1,\mathbf z_2)
+O_A(P^{-1}H^{-A}),
}
\tag{977.8}
\]

where

\[
\mathcal J_{e,c}
:=
\int_{\mathbb R}
\widehat\phi_1(\lambda_1u;\mathbf z_1)
\overline{\widehat\phi_2(\lambda_2u;\mathbf z_2)}
e(-ec\nu u)\,du.
\tag{977.9}
\]

This is a **fixed Archimedean cross-correlation**, not a long oscillatory sum. The quotient `c`, the hard prime `n`, and both conductor ratios enter only through normalized `O(1)` parameters. There is no large `N` frequency in (977.9), and there is no Fourier identity forcing it to vanish. At `u=0` its integrand contains

\[
\widehat\phi_1(0)\overline{\widehat\phi_2(0)}
=
\left(\int \widehat W_1(x)U_1(x)\,dx\right)
\overline{
\left(\int \widehat W_2(x)U_2(x)\,dx\right)},
\tag{977.10}
\]

exactly the one-sided resonant Archimedean functionals isolated by frozen G864. Those functionals are generally nonzero.

Thus the actual Fourier-transform nature of `c_h` does something very precise: **it turns the central determinant-dual frequency into the explicit resonant Archimedean kernel (977.9)**. It does not kill that kernel.

A second exact calculation gives the positive energy scale

\[
\boxed{
\int_0^1|S_i(\theta;q_i)|^2\,d\theta
=
\sum_h|B_i(h;q_i)|^2
=
H_i^{-1}\int_{\mathbb R}|\phi_i(x;\mathbf z_i)|^2\,dx
+O_A(H_i^{-A}).
}
\tag{977.11}
\]

Therefore a positive Poisson/large-sieve treatment sees exactly the already-existing `H^{-1}` material energy. It does not contain a hidden additional logarithm. This is the Fourier-side form of G722's conductor self-duality `HQ_0=P` and G924's warning that reverse-Poisson sparsity cannot be charged twice.

The exact primitive projector does not repair this by a free sign. Frozen G819 gives

\[
1_{(a_1,a_2)=1}
=\sum_{d\mid a_1,\ d\mid a_2}\mu(d),
\tag{977.12}
\]

and its two-sided normalized positive restoration has mass `\ll\sum d^{-2}`. Hence a positive norm/large sieve after restoring the projector merely sums a convergent `d^{-2}` family. If one instead hopes for cancellation among the `\mu(d)` layers, the bounded `c` layers, one-count states, residual primes, and hard prime `n`, then one is no longer using a coefficient-only large sieve: one is proving exactly the new arithmetic covariance theorem that A0 requires.

Accordingly:

> **G977 does not prove G917.A0.** It proves an exact coherent Poisson reduction and identifies the first unavoidable principal packet. Any method that opens the determinant, applies Poisson, and then takes a positive `L^2`/large-sieve norm before using the physical arithmetic correlations cannot by itself yield the required `L^{-\delta}`. The missing cancellation has migrated into the central/resonant arithmetic covariance, not disappeared.

The sharp successor is therefore a **centered principal-dual arithmetic covariance theorem**: retain the finite `varkappa_E(c)` aggregate, primitive-gcd signs, one-count semiprime support, residual/hard-prime families, and the explicit kernel (977.9), and prove their fixed-target aggregate is `\ll Q_0P L^{-4-\delta}` before any positive norm destroys those correlations. A merely coefficient-uniform large sieve for the noncentral dual frequencies is insufficient.

A0 remains OPEN. U1 remains OPEN. Binary Goldbach remains OPEN.

---

## 2. Dependency/status gate

G977 positively uses only frozen/read-only project results and elementary Fourier analysis.

Verified project inputs:

- **G703** — same-order constant material-residue projection survives after nonconstant local modes are removed;
- **G706** — exact determinant/reciprocal-phase chronology and `c\leftrightarrow-c` Hermitian symmetry;
- **G722** — exact projective collision identity and conductor-critical self-duality `HQ_0=P`;
- **G819** — continuous determinant-shell representation and absolutely summable primitive-gcd restoration;
- **G820** — the correct residual interface is the finite aggregate `\sum_c(\mathfrak A_E(c)-1)X_c`;
- **G864** — actual physical Poisson coefficient and surviving one-sided resonant Archimedean functional;
- **G917** — literal theorem-facing A0 formula (917.5)--(917.8);
- **G924** — reverse Poisson merely transports the same normalization and does not itself generate an `H` gain.

At G977's dependency gate, G974, G975, and G976 had no `RESULT.md`; they are not used even provisionally.

No new external analytic theorem is used positively in G977. Equations (977.3)--(977.11) are ordinary Fourier inversion, Poisson summation, orthogonality, and Riemann/Poisson evaluation of smooth sampled energy. Hence no new literature status claim is needed for the promoted statements. Background no-go comparisons with Bettin--Chandee/DFI/Fouvry--Shparlinski are inherited only from frozen G722 and are not fresh positive premises here.

---

## 3. Literal A0 coordinates retained

G917 fixes

\[
h_i=ea_i,\qquad (a_1,a_2)=1,\qquad k=ec,
\]

and the exact determinant shell

\[
a_2r_1p_1-a_1r_2p_2=cn.
\tag{977.13}
\]

Writing `q_i=r_ip_i` gives (977.2). The actual Poisson coefficient is

\[
\mathcal C_i(h;q_i)
=\frac{F_i}{q_i}\widehat W_i(hF_i/q_i)
=H_i^{-1}\widehat W_i(h/H_i).
\tag{977.14}
\]

The surviving reciprocal phase is

\[
e\!\left(-\frac{Nec}{q_1q_2}\right),
\tag{977.15}
\]

which varies only on compact normalized scale over a strict dyadic cell. It remains outside the material Fourier transform below. There is no residual Möbius/root-number sign available to be spent: G917's chronology has already exhausted those signs.

The Stage-A shell measure also contains exact one-count, local conditioning, gcd descendants, prime restrictions, and original smooth cutoffs. G977 never replaces these by an arbitrary measure. For the local Fourier calculation they are held as outer parameters `\mathbf z`; after the calculation the exact physical measure is restored.

---

## 4. Why the correct material object is `phi=hat W * U`, not bare `hat W`

A bare full-lattice identity

\[
\sum_h\widehat W(h/H)=0
\]

exists when the physical `f`-profile is supported away from zero. Frozen G864 already proves that this is not the A0 cancellation: Stage A uses oriented/fixed-sign material cells and multiplies the coefficient by a smooth test varying on the same `h/H` scale.

Therefore on a fixed physical smooth cell the theorem-facing material factor is of the form

\[
B(h;q,\mathbf z)
=H_q^{-1}\widehat W(h/H_q)U(h/H_q;\mathbf z),
\tag{977.16}
\]

with `U` compact/smooth after the usual cell partition. Define

\[
\phi(x;\mathbf z)=\widehat W(x)U(x;\mathbf z).
\]

All normalized derivatives are bounded by fixed powers of `L` (and usually uniformly by constants after the fixed cell is selected). The function `\phi` is smooth and rapidly decreasing/compactly localized, so `\widehat\phi` is rapidly decreasing uniformly in the compact outer state.

Crucially,

\[
\widehat\phi(0)
=\int\widehat W(x)U(x)\,dx
\tag{977.17}
\]

is exactly the nonzero-in-general G864 resonant functional. Thus multiplying by the physical Stage-A test destroys the bare Poisson zero mean at the precise place relevant to A0.

---

## 5. Exact coherent delta-Fourier identity

First suppress only the primitive projector `(a_1,a_2)=1`; it is restored in Section 9. Since `e` is bounded and `h_i=ea_i`, the shell can be written as

\[
h_2q_1-h_1q_2-ec n=0.
\]

Use the standard real Fourier representation of the Dirac delta,

\[
\delta(y)=\int_{\mathbb R}e(ty)\,dt
\tag{977.18}
\]

in the distributional/smooth-test sense. For fixed outer state, the material pair is

\[
\mathcal K
:=
\sum_{h_1,h_2}
B_1(h_1;q_1)\overline{B_2(h_2;q_2)}
\delta(h_2q_1-h_1q_2-ec n).
\tag{977.19}
\]

Inserting (977.18), summing `h_1,h_2` separately, and keeping conjugation gives exactly

\[
\mathcal K
=
\int_{\mathbb R}
S_1(-tq_2;q_1)
\overline{S_2(-tq_1;q_2)}
e(-tec n)\,dt,
\tag{977.20}
\]

where

\[
S_i(\theta;q_i)
=\sum_hH_i^{-1}\phi_i(h/H_i)e(h\theta).
\tag{977.21}
\]

Poisson summation for the scaled function `H_i^{-1}\phi_i(x/H_i)e(\theta x)` yields exactly

\[
S_i(\theta;q_i)
=\sum_{m\in\mathbb Z}
\widehat\phi_i(H_i(m-\theta)).
\tag{977.22}
\]

This is the desired **joint Poisson representation with the conjugate pair still coherent**. It has not taken Cauchy, absolute values, or an arbitrary coefficient envelope.

The reciprocal factor (977.15), all one-count/local projectors, and the finite `varkappa_E(c)` coefficient multiply (977.20) as outer physical data and remain available to a future signed theorem.

---

## 6. Central-dual resonance at the critical conductor

Take the central dual interval (977.6). For `q_i\asymp Q_0`,

\[
|tq_i|\le 1/3+o(1).
\]

For `m\ne0`,

\[
|H_i(m+tq_j)|\gg H,
\]

so rapid decay in (977.22) gives, for every fixed `A`,

\[
S_1(-tq_2;q_1)
=
\widehat\phi_1(H_1tq_2)+O_A(H^{-A}),
\tag{977.23}
\]

\[
\overline{S_2(-tq_1;q_2)}
=
\overline{\widehat\phi_2(H_2tq_1)}+O_A(H^{-A}).
\tag{977.24}
\]

Use `P=HQ_0` and `u=Pt`. Then

\[
H_1tq_2=\lambda_1u,
\qquad
H_2tq_1=\lambda_2u,
\qquad
tec n=\frac{ec n}{P}u=ec\nu u.
\]

This gives (977.7). The `u`-interval has length `\asymp H`; because the integrand is Schwartz, extending it to all `u\in\mathbb R` costs `O_A(P^{-1}H^{-A})` after increasing `A`. Thus (977.8)--(977.9) follow.

### What is decisive about (977.9)

All arguments of `\mathcal J` are normalized compact variables:

- `\lambda_i\asymp1`;
- `\nu=n/P\asymp1`;
- `e,c=O(1)`;
- `\mathbf z_i` lie in fixed compact cell spaces.

Hence the Fourier phase inside `\mathcal J` has bounded frequency. There is no factor such as `N^\eta`, `H`, or `Q_0` left to exploit. The actual Poisson pair has become an Archimedean kernel.

This does **not** prove that every actual `\mathcal J` is nonzero. Special smooth cells can have accidental cancellation. What it proves is the stronger guardrail needed here: **Fourier-transform structure alone supplies no structural zero or negative logarithm for this packet.** Any cancellation of the complete central contribution must use its correlation with the outer arithmetic state or cancellation among the actual physical smooth/c/gcd layers.

That is precisely the A0 problem in a sharper coordinate.

---

## 7. Positive large-sieve energy contains no spare logarithm

For one copy, orthogonality in `\theta` gives exactly

\[
\int_0^1|S_i(\theta;q_i)|^2d\theta
=\sum_h|B_i(h;q_i)|^2.
\tag{977.25}
\]

Since

\[
B_i(h;q_i)=H_i^{-1}\phi_i(h/H_i),
\]

smooth Riemann/Poisson summation gives

\[
\sum_h|B_i(h;q_i)|^2
=H_i^{-1}\int|\phi_i(x)|^2dx+O_A(H_i^{-A}).
\tag{977.26}
\]

Thus the positive Fourier energy is `\asymp H^{-1}` up to the existing cell normalization. This is not a new gain: each literal Poisson coefficient already carried the `H^{-1}` normalization.

Consequently, a route which

1. inserts (977.20),
2. takes Cauchy/absolute values in `t` or in the transformed coefficient family,
3. invokes a coefficient-uniform additive large sieve/Parseval bound,

can at best exploit the energy (977.26). It has discarded the exact correlations among `c`, `e`, the semiprime states, hard prime, one-count, and primitive projector before proving anything about the central kernel.

This is exactly consistent with frozen G722: at `HQ_0=P`, completion exchanges `H` and `Q_0`; there is no extra long dual family. Equation (977.26) now shows that this remains true after replacing the hostile arbitrary `c_h` envelope by the actual physical Fourier coefficient.

So G722's obstruction was not an artifact of allowing arbitrary material coefficients. The actual coefficient sharpens the description of the obstruction but does not remove the conductor-critical positive barrier.

---

## 8. The reciprocal phase also stays slow in the central packet

G917's surviving physical reciprocal phase is

\[
e\!\left(-\frac{Nec}{q_1q_2}\right).
\tag{977.27}
\]

Since `q_1q_2\asymp Q_0^2=N`, this is a bounded-frequency function of the normalized dyadic coordinates. It may be retained exactly or transferred by bounded-variation/partial summation, but it cannot supply a fixed logarithm.

The Fourier-delta phase inside (977.9) is likewise

\[
e(-ec(n/P)u),
\]

with `n/P\asymp1`. The two phases are different pieces of the exact chronology, but neither has an `N`-growing frequency after the central scaling. There is therefore no hidden Kloosterman oscillation resurrected by joint Poisson.

---

## 9. Primitive gcd restoration: why positivity is the firewall

The actual G917 shell requires `(a_1,a_2)=1`. Frozen G819 keeps it exactly through

\[
1_{(a_1,a_2)=1}
=\sum_{d\mid a_1,\ d\mid a_2}\mu(d).
\tag{977.28}
\]

On the `d`-divisible material layer, each normalized material side loses `\asymp d^{-1}` positive mass, so the two-sided restoration is absolutely bounded by

\[
\sum_{d\ge1}d^{-2}<\infty.
\tag{977.29}
\]

The same Poisson calculation can be performed on every fixed `d` layer, with the effective material mesh rescaled by `d`. For low/moderate `d` it again has a central Archimedean packet; large `d` is absolutely summable by G819/G864.

There are therefore two logically distinct choices:

- **positive restoration:** replace the `\mu(d)` layers by their absolute `d^{-2}` envelope. This is source-legal but destroys any possible inter-`d` cancellation and leaves the central packet untouched;
- **signed restoration:** keep `\mu(d)` coherent with `c,e,n,r_i,p_i` and the one-count. This may conceivably cancel, but proving that cancellation is a new arithmetic covariance theorem. It cannot be attributed to a generic large sieve after positivity.

G977 does not claim a cancellation in the Möbius projector sign. It records exactly where that sign would have to remain if a successor theorem wishes to use it.

---

## 10. Constant `c` aggregation does not provide a universal Fourier zero

The actual A0 aggregate is

\[
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}\varkappa_E(c)\mathcal X_{e,c}(N),
\qquad
\varkappa_E(c)=\mathfrak A_E(c)-1.
\tag{977.30}
\]

The family `\mathcal K_N` has `O(1)` layers. The Hermitian involution gives

\[
\mathcal X_{e,-c}=\overline{\mathcal X_{e,c}},
\qquad
\varkappa_E(-c)=\varkappa_E(c)\in\mathbb R,
\tag{977.31}
\]

so the two orientations combine as twice a real part, not as an antisymmetric zero.

In the flat parity-included calibration,

\[
\mathfrak A_{\rm flat}(c)
=\frac{\pi^2}{4}\prod_{\ell\mid c,\ \ell>2}(1+1/\ell),
\tag{977.32}
\]

and hence `\varkappa_{flat}(c)>0`. This alone rules out any **universal** assertion that the finite `c`-aggregation has a forced zero coming just from the Fourier form of the material coefficient. In conditioned cells the exact `\varkappa_E(c)` must of course be retained with its correct local normalization; G977 does not infer positivity there unless supplied by that normalization.

Possible cancellation across the actual finite `c` family remains legitimate. But once again it is an arithmetic/physical covariance statement, not a Poisson identity.

---

## 11. What joint Poisson has actually achieved

The task asked whether the physical Fourier nature of the A0 material coefficient can be exploited jointly. The answer is **yes structurally, no yet quantitatively**.

The exact gain in understanding is:

1. the arbitrary-coefficient slot is eliminated;
2. the exact determinant shell can be Fourier-opened without separating the two copies;
3. each material factor Poisson-transforms to (977.4);
4. the central determinant-dual packet is explicitly (977.8)--(977.9);
5. the positive energy is explicitly (977.11), showing no hidden normalization;
6. the primitive/c/gcd arithmetic correlations are clearly separated from the purely Archimedean material operator.

This identifies the **first unavoidable resonant packet** before any positive large sieve. It is the joint version of G864's one-sided resonant functional.

What G977 does **not** prove is that every noncentral dual packet is already negligible. Away from `t=0`, (977.4) has other lattice resonances corresponding to the reverse-Poisson physical geometry; blindly estimating them would risk reproducing the G924 no-free-lunch return to the earlier fixed-target convolution. Thus G977 does not claim an off-central theorem that has not been proved.

---

## 12. Sharp obstruction to the requested theorem

A “Poisson large-sieve theorem” can mean two different things.

### 12.1 Coherent/signed theorem

A theorem which keeps (977.20) intact and uses the outer arithmetic state before positivity could in principle prove A0. G977 has not disproved such a theorem. Indeed that is now the recommended target.

### 12.2 Coefficient-only positive theorem

A theorem whose only special input is that the material sequences are actual Fourier transforms, followed by positive `L^2`, Parseval, or a coefficient-uniform large sieve, **cannot obtain the required fixed logarithm from that feature alone**:

- the central packet (977.8) is a fixed Archimedean cross-correlation with no forced zero;
- the positive energy (977.11) is exactly the already-paid `H^{-1}` Poisson normalization;
- the slow reciprocal phase contributes no new frequency;
- positive primitive restoration loses the only remaining `\mu(d)` signs;
- finite `c` Hermitian aggregation gives real parts, not antisymmetry.

This is the sharp G977 negative result. It is not a proof that A0 is large; it is a proof that **the advertised Fourier-transform structure does not, by itself, furnish the missing saving through a positive large-sieve architecture**.

---

## 13. Minimal successor theorem

G977 suggests separating the future theorem into its exact principal/resonant arithmetic content rather than asking for another generic large sieve.

Define the central Archimedean kernel for every physical cell and retained signed primitive layer by the analogue of (977.9), including the exact rescalings caused by that layer. Restore the finite local/gcd/one-count state and the slow physical phase, and then aggregate with `\varkappa_E(c)` **before positivity**.

A necessary central theorem is:

> **G977.CENT — fixed-target principal-dual A0 covariance.** There exists `\delta>0` such that the complete physical aggregate of the central dual kernels (977.9), with the exact signed primitive-gcd restoration, one-count semiprime support, residual/hard-prime families, finite `(e,c)` family, local conditioned projectors, reciprocal factor (977.27), and `\varkappa_E(c)` weights, is
> \[
> \ll Q_0P(\log N)^{-4-\delta}
> \]
> uniformly on every maintained compact strict U1 equality cell.

This theorem is **necessary for any architecture that separates the central dual packet by a positive off-central norm**. It is not claimed sufficient by itself unless the noncentral dual packets are also controlled.

A clean sufficient successor is therefore:

> **G977.PLS — centered physical Poisson large sieve.** Decompose the exact coherent representation (977.20) into the explicit central Archimedean packet plus its complement. Prove G977.CENT for the signed central aggregate, and prove the complementary aggregate with a fixed logarithmic saving while retaining enough physical arithmetic structure to avoid the G722/924 coefficient-blind barrier. The two bounds together imply G917.A0.

The conceptual advance is that the new theorem no longer needs to discover what the principal material mode is: G977 has computed it explicitly. The theorem must cancel that mode arithmetically.

---

## 14. Relation to G924 pre-Cauchy route

G924 showed that reversing Poisson before Stage-A/Stage-B splitting returns to

\[
qb+nf=N
\]

and that a half-material `H^{-1/2}` pre-Cauchy theorem would bypass A0 and the post-`4/7` wall simultaneously.

G977 is compatible with that conclusion. The noncentral resonances of (977.4) are the dual manifestation of the same reverse-Poisson physical geometry. The central packet is what remains when that geometry is projected onto the Stage-A resonant/principal mode.

Hence there are now two sharply stated strategic options:

1. **stay at Stage A:** prove G977.PLS, whose genuinely new part is the central arithmetic covariance G977.CENT;
2. **move earlier:** prove G924's coefficient-specific pre-Cauchy `H^{-1/2}` theorem and bypass the creation of A0 entirely.

G977 gives no evidence that the Stage-A route is easier. It only removes the false hope that the actual Fourier coefficient plus a standard positive large sieve automatically closes it.

---

## 15. Claim ledger

| Claim | G977 status |
|---|---|
| literal A0 formula / exact physical Poisson coefficient | frozen G917/G864 input |
| determinant `h_2q_1-h_1q_2=ecn` | frozen exact geometry |
| critical identity `HQ_0=P\asymp n` | frozen G722/G917 input |
| coherent real-delta Fourier opening (977.3) | **NEW proved exact** |
| one-copy joint Poisson transform (977.4) | **NEW proved exact** |
| central dual asymptotic (977.8)--(977.9) | **NEW proved lemma** |
| central kernel has an `N`-growing oscillatory frequency | **NO** |
| central kernel is structurally forced to vanish | **NO; no such identity** |
| positive Fourier energy (977.11) | **NEW proved exact/asymptotic identity** |
| actual Fourier coefficient gives a second `H^{-1}` gain | **NO; would double-count normalization** |
| primitive projector can be positively restored at bounded mass | frozen G819 |
| positive restoration may reuse `mu(d)` cancellation | **NO** |
| finite `c` pair cancels by `c\leftrightarrow-c` | **NO; gives twice a real part** |
| coefficient-only positive Poisson/large-sieve closes A0 | **REFUTED AS AN INFERENCE FROM FOURIER STRUCTURE ALONE** |
| a fully coherent arithmetic Poisson-large-sieve theorem might close A0 | **OPEN** |
| G977.CENT / G977.PLS | **OPEN successor theorem targets** |
| Stage-A A0 | **OPEN** |
| U1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 16. Diagnostics and reproducibility

`outputs/G977/check_g977.py` is diagnostic only. It checks:

- the scale identities `HQ_0=P` and `F/Q_0=1/H` on exact rational exponent samples;
- the transformed sampling/Poisson formula on a Gaussian test profile to high numerical precision;
- the central scaling `H q/P\asymp1` and the fact that the `t`-window `1/(3Q_0)` becomes a normalized `u`-window of length `H/3`;
- the positive energy law `sum |B_h|^2\sim H^{-1}||phi||_2^2` numerically.

These finite/numerical checks do not prove the infinite theorem. Equations (977.3)--(977.11) have the analytic derivations given above.

No target averaging, no Lean/lake, no push, and no use of unfinished G974--G976 occurred.

---

## Final conclusion

The actual A0 coefficient is indeed much more rigid than an arbitrary bounded sequence. Keeping both copies coherent and opening the determinant shell gives the exact Poisson representation

\[
\int_{\mathbb R}
S_1(-tq_2)\overline{S_2(-tq_1)}e(-tec n)dt.
\]

But at the conductor-critical identity `HQ_0=P`, the unavoidable central dual region collapses to

\[
\frac1P\times
\text{a fixed Archimedean cross-correlation},
\]

with no forced zero and no growing frequency. Meanwhile the positive `L^2` energy is exactly the already-paid `H^{-1}` Poisson normalization. Thus the actual Fourier transform **localizes the missing A0 channel; it does not automatically cancel it**.

The next theorem must exploit the signed arithmetic correlation of this explicit central kernel with the semiprime one-count, hard prime, primitive-gcd layers, and finite local `c` aggregate before positivity, or else move earlier to G924's pre-Cauchy theorem.

\[
\boxed{\textbf{G977: exact Poisson reduction proved; positive large-sieve free gain refuted; A0 OPEN; Goldbach OPEN.}}
\]
