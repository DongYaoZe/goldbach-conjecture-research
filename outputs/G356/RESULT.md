# G356 RESULT — the Route139 all-small prime peel recombines; balanced factorability does not yet close H5

Date: 2026-08-30
Durable child: `goldbach-g356-260830`

## Verdict

**Negative completion certificate with one positive structural lemma.**

For the Route139 squarefree core `u>1`, the sector in which every peeled prime satisfies

\[
P^+(u)<(A/g)^{1/2}
\]

is **not** a small prime-peel tail. Summing all of those peel terms exactly reconstructs the original coefficient

\[
\boxed{
\kappa(u)\,1_{P^+(u)<(A/g)^{1/2}}.
}
\]

Thus the logarithmic prime peel itself supplies no saving on the all-small complement.

The smoothness condition does create genuine additional anatomy: in the primitive H5 layer `g=h=v=1`, where `u~M>A`, every all-small core has a canonical factorization

\[
\boxed{u=de,\qquad u^{1/3}\le d,e\le u^{2/3},\qquad (d,e)=1,}
\]

and, since `u` is squarefree,

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

However this does **not** currently yield an `o(N/log N)` theorem. The exact canonical selector couples `d,e`, Baker's prime-variable theorem is unavailable below the square-root threshold, and even granting a completely separated two-factor reciprocal sum at zero selector cost, finite Fourier orthogonality gives only

\[
\boxed{A^{3/2}M^{1/2}N^{o(1)}}.
\]

For `A=N^alpha`, `M=N^beta`, this requires

\[
3\alpha+\beta<2.
\]

At `alpha=1/2` it requires `beta<1/2`, so it misses the entire post-Route135 H5 exterior. In particular

\[
\beta=10/19\implies N^{77/76+o(1)},
\qquad
\beta=13/24\implies N^{49/48+o(1)}.
\]

Therefore the all-small sector is **more factorable but not yet genuinely solved**. The robust survivor is a fixed-target multilinear reciprocal family; ordinary convolution localization or reciprocity recycles a fixed-target two-sign smooth-Möbius core.

Goldbach remains **OPEN**.

---

## 1. Exact all-small recombination

Route139 writes, on `kappa=mu*mu` support,

\[
g=(a,m),\qquad a=g a_0,
\]

and after separating repeated-prime layers,

\[
m=h^2g_1uv^2,
\qquad
\kappa(m)=\kappa(g_1)\kappa(u),
\]

with `u,v` squarefree and the inherited coprimalities. The nonzero Poisson phase is

\[
e_{a_0}\!\left((N/g)j\overline{huv^2}\right).
\]

Put

\[
Q=A/g.
\]

For squarefree `u>1`, Route139's exact prime-only identity is

\[
\boxed{
\kappa(u)
=-\frac{2}{\log u}
\sum_{p\mid u}\kappa(u/p)\log p.
}
\tag{1.1}
\]

If

\[
P^+(u)<Q^{1/2},
\tag{1.2}
\]

then every prime in (1.1) is an all-small peeled prime. Consequently the complete all-small peel equals

\[
\boxed{
-\frac{2}{\log u}
\sum_{p\mid u\atop p<Q^{1/2}}
\kappa(u/p)\log p
=
\kappa(u).
}
\tag{1.3}
\]

There is no leftover small factor from `log p/log u`. Equation (1.3) is the first exact obstruction to treating this complement as negligible by the peel itself.

The endpoint `u=1` is separate because (1.1) is undefined there; G356 makes no new claim about that unpeeled squarefull-core endpoint.

---

## 2. Primary Baker audit: the individual-prime route stops exactly here

Primary source independently inspected:

**Roger C. Baker, “Kloosterman sums with prime variable,” Acta Arith. 156.4 (2012), 351--372.**

Primary cached PDF SHA-256:

`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`

Baker defines

\[
S_q(a;x)=\sum_{x<p\le2x\atop(p,q)=1}e_q(a\bar p).
\]

### Theorem 2, printed p.352

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon
}
\tag{2.1}
\]

for

\[
\boxed{Q^{1/2}\le x\le2Q.}
\tag{2.2}
\]

The proof's short-interval form is equation (3.1), printed p.362, for primes in `(x,(1+beta)x]`; smoothing/partial summation does not lower (2.2).

Thus no peeled prime in the strict G356 sector `p<Q^(1/2)` is legal for Baker Theorem 2.

Baker Theorem 1 in the same primary source also requires its prime variable at least at a square-root-plus-margin scale (with the displayed squarefull factor), so it does not furnish the missing strict-below-square-root estimate either.

The Theorem 2 coefficient is a **prime variable**. A composite canonical product of small primes cannot simply be substituted for `p`.

No target average over the Goldbach integer `N` is introduced in this audit.

---

## 3. Positive structural lemma: every large all-small core is balanced-factorable

### Lemma G356.A

Let `u>1` satisfy

\[
P^+(u)<u^{1/2}.
\]

Then there is a deterministic divisor `d|u`, with `e=u/d`, such that

\[
\boxed{u^{1/3}\le d,e\le u^{2/3}.}
\tag{3.1}
\]

If `u` is squarefree, then `(d,e)=1` and

\[
\boxed{\kappa(u)=\kappa(d)\kappa(e).}
\tag{3.2}
\]

### Proof

If a prime divisor `p` lies in `[u^(1/3),u^(1/2))`, choose one by a fixed rule and set `d=p`; then `e=u/p` lies in `(u^(1/2),u^(2/3)]`.

Otherwise every prime factor is `<u^(1/3)`. Multiply prime factors in a fixed order until the product first reaches `u^(1/3)`. The previous product and final prime are each `<u^(1/3)`, so the new product is `<u^(2/3)`, while its complement exceeds `u^(1/3)`. Squarefreeness gives (3.2). QED.

### Primitive H5 application

Take the exact primitive layer

\[
g=h=v=1.
\]

Then `Q=A` and `u=m~M`. In the H5 exterior `beta>alpha`, so `M>A` by a fixed power on any fixed-margin cell. From the all-small hypothesis

\[
P^+(u)<A^{1/2}<u^{1/2},
\]

Lemma G356.A applies. Hence

\[
M^{1/3+o(1)}\lesssim D,E\lesssim M^{2/3+o(1)}.
\tag{3.3}
\]

The reciprocal phase becomes

\[
\boxed{e_a(K\bar d\bar e),}
\tag{3.4}
\]

with fixed-target numerator `K=Nj` in the primitive layer.

This is a genuine structural gain: the primitive all-small core is necessarily multifactorable.

---

## 4. But the normalized two-factor bound is still too large

Assume, optimistically, that the canonical selector in Lemma G356.A can be separated at no cost and that the `d,e` coefficients have divisor-bounded `L2` norms.

For fixed primitive `(a,K)` and `D,E<a`, inversion permutes reduced residues, so finite Fourier orthogonality gives

\[
\left|
\sum_{d\sim D}\alpha_d
\sum_{e\sim E}\beta_e e_a(K\bar d\bar e)
\right|
\le
 a^{1/2}\|\alpha\|_2\|\beta\|_2.
\tag{4.1}
\]

Since `DE~M`, divisor-bounded coefficients give

\[
\ll (aM)^{1/2}N^{o(1)}.
\tag{4.2}
\]

The Route125/139 nonzero Poisson normalization in the primitive layer has

\[
P_0\asymp\frac{N}{AM},
\qquad
H\asymp\frac{AM}{N},
\qquad
P_0H\asymp1.
\tag{4.3}
\]

Restoring all `j` and `a~A` therefore produces

\[
\boxed{
A^{3/2}M^{1/2}N^{o(1)}.
}
\tag{4.4}
\]

This is already a favorable fantasy bound: the exact canonical selector actually couples `d,e`.

With `A=N^alpha`, `M=N^beta`, (4.4) is power-saving only if

\[
\boxed{3\alpha+\beta<2.}
\tag{4.5}
\]

At `alpha=1/2`, condition (4.5) is `beta<1/2`. Hence it misses every H5 box beyond the Route135 wall.

At the current Route139 component interval,

\[
\beta=10/19\Rightarrow
\frac32\alpha+\frac12\beta=\frac{77}{76}>1,
\]

\[
\beta=13/24\Rightarrow
\frac32\alpha+\frac12\beta=\frac{49}{48}>1.
\]

Thus plain two-factor reciprocal orthogonality cannot convert the new anatomy into a completed region.

---

## 5. Exact hard residuals produced by obvious regroupings

### 5.1 Localizing `kappa=mu*mu` exposes an endpoint atom

Opening

\[
\kappa(u)=\sum_{rs=u}\mu(r)\mu(s)
\tag{5.1}
\]

is exact and gives separated signs. But any method that dyadically bounds the `(r,s)` convolution cells separately contains the exact endpoint `r=1`. In the primitive all-small layer this cell is

\[
\boxed{
\sum_{a\sim A}\mu(a)
\sum_{u\sim M}
\mu(u)1_{P^+(u)<A^{1/2}}
W(a,u)
 e_a(K\bar u),
}
\tag{5.2}
\]

with the inherited smooth/log weights.

So ordinary Type-II localization of `kappa` re-exposes a fixed-target **two-sign smooth-Möbius reciprocal atom**. A genuinely global signed theorem may still exploit cancellation among all divisor splits in (5.1); G356 does not rule that out.

### 5.2 Canonical selection avoids the endpoint but creates a coupled selector

Lemma G356.A can avoid `r=1`, but the deterministic choice of `d` depends on the joint prime anatomy of `u=de`. Its exact selector is not a product of one-variable coefficients. Positive domination loses that new information, and even the stronger separated model (4.4) is insufficient.

### 5.3 Reciprocity recombines the original restricted core

For `(a,u)=1`,

\[
\frac{\bar u}{a}+\frac{\bar a}{u}
\equiv\frac1{au}\pmod1,
\]

so

\[
\boxed{
e_a(K\bar u)
=e_u(-K\bar a)
 e\!\left(\frac{K}{au}\right).
}
\tag{5.3}
\]

If `d,e` are recombined to `u` before applying a two-variable reciprocal theorem, (5.3) is simply the original all-small restricted `mu(a)kappa(u)` family with the inverse moved from `u` to `a`. No new long averaging family has been created.

Therefore a useful theorem must exploit `d,e` **simultaneously**, before recombination and before positive localization.

---

## 6. Route138 does not complete the all-small sector

G356 does not assume Route138. Even if its Maynard-factorable reduced-modulus discrepancy is granted conditionally, it concerns the arithmetic anatomy of the independent modulus `a`. The condition

\[
P^+(u)<(A/g)^{1/2}
\]

places no factorability condition on `a`.

Hence the intersection

\[
\boxed{
\text{all-small }u
\quad+\quad
\text{Maynard-nonfactorable }a
}
\]

remains. A whole-box deletion would still need a theorem for that complement and then a legal recombination with the already-closed complete zero mode.

No partial principal/zero contribution is discarded here.

---

## 7. Reusable theorem target

The new anatomy suggests a specific theorem interface rather than a completed estimate.

In the primitive fixed-target layer, after canonical all-small factorization one needs a bound of the schematic form

\[
\boxed{
\frac1H
\sum_{j\asymp H}
\sum_{a\asymp A}\mu(a)
\sum_{d\asymp D}\sum_{e\asymp E}
\kappa(d)\kappa(e)\Xi_U(d,e)
W(a,d,e,j)
 e_a(Nj\bar d\bar e)
=o(N/\log N),
}
\tag{7.1}
\]

uniformly for every fixed even `N`, where

\[
DE\asymp M,
\qquad
M^{1/3+o(1)}\lesssim D,E\lesssim M^{2/3+o(1)},
\qquad
H\asymp AM/N,
\]

and `Xi_U` is the exact canonical all-small selector.

Any useful theorem must beat the coefficient-blind scale

\[
A^{3/2}M^{1/2}
\]

and must not require isolating a `kappa=mu*mu` endpoint such as (5.2).

This is a genuine multilinear reciprocal theorem target at fixed `N`.

---

## 8. Finite/exact checker

Before drafting, a dependency-free exact checker verified:

- squarefree prime-peel identity (1.1) for all squarefree `2<=u<5000`;
- Lemma G356.A for every squarefree `u<50000` with `P^+(u)<sqrt(u)`; 4400 cases passed;
- `(d,e)=1` and `kappa(u)=kappa(d)kappa(e)` in every checked balanced split;
- Kloosterman reciprocity (5.3) for every coprime `2<=a,u<120`;
- exponent endpoints `77/76` and `49/48` exactly.

These checks are algebra/exponent guardrails, not an asymptotic proof.

---

## 9. Classification

- all-small peel exactly recombines to `kappa(u)`: **proved lemma**;
- Baker Theorem 2 does not reach the strict all-small range: **primary-source literature fact**;
- large primitive all-small cores have a balanced factorization: **proved lemma**;
- separated two-factor reciprocal orthogonality is quantitatively insufficient in H5: **proved method-specific no-go**;
- localized `kappa=mu*mu` exposes the fixed-target endpoint (5.2): **exact structural obstruction**;
- canonical-selector multilinear theorem (7.1): **open**;
- Route139 all-small complement completely controlled: **NO**;
- Route125 zero mode: **remains closed**;
- Goldbach conjecture: **OPEN**.
