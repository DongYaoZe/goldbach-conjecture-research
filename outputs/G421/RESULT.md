# G421 RESULT — exact e=1 ultra-short complete-packet attack

Date: 2026-08-30
Durable child: `goldbach-g421-260830`
Logical session: `s_78b62b6c5c03ffefc6000e59`

## Verdict

**PARTIAL POSITIVE REDUCTION + EXACT NO-GO. Goldbach remains OPEN.**

For the Route171/G409 physical `e=1` ultra-short representation sector, choose once and for all a fixed `epsilon in (0,1)` and put
\[
L:=\log N,\qquad R:=\exp((\log\log(3N))^3),\qquad
V_*:=\exp((\log\log N)^{2+\epsilon}).
\]
Then eventually
\[
V_*<\sqrt R.
\]
The raw representation sector is
\[
q=pvh,
\qquad p\text{ prime},\quad \sqrt R<p\le R,
\qquad R/p<v<V_*,
\qquad \mu(v)\ne0,
\qquad P^+(h)\le R,
\tag{0.1}
\]
with coefficient `(log p) mu(v)`. Since `v<V_*<sqrt R`, `(p,v)=1` is automatic. The sector selection depends only on raw physical variables and is stable under completing the `d,k` convolution.

The main conclusions are:

1. **The physical q-coefficient can be reconstructed exactly.** If `omega_U(q)` denotes the full `e=1` ultra coefficient after combining all nonunique pivotal representations with the same physical `q`, then
   \[
   \boxed{
   \omega_U(q)=1_{P^+(q)\le R}
   \sum_{\substack{p\mid q\\ \sqrt R<p\le R}}(\log p)
   \sum_{\substack{v\mid \operatorname{rad}(q)/p\\R/p<v<V_*}}
   \mu(v).
   }
   \tag{0.2}
   \]
   No uniqueness of `(p,v,h)` is assumed.

2. **The high-q completion defect is arbitrary-log negligible**, so after increasing the already-allowed Route127 cutoff constant one may extend the `h`-sum to all `R`-smooth `h` at a cost `O_A(NL^{-A})` for every fixed `A`.

3. **The whole completed noncoprime-q subpacket is arbitrary-log negligible.** For
   \[
   S_q(N):=\sum_{m<N/q}\mu(m)\Lambda(N-qm),
   \]
   if `(q,N)>1`, then either `S_q(N)=0` exactly or `|S_q(N)|<=L`. Since `q<=Q_\partial=N^{o(1)}` and `|omega_U(q)|=N^{o(1)}`, the aggregate over `(q,N)>1` is `N^{o(1)}=O_A(NL^{-A})` for every fixed `A`.

4. **Proper prime powers are also power-saving after q-aggregation.** Their total contribution is `N^{1/2+o(1)}`. Thus the live completed packet may be restricted to `(q,N)=1` and genuine primes `N-qm`.

5. **The apparent q-average is rank-one after exact divisor completion.** Define
   \[
   h_R(h):=1_{P^+(h)\le R}
   \]
   and the raw ultra boundary coefficient
   \[
   a_U(u):=
   \sum_{\substack{u=pv\\ \sqrt R<p\le R\\R/p<v<V_*}}
   (\log p)\mu(v).
   \tag{0.3}
   \]
   Then exactly
   \[
   \omega_U=a_U*h_R.
   \tag{0.4}
   \]
   Since
   \[
   \boxed{(h_R*\mu)(t)=\mu(t)1_{P^-(t)>R},}
   \tag{0.5}
   \]
   the divisor-fiber coefficient
   \[
   \eta_U:=\omega_U*\mu
   \]
   collapses to
   \[
   \eta_U=a_U*(h_R*\mu).
   \tag{0.6}
   \]
   Therefore the supposed two-dimensional `(q,m)` family has become one coefficient on the gap `y=qm`.

6. **That collapsed coefficient has an exact unique-pivot formula.** Let `u_R(y)` be the full `R`-smooth prime-power part of `y`. Then `eta_U(y)` is nonzero only when `y` is squarefree and
   \[
   u_R(y)=pv,
   \qquad R/p<v<V_*,
   \qquad p>\sqrt R.
   \tag{0.7}
   \]
   Because `V_*<sqrt R`, such a pivot `p` is unique. In that case
   \[
   \boxed{\eta_U(y)=-\mu(y)\log p.}
   \tag{0.8}
   \]
   Hence, after the harmless high-q tail,
   \[
   \boxed{
   \sum_q\omega_U(q)S_q(N)
   =-\sum_{y<N}\mu(y)\Lambda(N-y)W_U(y)
   +O_A(NL^{-A}),
   }
   \tag{0.9}
   \]
   where `W_U(y)=log p` on the unique-pivot fibers (0.7) and `0` otherwise.

7. Formula (0.9) is the **first exact no-go**. Full divisor completion does not produce a new independent averaging variable. It returns a fixed-target reflected prime--Möbius correlation, now with a very explicit multiplicative boundary selector. This is Route107-type obstruction geometry, not a theorem currently supplied by Möbius BV, ordinary circle-method Fourier bounds, or known averaged shifted-prime results.

8. The exact weakest remaining theorem is therefore **one signed aggregate theorem**, not pointwise Chowla for every `q`. At the Route123 derivative scale it is enough to prove
   \[
   \boxed{
   \mathcal U(N):=
   \sum_{\substack{q\le Q_\partial\\(q,N)=1}}
   \omega_U(q)
   \sum_{m<N/q}\mu(m)\Lambda(N-qm)
   =o(N).
   }
   \tag{0.10}
   \]
   Equivalently, by (0.9), one may prove
   \[
   \boxed{
   \sum_{y<N}\mu(y)\Lambda(N-y)W_U(y)=o(N).
   }
   \tag{0.11}
   \]
   An arbitrary-log or fixed power-saving estimate would of course be stronger and would robustly delete the H4 ultra packet.

A genuine positive theorem was nevertheless obtained: the entire completed `(q,N)>1` packet is arbitrary-log negligible, and proper prime powers are power-saving. The unresolved part is the coprime genuine-prime aggregate (0.10)/(0.11).

---

## 1. Exact pivotal decomposition from `c_R(q) log q`

Route118 gives, for `R`-smooth `q`,
\[
c_R(q)=\sum_{\substack{s\mid q\\s\le R}}\mu(s).
\tag{1.1}
\]
Fix any prime `p|q`. Split squarefree divisors `s` according to whether `p|s`. Writing `s=v` in the first class and `s=pv` in the second,
\[
\begin{aligned}
c_R(q)
&=\sum_{\substack{v\mid q\\p\nmid v\\v\le R}}\mu(v)
 -\sum_{\substack{v\mid q\\p\nmid v\\pv\le R}}\mu(v)\\
&=\boxed{
\sum_{\substack{v\mid q\\p\nmid v\\R/p<v\le R}}\mu(v).
}
\end{aligned}
\tag{1.2}
\]
This proves the pivotal threshold identity directly; the lower endpoint is strict and the upper endpoint is closed.

Also
\[
\log q=\sum_{p\mid q}\nu_p(q)\log p
=\sum_{p\mid q}\sum_{e=1}^{\nu_p(q)}\log p.
\tag{1.3}
\]
Multiplying (1.2) by (1.3) and writing
\[
h=q/(p^e v)
\]
gives the exact raw pivotal expansion
\[
\boxed{
c_R(q)\log q
=\sum_{\substack{p^e v h=q\\e\ge1\\R/p<v\le R\\(p,v)=1}}
(\log p)\mu(v).}
\tag{1.4}
\]
Here `h` is automatically `R`-smooth when `q` is. Different `(p,e,v,h)` may produce the same `q`; (1.4) already includes all such multiplicity.

Restricting (1.4) to `e=1` and `v<V_*` gives (0.2). Because `v<V_*<sqrt R` and `pv>R`, the condition `p>sqrt R` follows automatically, but it is retained to match Route171's physical description.

### Finite exact audit

A dependency-free checker with toy parameters `R=30`, all `R`-smooth `q<=500`, represented logarithms symbolically by their prime basis, verified (1.4) with zero failures.

---

## 2. Reciprocal coefficient ledgers and completion defects

The ultra representation is much smaller than the full pivotal family, and all required restoration costs are only fixed powers of `loglog N`.

Ignoring restrictions only enlarges the absolute reciprocal mass:
\[
\begin{aligned}
\sum_q\frac{|\omega_U(q)|}{q}
&\le
\sum_{\sqrt R<p\le R}\frac{\log p}{p}
\sum_{v<V_*}\frac{|\mu(v)|}{v}
\sum_{P^+(h)\le R}\frac1h\\
&\ll (\log R)^2\log V_*.
\end{aligned}
\tag{2.1}
\]
No prime number theorem is needed for this upper bound; crude harmonic estimates suffice.

Similarly, using `tau(abc)<=tau(a)tau(b)tau(c)`,
\[
\boxed{
\sum_q\frac{|\omega_U(q)|\tau(q)}q
\ll (\log R)^3(\log V_*)^2.
}
\tag{2.2}
\]
Indeed
\[
\sum_{P^+(h)\le R}\frac{\tau(h)}h
=\prod_{\ell\le R}(1-1/\ell)^{-2}\ll(\log R)^2,
\tag{2.3}
\]
and the squarefree `v` Euler product contributes `O((log V_*)^2)`.

### 2.1 High-q tail

The complete affine packet obeys the exact counting bound
\[
|S_q(N)|\le \frac{NL}{q}.
\tag{2.4}
\]
For `T>=1` and any `sigma>0`, Rankin gives
\[
\sum_{\substack{h>T\\P^+(h)\le R}}\frac1h
\le T^{-\sigma}
\prod_{\ell\le R}(1-\ell^{-1+\sigma})^{-1}.
\tag{2.5}
\]
Taking `sigma=1/(2 log(2R))` makes the Euler product `(log R)^{O(1)}`. Since `pv<=RV_*`, if
\[
Q_A:=R\exp(C_A\log(2R)\log L)
=\exp(O_A((\log\log N)^4)),
\tag{2.6}
\]
then `Q_A/(pv)` has Rankin exponent `>>_A log L`. Combining (2.1), (2.4), and (2.5), with `C_A` sufficiently large,
\[
\boxed{
\sum_{q>Q_A}\omega_U(q)S_q(N)=O_A(NL^{-A}).
}
\tag{2.7}
\]
Thus extending `h` to the full `R`-smooth semigroup creates no dangerous completion face.

### 2.2 Type-I subtraction

The Route127 actual-modulus proof applies verbatim to `omega_U`, because it only needs the all-residue maximal Möbius BV theorem plus a reciprocal `tau(q)` ledger, and (2.2) is more than sufficient.

For fixed `(q,d)`, put
\[
a=d/(d,q),\qquad X_q=N/q.
\]
Murty--Vatwani Proposition 3 (journal p.115, citing Siebert--Wolke Corollary 1) states that for every final exponent `A` there is `B=B(A)` with
\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{r\bmod a}\max_{Y\le X}
\left|\sum_{\substack{n\le Y\\n\equiv r\pmod a}}\mu(n)\right|
\ll_A X(\log X)^{-A}.
\tag{2.8}
\]
The maximum is over all residue classes, not only reduced residues. Abel summation handles `log k`.

Therefore the ultra Type-I part with
\[
\frac d{(d,q)}\le \sqrt{N/q}(\log(N/q))^{-B}
\tag{2.9}
\]
is `O_A(NL^{-A})` after restoring `omega_U`.

Since the `U` selection is physical and independent of `(d,k,m)`, one has the exact signed identity
\[
\boxed{
\mathcal T_U^{II}=\mathcal T_U^{full}-\mathcal T_U^{I},
}
\tag{2.10}
\]
with the same `omega_U`. Thus completing `d,k` is legal here; no Route107-style sector-instability defect occurs at this step.

---

## 3. Positive theorem: every noncoprime physical slope is negligible

This is an exact gain specific to the **completed** packet.

### Proposition G421.A

Let
\[
S_q(N)=\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]
If `g=(q,N)>1`, then:

- if `g` has at least two distinct prime divisors, `S_q(N)=0` exactly;
- if `rad(g)=r` is a single prime, then
  \[
  \boxed{|S_q(N)|\le \log N.}
  \tag{3.1}
  \]

#### Proof

For every term, `n=N-qm` is divisible by `g`.

If `g` contains two distinct primes, then `n` contains two distinct prime divisors, hence cannot be a prime power. Therefore `Lambda(n)=0`.

If `rad(g)=r`, a nonzero von Mangoldt term forces
\[
n=r^j.
\]
There are at most `log N/log r` possible exponents and every nonzero term has weight `log r`, so the total absolute weight is at most `log N`. This proves (3.1). `QED`

### Corollary G421.A1

For `q<=Q_A`,
\[
|\omega_U(q)|\le (\log q)\tau(q)=N^{o(1)},
\tag{3.2}
\]
and `Q_A=exp(O_A((loglog N)^4))=N^{o(1)}`. Hence
\[
\boxed{
\sum_{\substack{q\le Q_A\\(q,N)>1}}
\omega_U(q)S_q(N)
=O_A(NL^{-A})
}
\tag{3.3}
\]
for every fixed `A`, simply because the left side is at most `Q_A^{1+o(1)}L=N^{o(1)}`.

This removes **all noncoprime physical q-slopes**, uniformly for adversarial fixed even `N`. It is stronger than merely deleting the `q|N` layer (which is identically zero because every live `q` has at least two distinct prime factors: `rad(q)>R>=P^+(q)`).

---

## 4. Proper prime powers are a power-saving face

Write `Lambda=Lambda_pr+Lambda_pp`, where `Lambda_pp` is supported on `r^j`, `j>=2`. Crude counting gives
\[
\sum_{r^j<N,\ j\ge2}\log r\ll N^{1/2}\log N.
\tag{4.1}
\]
For each `q`, the proper-power contribution is bounded by the right side, and summing over `q<=Q_A` with `|omega_U(q)|=N^{o(1)}` gives
\[
\boxed{
\sum_{q\le Q_A}\omega_U(q)
\sum_{m<N/q}\mu(m)\Lambda_{pp}(N-qm)
\ll N^{1/2+o(1)}.
}
\tag{4.2}
\]
Thus the live packet may be taken over genuine primes.

Combining (3.3) and (4.2), the only serious completed sector is
\[
\boxed{
\sum_{\substack{q\le Q_A\\(q,N)=1}}
\omega_U(q)
\sum_{\substack{m<N/q\\N-qm\ \mathrm{prime}}}
\mu(m)\log(N-qm).
}
\tag{4.3}
\]

---

## 5. Exact rank-one collapse of the signed q-family

The task specifically asks whether the signed q-family contains extra averaging not present in pointwise prime--Möbius Chowla. For the complete packet the answer is exact: **the q-family is a divisor parameterization of one gap variable.**

Define
\[
h_R(h)=1_{P^+(h)\le R}
\]
and `a_U` by (0.3). The representation `q=pvh` gives
\[
\boxed{\omega_U=a_U*h_R.}
\tag{5.1}
\]
Now set `y=qm`. Then
\[
\begin{aligned}
\sum_q\omega_U(q)S_q(N)
&=\sum_{q,m}\omega_U(q)\mu(m)\Lambda(N-qm)\\
&=\sum_{y<N}\Lambda(N-y)
\sum_{q\mid y}\omega_U(q)\mu(y/q)\\
&=\sum_{y<N}\Lambda(N-y)(\omega_U*\mu)(y).
\end{aligned}
\tag{5.2}
\]
This is a rank-one lattice collapse: after `y=qm`, the variables `q` and `m` are not independent averaging directions.

### 5.1 Exact evaluation of `h_R*mu`

Both `h_R` and `mu` are multiplicative. For a prime `ell<=R`,
\[
(h_R*\mu)(\ell^a)=1-1=0\qquad(a\ge1).
\]
For `ell>R`,
\[
(h_R*\mu)(\ell)=-1,
\qquad
(h_R*\mu)(\ell^a)=0\quad(a\ge2).
\]
Therefore
\[
\boxed{
(h_R*\mu)(t)=\mu(t)1_{P^-(t)>R}.
}
\tag{5.3}
\]
Hence
\[
\boxed{
\eta_U:=\omega_U*\mu=a_U*r_R,
\qquad r_R(t):=\mu(t)1_{P^-(t)>R}.
}
\tag{5.4}
\]

### 5.2 Unique-pivot form

Suppose a term in `(a_U*r_R)(y)` is nonzero. Since `r_R(y/u)` has no prime `<=R`, the factor `u` must contain the **entire** `R`-smooth prime-power part of `y`. But `a_U(u)` is supported on squarefree `u=pv`. Therefore the full `R`-smooth part of `y` must itself be squarefree and equal to `pv`.

Moreover if two distinct primes `p_1,p_2>sqrt R` could both serve as pivots, then for the first pivot
\[
u/p_1\ge p_2>\sqrt R>V_*,
\]
contradicting `u/p_1<V_*`. Thus the pivot is unique.

For that unique factorization `u=pv`,
\[
\mu(u)=-\mu(v),
\]
and the rough complement is coprime to `u`, so
\[
\eta_U(y)
=(\log p)\mu(v)\mu(y/u)
=-\mu(y)\log p.
\tag{5.5}
\]
This proves (0.8) and (0.9).

### Exact finite audit

For toy parameters `R=30`, `V_*=5`, the checker constructed `omega_U(q)` symbolically and then `eta_U=omega_U*mu` for all `y<=600`. It found

```text
nonzero omega count 104
nonzero eta count 10
eta collapse failures 0
```

The dramatic `104 -> 10` collapse is only a finite illustration; the proof above is exact for all `N`.

---

## 6. Exact cancellation exists, but not enough: no universal q-annihilation

The divisor completion cancels every representation whose chosen `pv` is not the full `R`-smooth part of the gap. However `omega_U(q)` itself is not identically zero.

For large `R`, choose a prime `p` with
\[
R/2<p<R
\]
(Bertrand/PNT gives such a prime), and take
\[
q=2p.
\]
Since `V_*>2`, the only ultra pivot is `p` with `v=2`, `h=1`, so
\[
\boxed{\omega_U(2p)=-\log p\ne0.}
\tag{6.1}
\]
The toy checker exhibited

```text
q=34,38,46,58
```
for `R=30`, with coefficients `-log 17`, `-log 19`, `-log 23`, `-log 29`.

Thus there is no exact algebraic annihilation of the whole physical q-family. Any further gain must be analytic and genuinely aggregate.

---

## 7. Hostile tests of the proposed analytic mechanisms

### 7.1 Möbius BV after swapping variables

Expanding `Lambda` in the completed packet gives
\[
\sum_{u}\!a_U(u)
\sum_{t}\mu(t)1_{P^-(t)>R}
\sum_{dk=N-ut}\mu(d)\log k.
\tag{7.1}
\]
For fixed `(u,d)`, the free `t` variable lies in one residue class modulo
\[
\frac d{(d,u)}.
\]
The Murty--Vatwani/Siebert--Wolke theorem deletes exactly the square-root actual-modulus range (2.9). That is the Route127 Type-I piece already subtracted.

Beyond
\[
d/(d,u)>\sqrt{N/u}\,L^{-B},
\]
the same theorem has no hypothesis covering the modulus. Summing the ultra `u`-family first would require a new **weighted beyond-square-root Möbius progression theorem**; ordinary BV does not gain from the special sign `a_U(u)`.

**Verdict:** useful only for the already-certified Type-I piece; no new Type-II saving.

### 7.2 Divisor completion

This is the strongest exact transformation, but it yields (0.9), namely
\[
-\sum_{y<N}\mu(y)\Lambda(N-y)W_U(y).
\]
Thus full completion converts the special q-family into a fixed-target prime--Möbius correlation with a multiplicative boundary selector. It does not produce a new free variable.

If one subsequently fills in complementary pivotal sectors, these boundary selectors recombine into the Route123 first derivative coefficient; completing still further is precisely the Route107 no-free-lunch geometry in which the centered fixed-target prime--Möbius obstruction reappears.

**Verdict:** exact structural clarification, not closure.

### 7.3 Fourier / circle method

From (5.4),
\[
\widehat\eta_U(\alpha)
=\sum_u a_U(u)
\sum_{t\le N/u}\mu(t)1_{P^-(t)>R}e(ut\alpha).
\tag{7.2}
\]
Even granting arbitrary-log **linear** Fourier cancellation for the inner rough-Möbius sum, the natural bound is still of shape
\[
\sup_\alpha|\widehat\eta_U(\alpha)|
\ll_A NL^{-A}.
\tag{7.3}
\]
Coefficient extraction against `Lambda` then needs an `L^1` norm of the prime exponential sum. Parseval only gives
\[
\int_0^1|\widehat\Lambda(\alpha)|\,d\alpha
\le
\left(\sum_{n\le N}\Lambda(n)^2\right)^{1/2}
\ll (NL)^{1/2},
\tag{7.4}
\]
so (7.3) yields `N^{3/2}L^{-A+1/2}`, not an `N`-scale bound. No fixed logarithmic exponent can pay the missing `N^{1/2}`.

Reversing the roles on minor arcs has the same norm defect. A successful circle argument would need a genuinely bilinear prime--Möbius estimate, not merely separate Fourier uniformity of the two sequences.

**Verdict:** linear Fourier cancellation is quantitatively insufficient.

### 7.4 Dispersion / Cauchy in q

Cauchy before preserving the Möbius sign produces second moments containing
\[
\sum_q\sum_{m_1,m_2}
\mu(m_1)\mu(m_2)
\Lambda(N-qm_1)\Lambda(N-qm_2).
\tag{7.5}
\]
The diagonal `m_1=m_2` is nonnegative, while the off-diagonal requires cancellation in the two Möbius signs. If those signs are discarded to access a positive sieve/BDH bound, the off-diagonal becomes a family of two-prime linear-form counts of its natural `N^2` scale (up to logs). The resulting Cauchy estimate gives no arbitrary-log cancellation in the original `N`-scale scalar.

More conceptually, (5.2) shows why: all `(q,m)` points with the same product lie on one divisor fiber `qm=y`. Dispersion treating `q` as a free family before respecting this rank-one collapse risks counting a false extra dimension.

**Verdict:** no legal positive BDH/Cauchy shortcut; a new signed dispersion theorem would be needed.

### 7.5 Existing averaged shifted-prime theorems

Lichtman, *Averages of the Möbius function on shifted primes*, QJM 73 (2022), Theorem 1.1, proves cancellation after averaging **additive shifts** `h` in `mu(p+h)` over a sufficiently long shift family. His Theorem 1.3 likewise averages Möbius shifts in higher correlations.

Here the q-family is instead a divisor/dilation family
\[
N-p'=qm,
\]
and after exact recombination it becomes the single fixed-target selector (0.9). The q average is therefore not an additive-shift average to which Lichtman's theorem attaches.

The same source explicitly presents cancellation for each fixed shifted-prime Möbius correlation as conjectural. No current audited theorem located in this run directly proves (0.10) or (0.11).

---

## 8. The exact weakest new theorem

After removing, with proved estimates,

1. the high-q tail;
2. the Route127 Type-I range;
3. every `(q,N)>1` physical slope;
4. proper prime powers;

the H4 ultra-short complete packet is reduced to the coprime genuine-prime signed aggregate (4.3).

At the Route123 first-derivative scale, the weakest new theorem needed is:

### G421 target theorem
For every sufficiently large fixed even `N`,
\[
\boxed{
\sum_{\substack{q\le Q_\partial\\(q,N)=1}}
\omega_U(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm)
=o(N).
}
\tag{8.1}
\]

No pointwise estimate in `q` is requested. This preserves all cancellation across the exact physical coefficient `omega_U(q)`.

Equivalent gap-selector form:
\[
\boxed{
\sum_{y<N}\mu(y)\Lambda(N-y)W_U(y)=o(N),
}
\tag{8.2}
\]
up to the already-proved arbitrary-log/power-saving faces above.

If a parent route requires a stronger numerical margin, replace `o(N)` by `O_A(NL^{-A})` or any fixed power saving. The structural theorem interface remains exactly the same.

This is strictly weaker than demanding
\[
S_q(N)=o(N/q)
\]
for every individual `q`, but it is still a genuine fixed-target prime--Möbius theorem beyond currently audited machinery.

---

## 9. Reusable statements

### Proposition G421.A — exact physical ultra coefficient

For `V_*<sqrt R`, the `e=1`, `R/p<v<V_*` pivotal subfamily has physical coefficient (0.2). It is obtained by exact q-grouping; no pivotal uniqueness is assumed.

### Proposition G421.B — noncoprime completed slopes vanish/nearly vanish

If `(q,N)>1`, then `S_q(N)=0` when `gcd(q,N)` has at least two prime divisors, and `|S_q(N)|<=log N` otherwise. Hence every subpower q-family with `N^{o(1)}` coefficients has arbitrary-log-negligible noncoprime aggregate.

### Proposition G421.C — exact rank-one collapse

For the full `R`-smooth h-completion,
\[
\omega_U*\mu=a_U*(h_R*\mu),
\qquad
h_R*\mu=\mu\,1_{P^->R}.
\]
Thus the complete packet is exactly a fixed-target reflected correlation against `eta_U`; there is no independent q-average after the product `y=qm` is formed.

### Proposition G421.D — unique ultra boundary selector

Because `V_*<sqrt R`, `eta_U(y)` has at most one pivotal prime. It equals `-mu(y)log p` precisely when the full R-smooth part of `y` is the squarefree product `pv` with `R/p<v<V_*`, and is zero otherwise.

---

## 10. Status classification

- exact pivotal identity (1.4): **proved_lemma**;
- exact `omega_U(q)` reconstruction (0.2): **proved_lemma**;
- reciprocal/tau coefficient ledgers: **proved_lemma**;
- high-q ultra tail arbitrary-log negligible: **proved_lemma**;
- Route127 Type-I deletion for `omega_U`: **literature-dependent / inherited hostile-certified theorem, independently theorem-interface checked**;
- all `(q,N)>1` completed slopes arbitrary-log negligible: **proved_lemma**;
- proper prime powers `N^{1/2+o(1)}`: **proved_lemma**;
- exact `omega_U*mu` divisor-fiber collapse: **proved_lemma**;
- unique-pivot gap-selector formula: **proved_lemma**;
- universal exact cancellation of `omega_U`: **refuted** by the exact `q=2p` family;
- Fourier/circle using only separate linear cancellation closes the packet: **refuted by norm ledger**;
- ordinary Möbius BV beyond the Route127 square-root actual-modulus range: **not supplied by the cited theorem**;
- positive BDH/Cauchy after discarding Möbius signs: **not legal for the desired signed saving**;
- remaining aggregate theorem (8.1)/(8.2): **open**;
- Goldbach conjecture: **OPEN**.
