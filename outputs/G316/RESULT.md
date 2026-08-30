# G316 — delta method / geometry-of-numbers to manufacture a legal average

## Verdict

**Partial legal average + negative hard-core certificate.**

A Heath-Brown/DFI delta symbol does genuinely introduce a new modulus average while the Goldbach target `N` remains fixed. If one applies Poisson only in the smooth `b` variable of a dyadic block
\[
S_{A,B,Y}(N)=\sum_{ab+y=N}\mu(a)\mu(y)(\log b)W_A(a/A)W_B(b/B)W_Y(y/Y),
\qquad AB\asymp N,
\]
the coprime nonzero dual sector has the reciprocal phase
\[
e_q\!\left(-\ell\bar a\,(y-N)\right).
\]
Thus the delta modulus is a **real new averaging family**, not Route118's selector modulus and not an average over `N`.

However this does not close the fixed-target master core. There are three exact/theorem-level obstructions.

1. The full smooth Poisson/Kloosterman transform in Heath-Brown Theorem 2 is unavailable with the two Möbius coefficients: its hypothesis is an infinitely differentiable compactly supported weight in all variables.
2. Partial Poisson leaves an exact zero-dual layer, including a `q=1` term with no reciprocal oscillation. The delta identity also requires the small-modulus range, where Heath-Brown's `h(q/Q,\cdot)` has size allowance `O(Q/q)` and cannot be treated as an `O(1)` coefficient family.
3. Even in the cleanest top-modulus range `q\asymp Q=\sqrt N`, Bettin--Chandee applied in the strongest theorem-compatible way gives no useful estimate for a macroscopic reflected family `Y\asymp N`: at the square-root block the best fixed-`y` bound, after restoring the `Y` family count, is `N^{59/40+o(1)}`. Trying to absorb the `y` average into the BC frequency is still worse (`N^{23/16+o(1)}` from the second BC term when `Y\asymp N`).

The direct determinant route is even more decisively excluded: even granting a harmless sign-extension of Bettin--Chandee Corollary 1, its error exponent is at least `61/40` throughout the post-BV domain `A\ge N^{1/2}`, `Y\le N`.

So G316 does find a genuinely different legal average, but current DFI/BC/Kloosterman technology does not turn it into an `o(N/\log N)` estimate for the hard fixed-`N` block.

---

## 1. Exact delta transform preserving both Möbius signs

Take smooth compactly supported dyadic weights and put
\[
Q=N^{1/2}.
\]
Heath-Brown Theorem 1 gives, for every integer `n`,
\[
\delta_n
=c_QQ^{-2}\sum_{q\ge1}\sum_{r\,(q)}^*
 e_q(rn)h\!\left(\frac qQ,\frac n{Q^2}\right),
\qquad c_Q=1+O_M(Q^{-M}).
\tag{316.1}
\]
Insert `n=ab+y-N`. No averaging over `N` has occurred:
\[
\begin{aligned}
S_{A,B,Y}(N)
={}&c_QQ^{-2}\sum_{q\ge1}\sum_{r(q)}^*
\sum_{a,b,y}\mu(a)\mu(y)(\log b)W_AW_BW_Y\\
&\qquad\qquad\times e_q(r(ab+y-N))
 h\!\left(\frac qQ,\frac{ab+y-N}{Q^2}\right).
\end{aligned}
\tag{316.2}
\]
Both Möbius signs remain inside the signed sum.

For fixed `(a,y,q)`, define
\[
F_{a,y,q}(t)
=(\log t)W_B(t/B)
 h\!\left(\frac qQ,\frac{at+y-N}{Q^2}\right),
\]
and use the Fourier convention
\[
\widehat F(\xi)=\int_{\mathbb R}F(t)e(-\xi t)\,dt.
\]
Poisson in the single smooth variable `b` gives exactly
\[
\sum_b F_{a,y,q}(b)e_q(rab)
=
\sum_{\ell\equiv-ra\, (q)}
\widehat F_{a,y,q}(\ell/q).
\tag{316.3}
\]
Therefore the exact post-Poisson form is
\[
\boxed{
\begin{aligned}
S_{A,B,Y}(N)
={}&c_QQ^{-2}\sum_q\sum_{a,y}\mu(a)\mu(y)W_AW_Y\\
&\times\sum_{\ell\in\mathbb Z}
\widehat F_{a,y,q}(\ell/q)
\sum_{r(q)}^*1_{\ell\equiv-ra\,(q)}e_q(r(y-N)).
\end{aligned}}
\tag{316.4}
\]
This identity is the reusable positive output of G316.

### Coprime off-zero sector

If `(a,q)=1`, then the congruence in (316.4) has a reduced-residue solution exactly when `(\ell,q)=1`, and then
\[
r\equiv-\ell\bar a\pmod q.
\]
Thus
\[
\boxed{
\sum_{r(q)}^*1_{\ell\equiv-ra(q)}e_q(r(y-N))
=1_{(\ell,q)=1}
 e_q\!\left(-\ell\bar a\,(y-N)\right).
}
\tag{316.5}
\]
This is a genuine Kloosterman-fraction phase with `N` fixed.

### Exact zero-dual layer

For `\ell=0`, the congruence is possible iff `q\mid a`; then the inner reduced-residue sum is the Ramanujan sum
\[
\boxed{
\sum_{r(q)}^*1_{0\equiv-ra(q)}e_q(r(y-N))
=1_{q\mid a}\,c_q(y-N).
}
\tag{316.6}
\]
In particular `q=1,\ell=0` is always present and has **no reciprocal oscillation**. This is the first exact obstruction to an off-zero DFI/Kuznetsov-only proof.

For nonzero `\ell`, writing `g=(a,q)` forces `g\mid\ell`; hence at the square-root block, where the natural dual length is `N^{o(1)}`, all non-coprime off-zero layers have only subpower gcd. That makes gcd restoration plausible in a local theorem, but it does not remove (316.6).

---

## 2. Why the full Heath-Brown transform is not theorem-compatible with Möbius weights

Heath-Brown Theorem 2 takes a polynomial `F` and a smooth compactly supported weight `w(x)`. Its second formula applies `n`-dimensional Poisson and produces complete sums
\[
S_q(c)=\sum_{r(q)}^*\sum_{b(q)}e_q(rF(b)+c\cdot b)
\]
and smooth integrals `I_q(c)`.

Section 2 of the same paper defines the required weight functions to be infinitely differentiable and compactly supported, with derivative seminorms controlled by the class `C(S)`.

For G316 the coefficients `\mu(a)\mu(y)` are the very signs that must be preserved. They cannot be put into Heath-Brown's smooth `w` and then subjected to the all-variable Poisson step. Thus:

> **HB Theorem 1 is directly usable coefficientwise; HB Theorem 2 is not a black-box transform for the two-Möbius block.**

Partial Poisson in `b`, as in (316.3)--(316.4), is legal precisely because `b` carries only the smooth logarithmic weight.

This also explains why a naive statement that “the delta method creates complete Kloosterman sums and Kuznetsov finishes” skips the crucial coefficient hypothesis.

---

## 3. Small delta moduli are not an innocuous coefficient family

Heath-Brown Lemma 4 states that for `x\le1` and `|u|\le x/2`, `h(x,u)` is constant in `u`, with
\[
h(x,u)\ll x^{-1},
\]
and its `x` derivatives have the corresponding `x^{-m-1}` size. Lemma 5 gives rapid cancellation only when `x` is small relative to the second argument.

Consequently, for
\[
x=q/Q,
\]
the top dyad `q\asymp Q` has a uniformly smooth `O(1)` delta amplitude, but small `q` can carry the factor
\[
O(Q/q).
\tag{316.7}
\]
The exact identity (316.1) requires the entire modulus family. One cannot prove a theorem only for `q\asymp Q`, declare it the delta method, and discard the smaller moduli.

At `q=1`, (316.6) gives the nonoscillatory term
\[
c_QQ^{-2}\sum_{a,y}\mu(a)\mu(y)W_AW_Y\widehat F_{a,y,1}(0).
\tag{316.8}
\]
It is a smooth fixed-`N` two-sign defect kernel. It is not Route118's selector `q=1` atom, but it shows that the new delta modulus does **not** convert every part of the fixed-fiber problem into a reciprocal exponential sum.

This is analogous in role, though not identical in coordinates, to Route125's surviving Poisson zero mode.

---

## 4. Top-modulus Bettin--Chandee test

The cleanest delta sector is the square-root block
\[
A\asymp B\asymp Q\asymp N^{1/2},
\qquad q\asymp Q.
\tag{316.9}
\]
For `q/Q\asymp1`, Heath-Brown Lemma 4 gives uniform smooth derivative bounds. Since
\[
\frac{a}{Q^2}\asymp B^{-1},
\]
repeated integration by parts in (316.3) restricts the significant dual frequencies to
\[
|\ell|\le N^\varepsilon
\tag{316.10}
\]
with arbitrary-power error after choosing enough derivatives.

Fix `y` in a region where `|N-y|\asymp N`. Before applying Bettin--Chandee, separate the Fourier amplitude from the reciprocal phase. After `t=Bu`, the normalized factor `B^{-1}\widehat F_{a,y,q}(\ell/q)` is a `C^\infty` function of `(a/A,q/Q)` on a fixed compact box, uniformly for retained `|\ell|\le N^\varepsilon`; fixed-order derivatives are `N^{O(\varepsilon)}` by Heath-Brown Lemma 4 and the smooth cutoffs. Fourier expansion on that fixed box therefore expresses it, up to `O(N^{-100})`, as an absolutely summable `N^{O(\varepsilon)}`-weighted combination of a product of an `a`-coefficient and a `q`-coefficient. Thus the separation costs only `N^\varepsilon` and does not alter the reciprocal phase.

In the coprime sector (316.5), dyadically split `\ell`. Bettin--Chandee Theorem 1 then applies with
\[
M\asymp A\asymp N^{1/2},\quad
N_{BC}\asymp q\asymp N^{1/2},\quad
A_{BC}\asymp |\ell|=N^{o(1)},\quad
\vartheta=N-y.
\]
Its conductor factor is
\[
1+\frac{|\vartheta|A_{BC}}{MN_{BC}}=N^{o(1)}.
\]
The coefficient norms are
\[
\|\mu_A\|_2\asymp N^{1/4},\qquad
\|\beta_q\|_2\ll N^{1/4+o(1)},\qquad
\|\nu_\ell\|_2=N^{o(1)}.
\]
The delta prefactor plus the Fourier-integral size is
\[
Q^{-2}B\asymp N^{-1/2}.
\]
The two BC terms therefore give, for one fixed `y`, respectively
\[
N^{19/40+\varepsilon},
\qquad
N^{7/16+\varepsilon}.
\tag{316.11}
\]
The first is the larger one. If the `y` family has length `Y=N^\gamma` and we take absolute values in `y` **only after** the BC cancellation, the legal bound is
\[
\boxed{
T^{\mathrm{top},(a,q)=1}_{\mathrm{off}}(N)
\ll N^{19/40+\gamma+\varepsilon}.
}
\tag{316.12}
\]
Thus this clean subfamily is power-saving relative to `N` only for
\[
\boxed{\gamma<21/40.}
\tag{316.13}
\]
This is a real, though incomplete, positive region created by the delta modulus.

It does **not** touch the macroscopic hard reflected family `Y\asymp N`; there (316.12) is
\[
N^{59/40+o(1)}.
\tag{316.14}
\]

### Trying to keep the `y` sign inside BC

One might attempt to combine `(\ell,y)` into
\[
x=\ell(N-y)
\]
and regard `x` as the BC frequency coefficient, preserving the `\mu(y)` sign. This does not give a longer useful average: although the coefficient `L^2` norm gains only about `Y^{1/2}`, the **support magnitude** of `x` is `\asymp N|\ell|`, not `Y|\ell|`.

At the square-root block the two resulting optimistic BC exponents are
\[
E_1=\frac{33}{40}+\frac\gamma2,
\qquad
E_2=\frac{15}{16}+\frac\gamma2.
\tag{316.15}
\]
For `\gamma=1` these are `53/40` and `23/16`. Hence even this stronger signed grouping is quantitatively useless in the macroscopic hard region. In fact the second term is `<1` only for `\gamma<1/8`.

So the extra delta modulus does not supply enough family size to compensate for the macroscopic reflected variable.

---

## 5. Direct determinant / geometry-of-numbers test

The fixed equation may be written formally as the determinant equation
\[
\det\begin{pmatrix}b&-1\\ y&a\end{pmatrix}=ab+y=N.
\tag{316.16}
\]
Bettin--Chandee Corollary 1 is stated for positive dyadic variables and a difference determinant. To make the strongest possible no-go test, **grant** the harmless reflection needed to allow the `-1` variable; G316 does not claim this extension as a theorem.

Use
\[
M_1=B,\quad N_2=A,\quad M_2=1,\quad N_1=Y,
\qquad AB\asymp N.
\]
The corollary's ratio parameter is
\[
R=\frac{M_1N_2}{M_2N_1}+\frac{M_2N_1}{M_1N_2}
\asymp \frac NY+\frac YN.
\tag{316.17}
\]
Write
\[
A=N^\alpha,\qquad Y=N^\gamma,
\qquad \alpha\ge\frac12,\quad 0\le\gamma\le1.
\]
With Möbius coefficient norms `A^{1/2}` and `Y^{1/2}`, Corollary 1's error has exponent
\[
\boxed{
E_{\det}(\alpha,\gamma)
=\frac{17}{20}(\alpha+\gamma)
+\frac14\max(\alpha,\gamma)
+\frac32(1-\gamma).
}
\tag{316.18}
\]
This is already the theorem's error after all determinant-family factors are restored.

If `\gamma\ge\alpha`,
\[
E_{\det}=\frac{17}{20}\alpha+\frac32-\frac25\gamma,
\]
whose minimum on the allowed region is at `(\alpha,\gamma)=(1/2,1)`:
\[
E_{\det}\ge\frac{61}{40}=1.525.
\]
If `\gamma\le\alpha`, the minimum is even larger. An exact-rational grid check over hundredth-mesh points also returns the same minimum `61/40` at `(1/2,1)`.

Therefore
\[
\boxed{E_{\det}\ge61/40>1}
\tag{316.19}
\]
throughout the post-BV region. The direct determinant theorem is not merely a little short of `o(N/\log N)`; it misses by a fixed power of at least `N^{21/40}`.

This is a sharper comparison with Route088: Route088 works because **both smooth determinant sides are macroscopic**, making its ratio parameter `O(1)`. In (316.16) one determinant side contains the frozen unit `1`, producing the large ratio `N/Y` whenever `Y` is short, while macroscopic `Y` makes the arbitrary Möbius coefficient family itself too large.

---

## 6. DFI / Kuznetsov / large-sieve audit

### DFI / Bettin--Chandee

Bettin--Chandee Theorem 1 is explicitly designed for arbitrary coefficients and improves the older DFI Kloosterman-fraction bound. The clean reciprocal sector (316.5) therefore enters the strongest directly audited arbitrary-coefficient theorem of this type. The exponent ledger above shows that it still fails on `Y\asymp N`.

### Kuznetsov

No Kuznetsov theorem is invoked in G316. The post-partial-Poisson object (316.4) is an **incomplete reciprocal-fraction sum with arbitrary Möbius coefficients**, not yet a complete Kloosterman sum over a modulus. Completing `a` or `y` to manufacture complete Kloosterman sums makes the transformed coefficient array depend on `q` and introduces the full dual length; this is the same completion defect already recorded in Route125. Without a separately cited theorem for that modulus-dependent array, saying “apply Kuznetsov” is not a legal step.

### Positive large sieve / BDH

G316 does not use Cauchy-first large sieve or BDH. Such a move would discard one or both Möbius signs before exploiting (316.5), exactly the positive-quadraticization failure summarized in Route126. No claimed saving here relies on that shortcut.

---

## 7. Reusable statements

### Lemma G316.A — exact one-variable delta-Poisson identity

Let `W_A,W_B,W_Y` be smooth compactly supported dyadic weights, `Q>1`, and let `S(N)` be the weighted sum with coefficient sequences `\alpha_a,\beta_y` and relation `ab+y=N`. Then Heath-Brown Theorem 1 followed by Poisson only in `b` gives (316.4). In particular:

- if `(a,q)=1` and `\ell\ne0`, the arithmetic factor is exactly the reciprocal phase (316.5);
- at `\ell=0`, the arithmetic factor is exactly the Ramanujan/gcd layer (316.6).

This lemma is coefficientwise and therefore permits `\alpha_a=\mu(a)`, `\beta_y=\mu(y)` without smoothing either sign.

**Status:** `proved_lemma` from the cited delta identity plus elementary one-dimensional Poisson summation.

### Lemma G316.B — clean top-delta coprime off-zero region

At `A\asymp B\asymp q\asymp\sqrt N`, with `|N-y|\asymp N`, the coprime `(a,q)=1`, nonzero-dual part of G316.A satisfies
\[
\ll N^{19/40+\gamma+\varepsilon}
\]
after summing a `Y=N^\gamma` family by absolute values **after** Bettin--Chandee. Hence this sector is `o(N/\log N)` with a power margin for every fixed
\[
\gamma<21/40.
\]

This is deliberately only the clean coprime off-zero top-modulus sector; it does not claim control of the full delta expansion.

**Status:** `literature-dependent proved local lemma`, conditional only on the exact normalization above and BC Theorem 1; all omitted sectors are explicitly retained elsewhere in this RESULT.

### Proposition G316.C — determinant no-go

Even granting the sign-reflection needed to map `ab+y=N` directly into Bettin--Chandee Corollary 1, the resulting error exponent satisfies
\[
E_{\det}\ge61/40
\]
for every `A=N^\alpha` with `\alpha\ge1/2` and every `Y=N^\gamma\le N`. Thus this direct geometry-of-numbers/determinant theorem cannot provide `o(N/\log N)` anywhere in the post-BV master region.

**Status:** `proved_lemma` as a theorem-interface no-go; because the sign extension is granted rather than used positively, any failure of that extension only strengthens the negative conclusion.

### G316 hard-core no-go

For a macroscopic reflected family `Y\asymp N`, the exact delta-Poisson transform produces a new modulus average but current audited arbitrary-coefficient reciprocal technology does not close it:

- fixed-`y` BC + full family count gives `N^{59/40+o(1)}`;
- combining `y` into the frequency gives at best `N^{23/16+o(1)}` from the second BC term;
- the zero-dual and small-`q` layers remain outside that reciprocal estimate;
- the direct determinant corollary gives at least `N^{61/40+o(1)}`.

Thus the delta method has changed coordinates and exposed a real new average, but it has **not crossed the theorem threshold for H1**.

---

## 8. Primary-source ledger

### Heath-Brown

D. R. Heath-Brown, *A New Form of the Circle Method, and its Application to Quadratic Forms*, J. reine angew. Math. **481** (1996), 149--206.

Primary PDF audited from the Oxford Research Archive. Local audit copy SHA-256 before cleanup:

`1183e4e349e80e8e3c7e0a99dc13d4c234ab609c9fcf1b85a00f4da8519d6814`.

Relevant exact items:

- **Theorem 1, printed p. 3:** delta-symbol formula (316.1), `c_Q=1+O_N(Q^{-N})`, `h` smooth, support restriction, `h\ll x^{-1}`.
- **Theorem 2, printed p. 4:** polynomial zero-counting identity and the all-variable Poisson formula, explicitly requiring the weight to be infinitely differentiable for the second formula.
- **Section 2, printed p. 13 onward:** smooth weights are infinitely differentiable compactly supported functions, with derivative seminorms controlled in `C(S)`.
- **Lemma 4, printed pp. 20--21:** exact small-second-argument behavior and derivative bounds for `h`; for `x\le1`, `|u|\le x/2`, `h` is constant in `u` and `O(x^{-1})`.
- **Lemma 5, printed p. 21:** rapid decay/cancellation when `x` is small relative to the second argument.

A useful source-side warning is already in Heath-Brown's introduction: after Theorem 1 he remarks that a genuinely two-dimensional version “would be nice”; it is not supplied by that theorem.

### Bettin--Chandee

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1 (2015), later Adv. Math. **328** (2018), 1234--1262.

Primary arXiv PDF audited. Local audit copy SHA-256 before cleanup:

`439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20`.

Relevant exact items:

- **Theorem 1, printed p. 2:** arbitrary coefficient sequences in the three variables, coprimality `(m,n)=1`, `\vartheta\ne0`, and the two-term bound used in (316.11).
- **Remark 1, printed p. 3:** controlled smooth perturbations of the reciprocal phase are permitted, with the stated derivative/conductor modification.
- **Corollary 1, printed p. 4:** determinant equation with two smooth variables and two arbitrary coefficient sequences; error carries `(\eta R)^{3/2}` and the ratio `R=M_1N_2/(M_2N_1)+M_2N_1/(M_1N_2)`. This is the source of (316.18).

The paper's introduction explicitly describes Theorem 1 as improving the DFI arbitrary-coefficient Kloosterman-fraction bound; hence failure of the stronger BC exponent is sufficient for the direct DFI comparison made here.

---

## 9. Relation to existing parent no-go routes

- **Route107:** full completion of a boundary coefficient restores the original hard scalar. G316 does not fully complete the Möbius variables; it introduces `q` first and Poissons only the smooth `b` variable.
- **Route113:** completing a giant-prime/cofactor packet restores omitted divisor faces. G316 does not use that completion.
- **Route121/126 atom no-go:** the new `q` in G316 is a delta modulus, not the selector modulus, so the legal average is genuinely different. Nevertheless its own `q=1,\ell=0` zero-dual component shows that an off-zero theorem alone cannot finish the exact identity.
- **Route124:** quotient-isolating BC already gives a complete endpoint polygon. G316's top-delta reciprocal sector is another local BC mechanism, but does not produce a complete deletion because all smaller delta moduli and zero/gcd layers remain.
- **Route125:** the resemblance is strongest at the final stage: both coordinates produce a fixed-`N` reciprocal fraction on nonzero Poisson frequencies and both retain a nonoscillatory zero-mode obstruction. The G316 average is nevertheless generated from a delta modulus rather than from the logarithmic lift.

So G316 is not merely a renaming of the old selector/determinant coordinate, but its hard macroscopic exponent and zero-mode bookkeeping converge to the same current theorem wall.

---

## Goldbach

**OPEN.** G316 proves no closure of the fixed-target affine two-Möbius master core and makes no claim to prove Goldbach.
