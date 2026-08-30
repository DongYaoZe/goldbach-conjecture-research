# G358 RESULT — hostile audit of Route142 universal reduced principal cancellation

## Verdict

**PASS WITH SCOPE SHARPENING.** No fatal mathematical point was found in Route142.

The reduced Maynard principal term really does factor mode-by-mode after the already-certified smooth/logarithmic tensor separation, and the `kappa=mu*mu` factor has arbitrary-log cancellation uniformly in every squarefree modulus `a<=N` once the Mellin modes are restricted to a **polylogarithmic** frequency range.

The main correction is a guardrail, not a refutation:

> G349's broader power-sized Mellin cutoff `|t|<=x^theta` cannot be reused literally in the G323.A step, because G323.A assumes only polylogarithmic derivative complexity. Route142's stricter `|t|<=log^C N` truncation is necessary. It is legal and still has an arbitrary-log Mellin tail by repeated integration by parts.

A second scope sharpening is that “arbitrary reduced anatomy” means an arbitrary **subfamily of physical reduced moduli a** (or bounded/polylogarithmically many deterministic tags per a). If an anatomy selector depends on `m`, `f`, or an individual additive solution, the principal tensor factorization need not survive.

Within those intended guardrails, Route142 is valid. Goldbach remains **OPEN**.

---

## 1. Corrected reusable lemma

Let

\[
L=\log N,\qquad \kappa=\mu*\mu,
\]

with fixed sufficiently large even N. Fix `J,C_t,C_w>0`. Let `a<=N` be squarefree, let `w` be a smooth dyadic weight with normalized derivatives bounded by fixed powers of L, and let

\[
|t|\le L^{C_t}.
\]

Define

\[
K_a(M,t)
:=\sum_{(m,a)=1}\kappa(m)(m/M)^{it}w(m/M).
\]

There is a constant `C=C(J,C_t,C_w)` such that whenever

\[
\sqrt M\ge \exp(C(\log\log N)^2),
\tag{1.1}
\]
one has, uniformly in `a,M,t`,

\[
\boxed{K_a(M,t)\ll_{J,C_t,C_w} M L^{-J}.}
\tag{1.2}
\]

Route142 works in the much stronger fixed-margin range

\[
M\ge N^{2/5+\delta_0},
\]

so (1.1) is automatic.

Consequently, for one separated Route142 mode and one reduced squarefree modulus `(a,N)=1`, if

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\]
then the Maynard principal term is exactly

\[
\boxed{
P_a
=rac1{\phi(a)}
\left(\sum_{(m,a)=1}\beta_m\right)
\left(\sum_{(f,a)=1}\alpha_f\right),
}
\tag{1.3}
\]

and therefore

\[
\boxed{|P_a|\ll_J \frac{MF}{\phi(a)}L^{-J}.}
\tag{1.4}
\]

For any subfamily

\[
\mathcal A\subset\{a\sim A:\mu(a)\ne0,(a,N)=1\}
\]
whose membership depends only on the modulus a,

\[
\boxed{
\sum_{a\in\mathcal A}|P_a|
\ll_J MF\,L^{-J}\log\log(3N).
}
\tag{1.5}
\]

After restoring the one external logarithmic normalization and the polylogarithmic Mellin/dyadic family costs, spare powers in J give the claimed `N L^{-J}` bound on macroscopic boxes with `MF\asymp N`.

---

## 2. Exact principal tensor factorization

Maynard's primary Proposition `prpstn:Zhang` uses the centered product-progression kernel

\[
\mathbf 1_{mf\equiv r\pmod a}
-rac{\mathbf 1_{(mf,a)=1}}{\phi(a)}.
\]

Thus the arithmetic principal piece for fixed reduced a is genuinely

\[
\frac1{\phi(a)}\sum_{(mf,a)=1}\beta_m\alpha_f.
\]

Since

\[
(mf,a)=1\iff (m,a)=1\text{ and }(f,a)=1,
\]

the finite sum factors identically, giving (1.3).

The coupled Route125 weight does not invalidate this. G349 already certifies that after extracting one external logarithmic factor,

\[
\frac{\log b\log f}{\log(mf)}
=L\,G_N(a/A,m/M,f/F),
\]

where `G_N` is smooth on the central/macroscopic box. Mellin separation puts the N-dependent smooth coupling into the transform amplitude while each mode has separate a-, m-, and f-factors. Thus no fixed-target additive coupling remains **inside the arithmetic principal product**.

The target N remains fixed throughout; it may affect the transform amplitude, dyadic scales, and reduced selection `(a,N)=1`, but it is not an arithmetic coefficient in `K_a` or `F_a`.

---

## 3. G323.A really gives the ordinary Möbius sum Route142 needs

G323.A gives, for squarefree `q<=N`, sufficiently long X, and a normalized smooth dyadic V,

\[
\sum_r\frac{\mu(qr)}r V(r/X)\ll_J L^{-J}.
\tag{3.1}
\]

Put

\[
V_1(x)=xV(x).
\]

Then exactly

\[
\sum_r\frac{\mu(qr)}rV_1(r/X)
=rac1X\sum_r\mu(qr)V(r/X).
\]

Since multiplication by x preserves the normalized smooth class on a fixed dyadic support,

\[
\boxed{
\sum_r\mu(qr)V(r/X)\ll_J X L^{-J}.
}
\tag{3.2}
\]

For squarefree q,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1},
\]

so (3.2) is exactly the coprime Möbius cancellation needed in the hyperbola argument, up to the harmless unit sign `mu(q)`.

No partial summation or hidden endpoint term occurs in this conversion.

---

## 4. Uniformity at q=a is valid

Because the outer Route125 coefficient is `mu(a)`, every contributing a is squarefree. Also the original positive-variable equation `ab+mf=N` forces `a<=N`.

G323.A is uniform for **every squarefree `q<=N`**, with no hypothesis `q<=X`. Therefore one may set

\[
q=a
\]

regardless of how large a is relative to the long Möbius variable.

The reduced condition `(a,N)=1` is imposed by Maynard's progression theorem, not by G323.A, and causes no new loss in the Kappa estimate.

---

## 5. Hyperbola partition and prime-square kappa layers

Opening the convolution gives exactly

\[
K_a(M,t)
=\sum_{u,v}\mu(u)\mu(v)1_{(uv,a)=1}
(uv/M)^{it}w(uv/M).
\tag{5.1}
\]

This keeps all repeated-prime layers. In particular

\[
\kappa(p)=-2,\qquad
\kappa(p^2)=1,\qquad
\kappa(p^e)=0\ (e\ge3),
\]

and no false factorization across noncoprime factors is used.

For an exact smooth half-partition, choose a fixed smooth rho with

\[
\rho(s)+\rho(-s)=1
\]

and define

\[
H(u,v)=\rho(\log(v/u)).
\]

Then

\[
H(u,v)+H(v,u)=1
\]

identically, so there is no diagonal omission or overlap.

On the first half and the support `uv\asymp M`, one has

\[
u\ll\sqrt M,\qquad X:=M/u\gg\sqrt M.
\]

For fixed u with `(u,a)=1`, the v-sum has coefficient

\[
\mu(v)1_{(v,a)=1}
\]

and a normalized weight whose derivatives are polylogarithmic when `|t|<=L^{C_t}`. Applying (3.2) gives

\[
\ll \frac M u L^{-J-10}.
\]

Summing over u costs only

\[
\sum_{u\ll\sqrt M}\frac1u\ll L.
\]

The other half is symmetric. This proves (1.2).

The prime-square witness is particularly useful here: the diagonal pair `(u,v)=(p,p)` is part of the exact decomposition and is not thrown away.

---

## 6. Mellin-range audit: the only serious guardrail

G349 permits a power-frequency truncation when applying Maynard because its bounded-variation/Siegel–Walfisz argument tolerates such frequencies. G323.A does **not** have that derivative range.

For the phase `x^{it}`, a j-th logarithmic derivative costs `|t|^j`. Thus a literal `|t|<=x^theta` insertion into G323.A would create polynomial derivative losses and would be unjustified.

Route142 instead states `|t|<=L^C`. This is sufficient. For the smooth compact log-coordinate tensor weight, k integrations by parts give

\[
|\widehat G(t)|\ll_k L^{C_k}(1+|t|)^{-k}.
\]

Given any desired logarithmic saving, choose a fixed polylog cutoff `T=L^D` with D sufficiently large and then enough fixed integrations by parts. The Mellin L1 tail outside T is an arbitrary fixed power of `L^{-1}`. Hence the power cutoff can legally be replaced by a polylogarithmic one for this principal-term argument.

So the correct rule is:

\[
\boxed{
\text{Maynard discrepancy may use the broader G349 range, but Route142's G323.A principal proof must be re-truncated to }|t|\le L^C.
}
\]

Route142 already does this, so the issue is not fatal.

---

## 7. Outer harmonic modulus mass

From (1.2) and the trivial bound

\[
|F_a(F,t)|\ll F,
\]

we get (1.4). On one dyadic modulus block,

\[
\sum_{a\sim A}\frac1{\phi(a)}
=\sum_{a\sim A}\frac{a/\phi(a)}a.
\]

Rosser–Schoenfeld Theorem 15 gives

\[
\frac a{\phi(a)}\ll\log\log(3a),
\]

while

\[
\sum_{a\sim A}\frac1a\ll1.
\]

Hence

\[
\boxed{
\sum_{a\sim A}\frac1{\phi(a)}\ll\log\log(3N),
}
\]

which is stronger than the parent's generic `(log N)^{O(1)}` ledger. No `tau(N)` or polynomial modulus-family factor appears.

---

## 8. What “universal reduced anatomy” can and cannot mean

The argument is independent of factorability. Once the centered discrepancy of any reduced modulus family is controlled by some theorem, its **a-only principal subfamily** can be deleted using (1.5).

This covers prime moduli, giant-prime-factor moduli, Maynard-factorable moduli, or any other deterministic classification of the physical a-variable.

It does **not** automatically cover a selector that depends jointly on `(a,m,f)` or on the individual additive solution. Such a selector would remain inside

\[
\sum_{(mf,a)=1}\beta_m\alpha_f
\]

and could destroy tensor factorization. A bounded/polylogarithmic number of deterministic a-tags is harmless after summation.

Also the lemma is not an endpoint theorem for arbitrarily short M. The needed analytic condition is (1.1), and Route142's long-M fixed-margin region satisfies it by a huge margin.

---

## 9. Exact finite checker

`outputs/G358/checker.py` was executed successfully. It checks exactly:

- harmonic-to-ordinary conversion;
- squarefree multiplier/coprime Möbius identity;
- kappa convolution and the prime-square guardrail;
- exact two-half hyperbola reconstruction;
- principal tensor factorization for arbitrary finite coefficients;
- preservation of that factorization under arbitrary a-only reduced squarefree subfamilies.

Output:

`PASS: harmonic conversion, squarefree coprimality, kappa prime-square layers, hyperbola partition, and principal tensor factorization`

This is finite evidence for the algebraic interfaces; the infinite analytic estimate is the proof above from G323.A and its audited primary inputs.

---

## 10. Primary-source ledger

1. **Ethan Simpson Lee and Nicol Leong**, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, arXiv:2208.06141v4 (26 July 2024), **Theorem 1.1, p.1**. Ordinary Mertens coefficient; no primitive/nonprimitive condition or target average; valid for all sufficiently large x with explicit constants. Used inside G323.A.

2. **J. Barkley Rosser and Lowell Schoenfeld**, *Approximate formulas for some functions of prime numbers*, Illinois J. Math. 6 (1962), 64–94, **Theorem 15, pp.71–72**, equations (3.41)–(3.42). Pointwise bound `n/phi(n)<<loglog(3n)`. Used for the uniform Euler/harmonic modulus mass.

3. **James Maynard**, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1, local primary source `literature/maynard_2006.08250_source.tar`, Definition `eq:SiegelWalfisz` and Proposition `prpstn:Zhang` (printed Proposition 5.3). The proposition's exact centered kernel contains principal term `phi(q)^{-1}1_(nm,q)=1`. G358 uses this only to certify the exact arithmetic form of the principal term; the cancellation in (1.2) comes from G323.A, not from Maynard.

---

## 11. Final status

- exact principal tensor factorization: **PASS**;
- G323.A harmonic-to-ordinary conversion: **PASS, exact identity**;
- smooth hyperbola half-partition: **PASS**;
- `q=a` uniformity: **PASS**;
- Mellin derivative range: **PASS only with Route142's polylog re-truncation; power cutoff is not portable**;
- prime-square layers of kappa: **PASS, retained exactly**;
- arbitrary reduced modulus anatomy: **PASS for a-only modulus subfamilies; scope sharpened**;
- fixed-target dependence: **PASS, no N-average introduced**;
- outer harmonic modulus mass: **PASS, actually `O(loglog N)` per dyadic block**;
- complete Route125 exterior / Goldbach: **NOT PROVED**.

**Goldbach remains OPEN.** Route142 removes the reduced principal-term obstacle; the unresolved work is still discrepancy/anatomy completion, nonreduced gcd layers, and remaining theorem-boundary/transition regions.
