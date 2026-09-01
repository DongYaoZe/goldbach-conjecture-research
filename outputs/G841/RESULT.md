# G841 RESULT — M1 bounded Ramanujan affine-Möbius BDH power theorem

Date: 2026-09-01  
Durable child: `goldbach-g841-260901`  
Logical session: `s_7827224e06f182eb4ef960cf`

## Verdict

**SHARPER OBSTRUCTION / MERTENS-CHANNEL REDUCTION. NO SOURCE-LEGAL FIXED-`K`-POWER BOUNDED-MODE CLOSURE.**

G841 does not prove the bounded-mode theorem requested by G786. Instead it proves a materially sharper reason that a generic standalone affine-Möbius BDH/Fourier theorem is difficult.

For every fixed squarefree Ramanujan denominator `s` (and, in the physical Gram packet, every admissible effective denominator with `(s,N_0)=1`), on every affine row

\[
q_j=q_0+aj,
\qquad (a,s)=1,
\]

the complete primitive Fourier energy contains a fixed positive proportion of the **untwisted coprime Möbius row energy**. Precisely, for arbitrary complex coefficients `x_j`,

\[
\boxed{
\sum_{h\bmod s}^{*}
\left|\sum_j x_j1_{(s,q_j)=1}e_s(-hj)\right|^2
\ge
\frac1{\varphi(s)}
\left|\sum_jx_j1_{(s,q_j)=1}\right|^2.
}
\tag{0.1}
\]

Thus the G738/G786 Gram weight for a fixed `(r_0,s)` mode contains at least

\[
\boxed{
\frac{1}{\varphi(r_0)\varphi(s)^3}
\left|\sum_jx_j1_{(s,q_j)=1}\right|^2.
}
\tag{0.2}
\]

This is not a large-sieve upper bound and does not use an external theorem. It is an exact finite Ramanujan/Fourier lower bound. In particular, excluding `s=1` does not remove the hard untwisted channel: every fixed squarefree `s>1` still contains a coprime-Mertens component.

G841 then proves a second reduction for the scalar/raw affine BDH model isolated exactly in frozen G563. Let the ambient Möbius scale be `X`, let

\[
A=X/K,
\qquad K=X^\kappa,
\qquad 0<\kappa<1/6
\]

on a compact strict M1 cell, and let `W` be a bounded dyadic weight. If a fixed-`s` raw affine Fourier/BDH theorem gave, for some fixed `delta>0`, the power estimate

\[
\mathcal E_s(X,A;W)\ll_s X^2K^{-\delta},
\tag{0.3}
\]

uniformly over the scalar/smooth row model, then the corresponding coprime smoothed Mertens sum

\[
M_{s,W}(X):=
\sum_{(n,s)=1}\mu(n)W(n/X)
\]

would satisfy

\[
\boxed{
M_{s,W}(X)
\ll_s
K+XK^{-\delta/2}(\log X)^{1/2}
=X^{1-\kappa\delta/2+o(1)}.
}
\tag{0.4}
\]

after harmlessly replacing `delta` by `min(delta,1)`.

Under the natural additional uniformity in a standard dyadic window family sufficient to reconstruct the cumulative coprime Mertens function, (0.4) gives

\[
\sum_{n\le x,(n,s)=1}\mu(n)\ll_s x^{1-\eta}
\tag{0.5}
\]

for some fixed `eta>0`. By partial summation,

\[
\sum_{(n,s)=1}\frac{\mu(n)}{n^z}
=
\frac1{\zeta(z)}
\prod_{p\mid s}(1-p^{-z})^{-1}
\tag{0.6}
\]

then extends holomorphically to `Re z>1-eta`; the finite Euler factors are nonzero there. Hence (0.5) implies a **fixed zero-free strip**

\[
\boxed{\zeta(z)\ne0\qquad(\Re z>1-\eta).}
\tag{0.7}
\]

No such unconditional fixed strip is currently available. The checked published explicit zero-free regions remain regions whose width tends to zero with height. Therefore a generic power-strength theorem of the form requested by the raw scalar G563/G786 mechanism is not a routine strengthening of known BDH: it would already encode a major advance in Möbius cancellation and zeta zero-free theory.

This is a **reduction/obstruction, not an impossibility theorem**. The exact G738/G786 physical one-point profile `Lambda_j` is special and the candidate arithmetic main itself remains conditional on a future semiprime major-arc theorem. A profile-specific identity could conceivably annihilate the Mertens channel. What G841 rules out is treating the remaining bounded modes as something that generic small-mode averaging, a generic scalar BDH theorem, or mean-subtracted variance can dispose of cheaply.

The strategically cleaner successor is therefore G786 **Gate B**: retain both physical Möbius factors and both centered semiprime structures and extract cancellation **before** the Ramanujan Gram/PSD reorganization or any positive norm separates them. A second legitimate successor is a genuinely profile-specific Gate A theorem that proves, rather than assumes, that the physical one-point profile kills the Mertens channel.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Frozen starting packet and notation

G841 uses the hash-validated G738/G757/G786 affine packet. On a primitive low-excess row,

\[
q_j=q_0+aj,
\qquad
B_j=B_0+cj,
\qquad
b_{j,k}=B_j+q_jk,
\]

with

\[
aB_0-q_0c=N_0,
\qquad
q_2b_1-q_1b_2=N_0(j_2-j_1).
\tag{1.1}
\]

For squarefree Ramanujan modulus `r>1`, put

\[
r_0=(r,N_0),
\qquad
s=r/r_0.
\]

On the full unmasked factorized row square, the exact G738 Gram contribution is

\[
\frac1{\varphi(r_0)\varphi(s)^2}
\sum_{h\bmod s}^{*}
\left|
\sum_j A_j1_{(s,q_j)=1}e_s(-hj)
\right|^2.
\tag{1.2}
\]

G757 certified (1.2) with the important guardrail that pairwise survivor masks need not preserve PSD and must be restored through their separately certified support estimates. Once `A_j` contains the physical `mu(q_j)`, the Möbius pair has already entered an absolute square and cannot be reused as a second independent cancellation mechanism.

Frozen G786 proved that all growing `s>=K^eta` and all growing `r_0>=K^eta` can be deleted with fixed `K` powers inside the arithmetic-main gate. It left exactly the bounded/very-small `(r_0,s)` collar.

The current task concerns that collar only. In a physical mode the effective denominator `s=r/r_0` is automatically coprime to `N_0`; Lemma 2.1 is stated for arbitrary squarefree `s`, and its physical application is to the admissible such denominators. No target average is introduced; `N` remains adversarial and fixed.

### Candidate-main caveat

The G738/G757 determinant-local arithmetic main

\[
\lambda_1\overline{\lambda_2}
(\mathfrak S(D;q_1q_2)-1)
\]

is a necessary/candidate local main for a future compatible two-form semiprime asymptotic. It has **not** been proved to be the true physical centered semiprime covariance. Accordingly, G841's new lower bounds are rigorous statements about the affine/Ramanujan Gram model and the exact scalar Möbius subgate, not a promotion of that candidate main to a physical asymptotic.

---

## 2. Exact bounded-mode Mertens-channel lemma

### Lemma 2.1 — primitive Fourier energy contains the untwisted coprime row

Let `s>=1` be squarefree. Let

\[
q_j=q_0+aj,
\qquad (a,s)=1,
\]

and let `x_j` be arbitrary complex coefficients on a finite row. Define

\[
F_s(h):=
\sum_jx_j1_{(s,q_j)=1}e_s(-hj),
\qquad h\bmod s,
\tag{2.1}
\]

and

\[
M_s:=\sum_jx_j1_{(s,q_j)=1}.
\tag{2.2}
\]

Then

\[
\boxed{
\sum_{h\bmod s}^{*}|F_s(h)|^2
\ge \frac{|M_s|^2}{\varphi(s)}.
}
\tag{2.3}
\]

For `s=1`, (2.3) is equality under the convention `phi(1)=1`.

#### Proof

Assume first `s>1` and let `bar a` denote the inverse of `a mod s`. Since

\[
j\equiv \bar a(q_j-q_0)\pmod s,
\]

we have

\[
F_s(h)
=e_s(h\bar a q_0)
\sum_jx_j1_{(s,q_j)=1}e_s(-h\bar a q_j).
\tag{2.4}
\]

As `h` runs through the reduced residues modulo `s`, so does

\[
t=-h\bar a\pmod s.
\]

Put

\[
T_s(t):=
\sum_jx_j1_{(s,q_j)=1}e_s(tq_j).
\tag{2.5}
\]

Thus the two primitive-frequency multisets of absolute values agree:

\[
\sum_{h\bmod s}^{*}|F_s(h)|^2
=
\sum_{t\bmod s}^{*}|T_s(t)|^2.
\tag{2.6}
\]

Now sum (2.5) over primitive `t`. The inner additive character sum is the Ramanujan sum:

\[
\sum_{t\bmod s}^{*}e_s(tq_j)=c_s(q_j).
\]

Because `s` is squarefree and the mask enforces `(s,q_j)=1`,

\[
c_s(q_j)=\mu(s).
\]

Therefore

\[
\boxed{
\sum_{t\bmod s}^{*}T_s(t)=\mu(s)M_s.
}
\tag{2.7}
\]

Cauchy-Schwarz in the `phi(s)` primitive frequencies yields

\[
|M_s|^2
\le
\varphi(s)
\sum_{t\bmod s}^{*}|T_s(t)|^2,
\]

which is (2.3). The `s=1` case is immediate. `square`

**Classification:** `proved_lemma`, source-free finite Fourier/Ramanujan algebra.

### Corollary 2.2 — lower bound inside the G738 Gram mode

Insert `x_j=A_j` into (2.3) and multiply by the exact Gram weight in (1.2). For every fixed squarefree `(r_0,s)` with `(a,s)=1`,

\[
\boxed{
\mathcal G_{r_0,s}
\ge
\frac1{\varphi(r_0)\varphi(s)^3}
\left|
\sum_j A_j1_{(s,q_j)=1}
\right|^2.
}
\tag{2.8}
\]

Hence bounded primitive frequencies cannot all be made harmless merely by summing over `h`: their average already contains the untwisted coprime row.

### Special witness `r=2`

On the primitive descent state `N_0=N` for an even target, `(q_j,N_0)=1` forces every `q_j` odd. For `r=2`,

\[
r_0=2,
\qquad s=1,
\qquad \varphi(2)=1,
\]

so the fixed mode is exactly

\[
\boxed{
\left|\sum_jA_j\right|^2.
}
\tag{2.9}
\]

G841 does not rely on this special state, because Lemma 2.1 shows that every fixed squarefree `s` with `(a,s)=1` has the same qualitative obstruction.

---

## 3. From the physical affine family to a global coprime-Mertens channel

The previous lemma is rowwise. The second step uses the outer-modulus family already isolated in the frozen G563 scalar subgate.

Rename the ambient Möbius variable scale `X` to avoid confusing it with a modulus. Frozen G563 has

\[
A=X/K,
\qquad a\asymp A,
\qquad q\asymp X,
\tag{3.1}
\]

and on the primitive face `(a,N)=1`, the map from the outer residue parameter to `q_0 mod a` permutes the reduced residue classes. Its scalar variance is

\[
V_\mu(X,A)
=
\sum_{a\asymp A}
\sum_{u\bmod a}^{*}
\left|
\sum_{n\asymp X\atop n\equiv u\,(a)}
\mu(n)W(n/X)
\right|^2.
\tag{3.2}
\]

The G563 fixed-power scalar target is

\[
V_\mu(X,A)\ll X^2K^{-\delta}N^{o(1)}.
\tag{3.3}
\]

For fixed squarefree `s`, define the corresponding raw primitive Fourier energy on the `(a,s)=1` face by

\[
\mathcal E_s(X,A;W):=
\sum_{\substack{a\asymp A\\(a,s)=1}}
\sum_{u\bmod a}^{*}
\sum_{h\bmod s}^{*}
\left|
\sum_{\substack{n\asymp X\\n\equiv u\,(a)}}
\mu(n)1_{(s,n)=1}W(n/X)
 e_s\!\left(-h\frac{n-u}{a}\right)
\right|^2.
\tag{3.3a}
\]

Here `(n-u)/a` is the affine row index `j`. For bounded `(r_0,s)`, the fixed Gram coefficient `1/[phi(r_0)phi(s)^2]` is only a constant, and the repeated physical `k` family restores exactly as in G563's scalar reduction. G841 now gives a direct lower bound for (3.2) and (3.3a).

### 3.1 Prime slopes

Restrict `a` to primes

\[
p\in[A,2A]
\]

with `p\nmid Ns`. The primes dividing the fixed `s` are finite. The number of primes `p\asymp A` dividing the fixed target `N` is at most

\[
\frac{\log N}{\log A}=O_{\rm cell}(1),
\]

because `A` is a fixed positive power on a strict cell.

For the remaining primes, Dusart's explicit primary-source bounds

\[
\pi(x)\ge\frac{x}{\log x-1}
\quad(x\ge5393),
\qquad
\pi(x)\le\frac{x}{\log x-1.1}
\quad(x\ge60184)
\tag{3.4}
\]

imply, for sufficiently large `A`,

\[
\#\{p\in[A,2A]:p\nmid Ns\}
\gg \frac{A}{\log A}.
\tag{3.5}
\]

This elementary prime-count consequence is the only external theorem used positively in G841's new analytic lower bound.

### 3.2 Fixed additive twist selected from the primitive `h` family

Fix `t mod s` with `(t,s)=1`. For a prime slope `p\nmid s`, choose

\[
h_p\equiv-tp\pmod s.
\tag{3.6}
\]

Then `h_p` is primitive modulo `s`. On a row `n=u+pj`,

\[
e_s(-h_pj)
=e_s(-h_pp^{-1}(n-u))
=
\xi_{p,u}\,e_s(tn),
\tag{3.7}
\]

where `|xi_{p,u}|=1`. Thus one legal primitive `h` in the fixed-`s` Gram family reproduces, up to a constant phase, the global additive twist `e_s(tn)`.

Define

\[
T_{s,t}(X):=
\sum_{(n,s)=1}\mu(n)e_s(tn)W(n/X).
\tag{3.8}
\]

For each prime `p`, summing the corresponding row sums over reduced `u mod p` gives the same twisted sum with multiples of `p` removed. Since `W` is bounded and supported on a fixed dyadic range, the number of `p`-multiples in its support is

\[
O(X/p)=O(K),
\]

and hence

\[
\left|
\sum_{u\bmod p}^{*}S_{p,u,t}
\right|
\ge
|T_{s,t}(X)|-C_WK.
\tag{3.9}
\]

Cauchy-Schwarz over the `p-1` reduced residue classes gives

\[
\sum_{u\bmod p}^{*}|S_{p,u,t}|^2
\ge
\frac{(|T_{s,t}(X)|-C_WK)_+^2}{p-1}.
\tag{3.10}
\]

Summing (3.10) over the prime family (3.5), and remembering that the complete primitive `h` energy contains the selected `h_p`, yields

\[
\boxed{
\mathcal E_s(X,A;W)
\gg_s
\frac{(|T_{s,t}(X)|-C_WK)_+^2}{\log A}.
}
\tag{3.11}
\]

### 3.3 Recover the untwisted coprime Mertens sum

Put

\[
M_{s,W}(X):=
\sum_{(n,s)=1}\mu(n)W(n/X).
\tag{3.12}
\]

Exactly as in (2.7),

\[
\sum_{t\bmod s}^{*}T_{s,t}(X)
=
\mu(s)M_{s,W}(X).
\tag{3.13}
\]

Consequently some primitive `t` satisfies

\[
|T_{s,t}(X)|\ge \frac{|M_{s,W}(X)|}{\varphi(s)}.
\tag{3.14}
\]

Combining (3.11)--(3.14),

\[
\boxed{
\mathcal E_s(X,A;W)
\gg_s
\frac{(|M_{s,W}(X)|-C_{s,W}K)_+^2}{\log A}.
}
\tag{3.15}
\]

**Classification:** `proved_lemma / reduction`. The only imported ingredient is the explicit dyadic supply of prime slopes from Dusart; all Fourier, Cauchy, and fixed-target divisor-count steps are internal.

---

## 4. Power affine BDH implies power smoothed Mertens

Assume a theorem strong enough for the raw bounded-mode scalar mechanism gives

\[
\mathcal E_s(X,A;W)\ll_s X^2K^{-\delta}
\tag{4.1}
\]

for some fixed `delta>0`. By weakening `delta` if necessary, assume `0<delta<=1`. From (3.15),

\[
|M_{s,W}(X)|
\ll_s
K+XK^{-\delta/2}(\log A)^{1/2}.
\tag{4.2}
\]

On the strict M1 top geometry frozen in G786/G563,

\[
K=X^{\kappa+o(1)},
\qquad 0<\kappa<1/6
\tag{4.3}
\]

with fixed positive margin on a compact cell. Since `delta<=1`, the `K` term in (4.2) is smaller than the second term by a fixed power. Therefore

\[
\boxed{
M_{s,W}(X)
\ll_s
X^{1-\kappa\delta/2+o(1)}.
}
\tag{4.4}
\]

Thus any generic bounded-mode power theorem already proves a fixed-power cancellation statement for Möbius in a dyadic window.

### Relation to frozen G563

For `s=1`, `mathcal E_1` is exactly the raw scalar progression variance type isolated in G563, up to the harmless smooth/dyadic normalization. G563's target

\[
V_\mu(X,A)\ll X^2K^{-\delta_0}
\]

therefore implies (4.4) with `s=1`.

For fixed `s>1`, (3.15) shows that introducing the primitive Ramanujan Fourier family does **not** eliminate the obstruction; it merely replaces the ordinary Mertens sum by the coprime Mertens sum.

---

## 5. Natural dyadic uniformity would force a fixed zeta zero-free strip

Equation (4.4) is already a strong unconditional consequence for one physical smooth weight. A stronger implication follows if the proposed affine-BDH theorem is uniform over a standard finite family of dyadic cutoffs/partition weights sufficient to reconstruct cumulative partial sums. This is the natural form of a theorem advertised as uniform through the physical smooth localizers.

Under that additional window-uniformity, dyadic reconstruction gives for some fixed `eta>0`

\[
M_s(x):=
\sum_{n\le x,(n,s)=1}\mu(n)
\ll_s x^{1-\eta}.
\tag{5.1}
\]

For `Re z>1`, Euler products give

\[
\sum_{(n,s)=1}\frac{\mu(n)}{n^z}
=
\prod_{p\nmid s}(1-p^{-z})
=
\frac1{\zeta(z)}
\prod_{p\mid s}(1-p^{-z})^{-1}.
\tag{5.2}
\]

Partial summation using (5.1) makes the Dirichlet series on the left holomorphic for

\[
\Re z>1-\eta.
\]

For `Re z>0`, every finite factor `1-p^{-z}` is nonzero. Hence `1/zeta(z)` is holomorphic in `Re z>1-eta`, which proves

\[
\boxed{
\zeta(z)\ne0\quad(\Re z>1-\eta).
}
\tag{5.3}
\]

**Classification:** `proved implication`, conditional only on the explicitly stated dyadic/window uniformity needed to pass from (4.4) to cumulative (5.1). No assertion is made that a bound for a single isolated smooth weight alone automatically yields (5.1).

### Current theorem landscape

A direct publisher-source check of Mossinghoff--Trudgian--Yang, *Explicit zero-free regions for the Riemann zeta-function*, Research in Number Theory 10 (2024), Article 11, gives for example

\[
\sigma\ge
1-\frac1{55.241(\log|t|)^{2/3}(\log\log|t|)^{1/3}}
\tag{5.4}
\]

for `|t|>=3`, together with the classical explicit region

\[
\sigma\ge 1-\frac1{5.558691\log|t|}
\tag{5.5}
\]

for `|t|>=2`. These widths tend to zero as `|t|` grows. A current-source search through 2026-09-01 found later papers on consequences, equivalent criteria, and other L-functions, but no verified published unconditional fixed strip `Re z>1-eta` for zeta.

This literature comparison is not used to prove any G841 lemma. It classifies the strength of the hypothetical consequence (5.3).

---

## 6. Why mean-subtracted BDH does not erase the original fixed mode

A standard BDH theorem is often stated after subtracting a progression mean. That does not by itself close the G786 raw Gram gate.

Suppose one writes a row sum schematically as

\[
S_{a,u}=\bigl(S_{a,u}-m_{a,u}\bigr)+m_{a,u}.
\tag{6.1}
\]

A variance theorem may bound the first term strongly. But the G738/G786 Gram mode is an actual positive energy of the **raw physical row**, not a free centered random variable. The principal/mean contribution must therefore be put back and bounded separately.

For fixed `s`, Lemma 2.1 and (3.15) identify exactly what survives in that principal channel: an untwisted coprime-Mertens sum. Removing it from the variance does not prove it small; it only relocates the hard term.

Likewise, after the PSD reorganization one cannot appeal again to the original `mu(q_1)mu(q_2)` signs to cancel the principal channel, because those signs are already inside the absolute square.

Thus the possible exits are structural, not cosmetic:

- prove special cancellation in the **physical one-point profile** before the raw energy is formed;
- or keep the semiprime-centered remainder coupled to the arithmetic main and cancel them jointly before PSD/positive norms.

---

## 7. Scope of the obstruction: what G841 does and does not rule out

### 7.1 What is ruled out as a cheap mechanism

G841 gives a rigorous obstruction to each of the following claims.

1. **“Averaging the finitely many primitive `h` automatically kills a fixed mode.”** False by (2.3).
2. **“Avoiding `s=1` avoids the untwisted Möbius problem.”** False by (2.7)--(2.8) and (3.13)--(3.15).
3. **“A generic scalar affine-Möbius BDH theorem with any fixed `K` power should follow from standard BDH technology.”** Such a theorem would already imply (4.4), and under natural window-uniformity the fixed zero-free strip (5.3).
4. **“Subtract the progression mean and use a variance theorem.”** The removed mean is precisely a hard Mertens channel which must be restored.
5. **“Use the physical Möbius signs once more after the Gram step.”** Forbidden both algebraically and by the project chronology: the signs are already inside the positive square.

### 7.2 What remains logically possible

G841 does **not** prove that the exact G786 Gate A is impossible. The exact amplitude

\[
A_j=\mu(q_j)\Lambda_j
\]

contains a special one-point profile/smooth/conductor factor `Lambda_j`. The new lower bound then controls

\[
\left|\sum_j\mu(q_j)\Lambda_j1_{(s,q_j)=1}\right|^2,
\]

not the unweighted Mertens sum unless `Lambda_j` is scalar or sufficiently nondegenerate in a proved way.

Accordingly, a profile-specific theorem could still succeed if it proves one of the following facts from the physical construction:

- `Lambda_j` has an exact zero-average identity on every hard fixed mode;
- `Lambda_j` carries independent oscillation that gives a fixed `K` power before Cauchy/PSD;
- or the candidate arithmetic main cancels against the true centered semiprime remainder before the two are separated.

No frozen result currently proves such a property.

This distinction is essential: G841 establishes **Mertens-hardness of the generic/raw bounded-mode route**, not a logical impossibility theorem for every special physical profile.

---

## 8. Recommended successor theorem architecture

### Priority A — joint four-structure theorem before PSD

Return to G786 Gate B and estimate the exact G757 two-piece physical packet before either centered semiprime coefficient is normed away. The live structures are

\[
\mu(q_1),\quad
\mu(q_2),\quad
\beta_K^\circ(b_1),\quad
\overline{\beta_K^\circ(b_2)},
\]

with the two physical equations, common `k/u` selector, fixed-target determinant, and survivor masks retained.

The desired gain remains schematically

\[
\boxed{
|\mathfrak F_{\rm rem}^{\le K^\rho}|
\ll ARK^{2-\delta_R}N^{o(1)}.
}
\tag{8.1}
\]

Such a theorem may cancel the candidate small-mode arithmetic main against the true physical centered remainder and therefore need not prove a standalone power Mertens estimate.

### Priority B — profile-specific Mertens-channel annihilation

If one insists on Gate A, the next task should not ask for a generic BDH theorem. It should first derive the exact physical `Lambda_j` and test whether the fixed-mode projection

\[
\sum_j\mu(q_j)\Lambda_j1_{(s,q_j)=1}
\tag{8.2}
\]

has an additional structural centering or transform unavailable to a scalar profile. Any such cancellation must be extracted **before** a positive norm erases its source.

### Deprioritize

A further generic almost-all-modulus theorem with only logarithmic saving, or a larger sieve over the bounded `h/s` set, does not address the obstruction identified here.

---

## 9. Finite diagnostic

`outputs/G841/checker.py` verifies:

1. randomized instances of the exact fixed-`s` channel inequality (2.3);
2. the affine Fourier reparametrization (2.4)--(2.6);
3. the primitive-frequency Ramanujan average (2.7);
4. a finite prime-modulus model of the selected-twist Cauchy lower bound behind (3.10)--(3.15).

The recorded run passes all checks. These computations are diagnostic only. The infinite statements in Sections 2--5 follow from the displayed proofs and the stated prime-count input, not from finite computation.

---

## 10. Claim classification

| Claim | G841 status |
|---|---|
| G738/G757 Gram/PSD normal form | **frozen hostile-certified input** |
| G786 deletion of growing `s,r_0` | **frozen proved input** |
| fixed-`s` Mertens-channel inequality (2.3) | **PROVED LEMMA** |
| Gram lower bound (2.8) | **PROVED LEMMA** |
| primitive `r=2,s=1` witness on even `N_0=N` state | **PROVED SPECIAL-STATE WITNESS** |
| prime-slope lower bound (3.15) | **PROVED REDUCTION**, using Dusart only for prime count |
| raw fixed-`K` power BDH => power smoothed coprime Mertens | **PROVED IMPLICATION** |
| dyadic-uniform power Mertens => fixed zeta zero-free strip | **PROVED IMPLICATION under stated window uniformity** |
| generic bounded-mode power theorem available in checked literature | **NO** |
| logarithmic almost-all-modulus input closes bounded modes | **NO** |
| mean-subtracted BDH closes raw fixed mode without restoring mean | **NO** |
| exact special-profile G786 Gate A impossible | **NOT PROVED; remains OPEN** |
| joint four-structure G786 Gate B | **OPEN / recommended priority** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance and source status

### Frozen/hash-validated local evidence

- `tasks/G841.md` — SHA-256 `1412C4308DD9515A0A5BFCD5D7814CB57CDFA2408B55ED8F248ABCD2FAB3DE6C`.
- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `outputs/G563/RESULT.md` — SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`.
- `outputs/G738/RESULT.md` — SHA-256 `21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`.
- `outputs/G757/RESULT.md` — SHA-256 `7A8A09179D8DC6272E8E522C18A0BCFD94F138A3CD06DCBE02067426C147FDD9`.
- `outputs/G786/RESULT.md` — SHA-256 `C529DE082A7E59211C2E23A0102B2B4A67E414A1CD088D950083EB0F2E30FAF3`.

### Primary external source used positively

Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442v1 (2010). Primary arXiv HTML checked directly on 2026-09-01. The displayed introduction records

- `pi(x) >= x/(log x-1)` for `x>=5393`;
- `pi(x) <= x/(log x-1.1)` for `x>=60184`.

These imply the dyadic lower count (3.5). The arXiv record shows a single v1 submission and no withdrawal/correction notice.

### Primary/current source used only for theorem-strength comparison

Michael J. Mossinghoff, Timothy S. Trudgian, Andrew Yang, *Explicit zero-free regions for the Riemann zeta-function*, Research in Number Theory 10, Article 11 (2024), DOI `10.1007/s40993-023-00498-y`. Publisher version of record checked on 2026-09-01; no correction/withdrawal notice observed. It supplies the shrinking explicit regions quoted in (5.4)--(5.5). It is not used to prove the new G841 lemmas.

Frozen G786 already directly checked the relevant primary KMT 2023 short-AP theorem and MRSTT 2026 almost-all short-interval theorem and established that they offer logarithmic-strength or geometrically mismatched near misses rather than a fixed `K` power. G841 does not import either theorem positively. Harmless inherited `N^{o(1)}` factors in a hypothetical fixed-power upper bound may be absorbed by weakening `delta` before applying the power-Mertens implication.

---

## Parent-facing conclusion

G786's “bounded Ramanujan modes” are now localized more sharply than a generic fixed-depth BDH problem.

For every fixed squarefree `s`, primitive Ramanujan Fourier averaging itself contains an untwisted coprime-Mertens projection. When the physical outer modulus family is restored, a scalar/raw fixed-`K` power estimate forces fixed-power cancellation in a smoothed coprime Mertens sum. With the natural window-uniformity expected of a physical dyadic theorem, this would force a fixed zero-free strip for the Riemann zeta-function.

So the standalone generic Gate A is not merely missing a stronger version of KMT/BDH. It is entangled with a substantially deeper Möbius/zeta barrier. This does not refute a theorem for the exact special physical profile, but it says that such a theorem must use structure absent from the scalar model and must explicitly annihilate the Mertens channel.

The best next attack is therefore the **joint four-structure Gate B before PSD**, or a dedicated derivation of the exact one-point profile showing a genuine fixed-mode centering identity.

\[
\boxed{\textbf{M1 OPEN. Binary Goldbach OPEN.}}
\]
