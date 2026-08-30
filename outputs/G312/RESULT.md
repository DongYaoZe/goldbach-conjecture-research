# G312 RESULT — exact complementary q/m deformation

## Verdict

**Positive exact deformation + negative boundaryization certificate.**

There is a clean one-parameter finite-arithmetic deformation of the Route118 selector divisor decomposition. It makes the Route123 identity
\[
D_R(y)+\widetilde D_R(y)=\nu_R(y)\log y
\]
into an exact complementary `q`/`m` derivative relation, and a genuine relative transport has first derivative
\[
D_R(y)-\widetilde D_R(y)=2D_R(y)-\nu_R(y)\log y.
\]
However, this does **not** convert the zeroth-order fixed-\(N\) hard packet into an integral supported only on the Route123 one-toggle boundary. The first exact obstruction is the Route121 support gap itself: on every selector-retained fiber, the divisor expansion has only the atom \(q=1\). Any divisor-weight deformation either leaves that atom in the endpoint or, if it moves/removes it, puts the same atom into the path derivative. This is an exact algebraic no-go, not a norm estimate.

No external theorem is used. Goldbach remains **OPEN**.

---

## 1. Setup

Use the current Route118 notation
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s\mid q,\ s\le R}\mu(s),
\]
so
\[
\nu_R(y)=\sum_{qm=y}c_R(q)\mu(m).
\tag{312.1}
\]
Route121 gives the exact support-gap consequence
\[
\boxed{
s_R(y)\le R,\ q\mid y,\ c_R(q)\ne0\quad\Longrightarrow\quad q=1.}
\tag{312.2}
\]
Route123 defines
\[
D_R(y)=\sum_{qm=y}c_R(q)\mu(m)\log q,
\qquad
\widetilde D_R(y)=\sum_{qm=y}c_R(q)\mu(m)\log m,
\tag{312.3}
\]
and proves
\[
D_R+\widetilde D_R=\nu_R\log y,
\tag{312.4}
\]
with
\[
D_R(y)=0\quad(s_R(y)\le R),
\qquad
D_R(y)\ne0\Longrightarrow R<s_R(y)\le R^2.
\tag{312.5}
\]

---

## 2. Exact complementary deformation

For every real or complex parameter \(t\), define the finite divisor sums
\[
\boxed{
A_t(y):=\sum_{qm=y}c_R(q)\mu(m)q^t,
}
\tag{312.6}
\]
and
\[
\boxed{
B_t(y):=\sum_{qm=y}c_R(q)\mu(m)m^t.
}
\tag{312.7}
\]
There is no convergence issue: for fixed \(y\) these are finite exponential polynomials in \(t\). At parameter zero,
\[
A_0(y)=B_0(y)=\nu_R(y).
\tag{312.8}
\]
Because \(qm=y\), the two gauges are exactly complementary:
\[
\boxed{B_t(y)=y^tA_{-t}(y).}
\tag{312.9}
\]
Differentiating the finite sums at \(t=0\),
\[
A'_0(y)=D_R(y),
\qquad
B'_0(y)=\widetilde D_R(y).
\tag{312.10}
\]
Thus Route123's first-log identity is precisely the infinitesimal form of (312.9):
\[
\boxed{A'_0(y)+B'_0(y)=\nu_R(y)\log y.}
\tag{312.11}
\]
This is exact finite arithmetic, not a Taylor replacement for the Route118 Type-II kernel.

### Genuine q/m transport

The deformation that literally transfers exponent between the complementary factors is
\[
\boxed{
T_t(y):=\sum_{qm=y}c_R(q)\mu(m)\left(\frac qm\right)^t.
}
\tag{312.12}
\]
It satisfies the exact identities
\[
T_0=\nu_R,
\qquad
T_t(y)=y^{-t}A_{2t}(y)=y^tB_{-2t}(y).
\tag{312.13}
\]
Hence
\[
\boxed{
T'_0(y)=D_R(y)-\widetilde D_R(y)
=2D_R(y)-\nu_R(y)\log y.
}
\tag{312.14}
\]

---

## 3. What the complementary derivative actually cancels

A symmetric first derivative does cancel every selector-excluded fiber. Define
\[
S_t(y):=\frac12(A_t(y)+B_t(y)).
\tag{312.15}
\]
Then \(S_0=\nu_R\) and
\[
\boxed{
S'_0(y)=\frac12\nu_R(y)\log y.
}
\tag{312.16}
\]
Therefore
\[
s_R(y)>R\quad\Longrightarrow\quad S'_0(y)=0.
\tag{312.17}
\]
So the desired excluded-share cancellation is real and exact.

But it is not boundaryization. For \(y>1\), (312.16) merely gives
\[
\boxed{
\nu_R(y)=\frac{2S'_0(y)}{\log y},
}
\tag{312.18}
\]
which is the original selector itself, now supported on the retained fibers. On those fibers Route123 gives \(D_R=0\), so the whole derivative is carried by the complementary \(m\)-log term:
\[
s_R(y)\le R
\quad\Longrightarrow\quad
D_R(y)=0,\qquad
\widetilde D_R(y)=\mu(y)\log y.
\tag{312.19}
\]
Thus the cancellation of excluded shares does not move the hard mass to the one-toggle boundary; it leaves the hard selector on its original support.

For the genuine relative transport, (312.14) gives the complementary failure in the opposite direction:
\[
\begin{cases}
T'_0(y)=2D_R(y),& s_R(y)>R,\\[1mm]
T'_0(y)=-\mu(y)\log y,& s_R(y)\le R.
\end{cases}
\tag{312.20}
\]
On excluded fibers the first derivative is Route123-boundary-supported, but on retained fibers the entire \(q=1\) hard atom appears explicitly in the derivative.

---

## 4. Exact retained-fiber rigidity

From (312.2), on every retained fiber \(s_R(y)\le R\), the only divisor with nonzero selector coefficient is \(q=1\). Therefore for **every** parameter \(t\), not merely infinitesimally,
\[
\boxed{
A_t(y)=\mu(y),
\qquad
B_t(y)=\mu(y)y^t,
\qquad
T_t(y)=\mu(y)y^{-t}.
}
\tag{312.21}
\]
This is the decisive exact rigidity.

The q-gauge derivative \(A'_0=D_R\) is beautifully boundaryized, but the whole q-gauge path is constant on the hard retained support. The deformation has nowhere to move the retained mass because there is no nonzero \(q>1\) divisor term on that fiber.

---

## 5. Exact integral test

Since the sums are finite, the fundamental theorem of calculus gives, for every finite real \(\tau\),
\[
\boxed{
\nu_R(y)=A_\tau(y)-\int_0^\tau A'_t(y)\,dt.
}
\tag{312.22}
\]
This looks like a candidate boundary-integral identity. But (312.21) resolves it exactly.

### Retained fibers

If \(s_R(y)\le R\), then
\[
A_\tau(y)=\mu(y),
\qquad
A'_t(y)=0\quad\text{for every }t,
\tag{312.23}
\]
so (312.22) is simply
\[
\mu(y)=\mu(y)-0.
\tag{312.24}
\]
The full hard atom remains in the endpoint; none of it is represented by a boundary-supported integral.

### Excluded fibers

If \(s_R(y)>R\), then \(A_0(y)=\nu_R(y)=0\), so
\[
A_\tau(y)=\int_0^\tau A'_t(y)\,dt.
\tag{312.25}
\]
This is cancellation internal to the excluded fiber. It does not transfer mass from a retained \(q=1\) share to the Route123 boundary.

### Relative transport

For \(T_t\),
\[
\nu_R(y)=T_\tau(y)-\int_0^\tau T'_t(y)\,dt.
\tag{312.26}
\]
On a retained fiber, (312.21) makes this
\[
\boxed{
\mu(y)=\mu(y)y^{-\tau}+\mu(y)(1-y^{-\tau}).
}
\tag{312.27}
\]
Thus a transport that actually changes the retained endpoint simply moves the same \(q=1\) hard atom into the path integral. At \(\tau=1\), the integral contribution is exactly
\[
\mu(y)(1-1/y),
\tag{312.28}
\]
pointwise on every retained fiber. It is not supported on \(R<s_R(y)\le R^2\).

So the exact integral experiment fails for a structural reason, not because a numerical estimate is weak.

---

## 6. Infinitesimal q/m rigidity lemma

A useful generalization is the following.

### Lemma G312-A
Let \(a(t),b(t)\) be \(C^1\) with \(a(0)=b(0)=0\), and set
\[
F_t(y)=\sum_{qm=y}c_R(q)\mu(m)q^{a(t)}m^{b(t)}.
\tag{312.29}
\]
Then
\[
\boxed{
F'_0(y)
=(a'(0)-b'(0))D_R(y)
+b'(0)\nu_R(y)\log y.
}
\tag{312.30}
\]

**Proof.** Differentiate the finite sum and substitute
\(\widetilde D_R=\nu_R\log y-D_R\). \(\square\)

Consequences:

- To algebraically cancel the Route123 \(D_R\)-term on selector-excluded fibers, the relative first-order motion must vanish: \(a'(0)=b'(0)\). Then
  \[
  F'_0=a'(0)\nu_R\log y,
  \]
  which is the retained selector, not the boundary.
- To make the derivative vanish on retained fibers while allowing a nonzero first-order deformation, one must take \(b'(0)=0\); then
  \[
  F'_0=a'(0)D_R,
  \]
  which is precisely the q-only Route123 boundary direction. It leaves the retained q=1 atom fixed.

There is therefore no first-order exponent-transfer direction that both removes selector-excluded shares and turns the retained zeroth-order packet into the Route123 boundary.

---

## 7. General pinned-atom no-go

The obstruction is not special to power weights.

### Theorem G312-B — pinned selector atom
Let \(I\) be an interval containing \(0\), and let \(K_t(q,m)\) be any \(C^1\) family of finite divisor weights with
\[
K_0(q,m)=1.
\]
Define
\[
F_t(y):=\sum_{qm=y}c_R(q)\mu(m)K_t(q,m).
\tag{312.31}
\]
Then for every selector-retained fiber \(s_R(y)\le R\),
\[
\boxed{F_t(y)=\mu(y)K_t(1,y).}
\tag{312.32}
\]

Hence exactly one of the following occurs:

1. **Boundary-supported path derivative.** If \(\partial_tF_t(y)=0\) on every retained fiber for all \(t\in[0,\tau]\), then
   \[
   F_\tau(y)=F_0(y)=\nu_R(y)
   \]
   on every retained fiber. The endpoint still contains the complete hard q=1 atom.
2. **Endpoint removes/moves the retained atom.** If \(F_\tau(y)\ne\nu_R(y)\) on a retained fiber, then
   \[
   \int_0^\tau \partial_tF_t(y)\,dt
   =F_\tau(y)-\nu_R(y)
   \]
   is nonzero on that same retained fiber. The path integral therefore contains a q=1 retained contribution and is not supported solely on the selector-excluded boundary.

This proves that a divisor-weight deformation **alone** cannot represent the zeroth-order retained selector packet as an endpoint plus an integral supported only on excluded/one-toggle fibers.

This theorem does not rule out a genuinely new nonlocal transformation that changes the arithmetic family itself rather than merely reweighting the existing divisor terms.

---

## 8. Fixed-N packet audit

After expanding \(\Lambda=\mu*\log\), the centered selector packet is exactly
\[
\boxed{
\mathcal P_R(N)=
\sum_{dk+y=N}\mu(d)\nu_R(y)\log k.
}
\tag{312.33}
\]
All G312 deformations are applied share-by-share with the prescribed even \(N\) fixed. No target average is introduced.

For the q-gauge define
\[
\mathcal A_t(N)=
\sum_{dk+y=N}\mu(d)\log k\,A_t(y).
\tag{312.34}
\]
Using (312.21), exactly
\[
\boxed{
\mathcal A_t(N)
=\mathcal P_R(N)
+\sum_{dk+y=N\atop s_R(y)>R}
\mu(d)\log k\,A_t(y).
}
\tag{312.35}
\]
Thus the original hard packet is an invariant summand of the entire q-gauge path. The exact integral identity for \(\mathcal A_t\) only cancels the added excluded-share deformation between the endpoint and the integral.

For the relative transport, the retained part becomes
\[
\sum_{dk+y=N\atop s_R(y)\le R}
\mu(d)\mu(y)y^{-t}\log k,
\tag{312.36}
\]
whose derivative is
\[
-\sum_{dk+y=N\atop s_R(y)\le R}
\mu(d)\mu(y)y^{-t}(\log y)(\log k).
\tag{312.37}
\]
This is still an every-target fixed-\(N\) two-Möbius correlation. The artificial parameter \(t\) supplies only a smooth positive weight; it creates no new arithmetic averaging variable. Ordinary q- or k-localization would still expose Route126's q=1 / k=2 atom.

The desired theorem scale remains \(o(N/\log N)\). G312 supplies no estimate of that size; it identifies why this exact deformation does not reduce the theorem interface.

### Endpoint y=1

The identities involving division by \(\log y\) exclude \(y=1\). Its contribution to (312.33) is exactly
\[
\sum_{dk=N-1}\mu(d)\log k=\Lambda(N-1),
\]
so it is at most \(\log N=o(N/\log N)\). The derivative identities themselves are valid at \(y=1\), where all log moments are zero.

---

## 9. Exact checker

`outputs/G312/CHECKER.py` is a dependency-free exact checker. It represents logarithmic identities by integer coefficient vectors in the basis \(\{\log p\}\), so no floating-point comparison is used.

It verifies for \(R\in\{3,5,7,10,13\}\), \(1\le y\le1500\):

- \(c_R*\mu=\nu_R\);
- the support gap \(c_R(q)=0\) for \(2\le q\le R\);
- \(D_R+\widetilde D_R=\nu_R\log y\) exactly;
- \(D_R\ne0\Rightarrow R<s_R(y)\le R^2\);
- the retained-fiber q=1 pinning;
- \(B_t=y^tA_{-t}\) and \(T_t=y^{-t}A_{2t}\) for integer \(t=-2,-1,0,1,2\) using exact rational arithmetic.

Run result:

`exact checks passed: fibers=7500, D-nonzero fibers=1128`

The checker is only a bug detector; Lemma G312-A and Theorem G312-B are proved algebraically above.

---

## 10. External-theorem ledger

**None.** G312 uses only the certified project identities in current parent Routes118, 121 and 123 and finite algebra. No literature theorem, Cauchy/BDH estimate, large sieve, target average, primitive-character reduction, or asymptotic input is invoked.

---

## Reusable conclusion

The useful exact interface is:

\[
\boxed{
A_t(y)=\sum_{qm=y}c_R(q)\mu(m)q^t,
\quad
B_t(y)=y^tA_{-t}(y),
\quad
T_t(y)=y^{-t}A_{2t}(y).
}
\]

Its first derivatives recover the Route123 q-log and complementary m-log moments exactly. But Route121 pins the entire retained selector to q=1 for every parameter. Consequently:

> **Any exact deformation that only reweights the existing selector divisors cannot turn the zeroth-order fixed-target hard packet into a pure Route123 boundary integral. If the derivative is boundary-supported, the q=1 hard atom stays in the endpoint; if the endpoint moves the hard atom, the path derivative contains that same q=1 hard atom.**

A viable H3/H4 continuation must therefore do more than deform q/m weights: it must introduce a genuinely new arithmetic averaging family or an exact nonlocal operation that couples different additive shares before the q=1 pinning is applied.

## Goldbach

**OPEN.**
