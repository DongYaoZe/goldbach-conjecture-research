# G391 RESULT — hostile end-to-end anatomy integration of Route153 plus the theorem-good-prime selector

Date: 2026-08-30
Durable child: `goldbach-g391-260830`

## Verdict

**Positive hostile anatomy-integration result for the primitive squarefree H5 root, with strict scope.**

The theorem-good-prime selector of Route154 survives an independent interface audit. Combined with the hostile-certified Route153 direct Fouvry–Shparlinski component, the certified Baker component, and the Fouvry–Shparlinski prime-only average used in Route143, it legitimately upgrades tagged-prime coverage to deletion of every primitive squarefree `u`-fiber containing at least one theorem-good prime divisor.

The upgrade does **not** cost a polynomial multiplicity factor and does **not** introduce forbidden outer-prime dependence into the Fouvry–Shparlinski Lemma 2.4 inner coefficient.

Let

\[
A=Q=N^{1/2},\qquad u\asymp N^\beta,
\qquad p\mid u,\qquad p\asymp N^\tau,
\]

and define

\[
a=3\beta-\frac32,
\qquad
b=\frac32-2\beta,
\]

plus

\[
c=12\beta-6,
\qquad
d=6\beta-\frac{11}{4},
\]

and, in the split direct-FS range,

\[
m_-=2-3\beta,
\qquad
m_+=4\beta-2.
\]

Away from fixed theorem-boundary collars, the **exact bad-prime scale sets** are:

| beta range | surviving prime exponents `tau` |
|---|---|
| `10/19 < beta < 15/28` | `tau <= a` |
| `15/28 < beta < 13/24` | `tau <= a` or `b <= tau <= c` |
| `13/24 < beta < 11/20` | `tau <= a` or `b <= tau <= d` |
| `11/20 < beta < 4/7` | `tau <= a` or `b <= tau <= beta` |
| `4/7 < beta < 7/12` | `tau <= a`, or `m_- <= tau <= m_+`, or `b <= tau <= beta` |

Every primitive squarefree `u` containing a prime divisor outside the relevant bad set is deleted by the selector-weighted certified tagged estimate.

This proves the first two claims requested by G391 in their correct fixed-margin sense:

1. for
   \[
   \frac{10}{19}<\beta<\frac{15}{28},
   \]
   every surviving primitive squarefree `u` obeys
   \[
   \boxed{P^+(u)\le N^{3\beta-3/2+o(1)}};
   \]

2. for
   \[
   \frac{15}{28}<\beta<\frac{13}{24},
   \]
   every survivor is either an all-tiny core or
   \[
   \boxed{u=pr,\qquad b\lesssim \log_N p\lesssim c,
   \qquad r\le N^{a+o(1)},}
   \]
   with **at most one** such medium survivor prime.

The classification extends exactly through `13/24 < beta < 7/12`; see Section 5 below.

This is an anatomy theorem only for the **primitive squarefree root** to which the certified tagged estimates attach. It does not close squareparts, `u=1`, every nonreduced gcd layer, or the whole H5 exterior. Goldbach remains **OPEN**.

---

## 1. Selector identity and exact theorem interface

Let `G` be a deterministic union of theorem-good prime cells. For squarefree `u>1`, put

\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]

For each prime divisor `p|u`, define

\[
\lambda_p(u)=
\begin{cases}
1_G(p)/\Omega_G(u),&\Omega_G(u)>0,\\
1/\omega(u),&\Omega_G(u)=0.
\end{cases}
\tag{1.1}
\]

Then

\[
\sum_{p\mid u}\lambda_p(u)=1.
\tag{1.2}
\]

On squarefree support,

\[
\kappa(u)=(\mu*\mu)(u)=(-2)^{\omega(u)},
\]

and hence for every `p|u`,

\[
\kappa(u)=-2\kappa(u/p).
\]

Therefore

\[
\boxed{
\kappa(u)
=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).
}
\tag{1.3}
\]

This identity is exact; it is not the logarithmic prime-peel identity and needs no `log p/log u` normalization.

Now suppose `p in G`, write `u=pr`, and use squarefreeness, so `p not\mid r`. Then

\[
\Omega_G(pr)=1+\Omega_G(r),
\]

and therefore

\[
\boxed{
\lambda_p(pr)=\frac1{1+\Omega_G(r)}.
}
\tag{1.4}
\]

Thus the residual coefficient becomes

\[
\boxed{
\beta_r
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)}.
}
\tag{1.5}
\]

It depends only on `r` and on the fixed deterministic good set `G`; it does **not** depend on the outer prime `p`, the modulus `q`, the Poisson frequency, or the primitive phase numerator. Moreover

\[
|\beta_r|\le |\kappa(r)|\le \tau(r)=r^{o(1)}.
\]

Primary Fouvry–Shparlinski Lemma 2.4 explicitly permits an arbitrary complex inner sequence controlled only by its sup norm. Hence (1.5) is a legal inner coefficient.

For the Baker and Route143 prime-only components the residual family is restored absolutely. The selector factor satisfies

\[
0<\frac1{1+\Omega_G(r)}\le1,
\]

so those tagged estimates only improve after selector insertion.

The selector therefore passes the decisive component-to-anatomy interface test.

---

## 2. Independently checked primary theorem inputs

### 2.1 Direct Fouvry–Shparlinski Lemma 2.4

Primary source:

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.

Printed p.295 states Lemma 2.4 for

\[
\mathfrak S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})
\right|,
\]

with arbitrary complex `beta_m`, `(a,q)=1`, and

\[
L,M\le q.
\]

Combining its third branch with Lemma 2.3 gives, at `L=P`, `M=R`,

\[
Q^{5/4}P^{1/2}R^{3/4}+QPR^{3/4}.
\tag{2.1}
\]

The two `N`-exponents are

\[
\frac58+\frac34\beta-\frac14\tau,
\qquad
\frac12+\frac34\beta+\frac14\tau,
\]

so this branch saves exactly when

\[
\boxed{3\beta-\frac32<\tau<2-3\beta.}
\tag{2.2}
\]

The second branch gives

\[
Q^{5/4}P^{3/4}R^{1/2}+QP^{3/4}R,
\tag{2.3}
\]

with exponents

\[
\frac58+\frac12\beta+\frac14\tau,
\qquad
\frac12+\beta-\frac14\tau,
\]

hence

\[
\boxed{4\beta-2<\tau<\frac32-2\beta.}
\tag{2.4}
\]

Inside these open windows, `P,R<Q` follows automatically with fixed margin.

### 2.2 Baker 2012 Theorem 2

Primary source:

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, Theorem 2, printed p.352.

It gives

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon
\]

for

\[
Q^{1/2}\le x\le2Q.
\]

Taking `x=P` and restoring `R=N^{\beta-\tau}` absolutely yields the two conditions

\[
\tau>5\beta-\frac94,
\qquad
\tau>12\beta-6,
\tag{2.5}
\]

inside the legal Baker prime window `1/4<=tau<=1/2`.

### 2.3 Fouvry–Shparlinski Theorem 3.3

The same 2011 primary paper, Theorem 3.3, printed p.301, gives

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon
\]

uniformly for

\[
1\le x\le Q^{3/2}.
\]

Restoring the residual `R` absolutely gives

\[
\tau>\frac52\beta-\frac78,
\qquad
\tau>6\beta-\frac{11}{4}.
\tag{2.6}
\]

Since `p|u` and `beta<7/12<3/4`, the source upper range `P<=Q^{3/2}=N^{3/4}` is automatic.

These three primary inputs reproduce the certified Route153/Baker/Route143 tagged-scale map without importing the later anatomy conclusion.

---

## 3. Exact tagged-good union and breakpoints

The relevant exact breakpoints are

\[
\frac{10}{19}<\frac{15}{28}<\frac{13}{24}<\frac{11}{20}<\frac47<\frac7{12}.
\]

The arithmetic equalities causing them are:

\[
b=5\beta-\frac94=12\beta-6
\quad\Longleftrightarrow\quad
\beta=\frac{15}{28},
\tag{3.1}
\]

\[
12\beta-6=6\beta-\frac{11}{4}=\frac12
\quad\Longleftrightarrow\quad
\beta=\frac{13}{24},
\tag{3.2}
\]

\[
6\beta-\frac{11}{4}=\beta
\quad\Longleftrightarrow\quad
\beta=\frac{11}{20},
\tag{3.3}
\]

and

\[
2-3\beta=4\beta-2
\quad\Longleftrightarrow\quad
\beta=\frac47.
\tag{3.4}
\]

The two direct-FS windows collapse at `beta=7/12`.

Combining the three theorem families gives the following **good-tag complements**:

### Regime I: `10/19 < beta < 15/28`

All prime scales

\[
\tau>a
\]

are theorem-good. Thus the bad set is

\[
\boxed{B_\beta=[0,a].}
\tag{3.5}
\]

### Regime II: `15/28 < beta < 13/24`

The bad set is

\[
\boxed{B_\beta=[0,a]\cup[b,c].}
\tag{3.6}
\]

### Regime III: `13/24 < beta < 11/20`

The bad set is

\[
\boxed{B_\beta=[0,a]\cup[b,d].}
\tag{3.7}
\]

### Regime IV: `11/20 < beta < 4/7`

The prime-only upper theorem no longer starts below the physical ceiling `tau=beta`; only the direct-FS medium interval remains. Hence

\[
\boxed{B_\beta=[0,a]\cup[b,\beta].}
\tag{3.8}
\]

### Regime V: `4/7 < beta < 7/12`

The two direct-FS windows separate. Their complement is

\[
\boxed{
B_\beta=[0,a]\cup[m_-,m_+]\cup[b,\beta].
}
\tag{3.9}
\]

In this regime one has the strict order

\[
\boxed{a<m_-<m_+<b<\beta.}
\tag{3.10}
\]

---

## 4. Why tagged coverage now deletes whole `u`-fibers

Let `G` be the deterministic union of all good dyadic prime cells in one fixed-margin beta box. Split squarefree `u` into

\[
\Omega_G(u)>0
\qquad\text{and}\qquad
\Omega_G(u)=0.
\]

On the first class, identity (1.3) assigns weight only to good prime divisors. Every bad tag of the same `u` receives selector weight zero. For each selected good prime the inner coefficient is exactly (1.5), which is legal for Route153 and harmless for the absolute-residual Baker/Route143 estimates.

Thus the complete `Omega_G(u)>0` class is power-saving after summing the `O(log N)` dyadic prime cells. The cell count is only polylogarithmic and is absorbed by the fixed power margin.

The only whole-`u` survivors satisfy

\[
\boxed{\Omega_G(u)=0,}
\]

i.e. **every prime divisor of `u` lies in the corresponding bad set `B_beta`**.

This is the component-to-anatomy upgrade that was unavailable to the raw logarithmic prime peel.

---

## 5. Exact whole-`u` survivor anatomy

All statements below are for squarefree `u\asymp N^beta` and fixed positive distance from the displayed beta and tau boundaries.

### 5.1 `10/19 < beta < 15/28`: ultra-smooth core only

Every surviving prime satisfies `tau<=a`. Hence

\[
\boxed{P^+(u)\le N^{a+o(1)}
=N^{3\beta-3/2+o(1)}.}
\tag{5.1}
\]

There is no second survivor scale.

### 5.2 `15/28 < beta < 13/24`: at most one medium survivor prime

Every prime is either tiny (`tau<=a`) or medium (`b<=tau<=c`). Since

\[
2b>\beta
\qquad(\beta<3/5),
\tag{5.2}
\]

there is at most one medium prime divisor.

If it exists, write `u=pr`. Then

\[
\log_N r=\beta-\tau\le\beta-b=a.
\tag{5.3}
\]

Thus every survivor is exactly one of:

1. an all-tiny core with `P^+(u)<=N^{a+o(1)}`;
2. one medium prime
   \[
   b\lesssim\log_N p\lesssim c
   \]
   times a residual
   \[
   r\le N^{a+o(1)},
   \]
   whose prime factors are all tiny.

This confirms the requested one-medium-prime claim.

### 5.3 `13/24 < beta < 11/20`: one upper survivor prime at most

The identical argument holds with the survivor collar `[b,d]`:

\[
\boxed{
u=pr,
\qquad b\lesssim\log_N p\lesssim d,
\qquad r\le N^{a+o(1)},
}
\tag{5.4}
\]

or `u` is all tiny. Again there is at most one non-tiny prime because `2b>beta`.

### 5.4 `11/20 < beta < 4/7`: one arbitrary upper survivor prime at most

Now the non-tiny bad interval is `[b,beta]`. Still

\[
2b>\beta,
\]

so a survivor is either all tiny or

\[
\boxed{
u=pr,
\qquad b\lesssim\log_N p\le\beta,
\qquad r\le N^{a+o(1)}.
}
\tag{5.5}

This includes the possibility `r=1` and `u` itself prime.

### 5.5 `4/7 < beta < 7/12`: finite four-shape classification

Call

- `T=[0,a]` the tiny interval;
- `M=[m_-,m_+]` the middle survivor interval;
- `U=[b,beta]` the upper survivor interval.

The exact inequalities are

\[
3m_->\beta,
\qquad
2b>\beta,
\qquad
m_-+b>\beta
\quad(\beta<7/12).
\tag{5.6}
\]

Therefore:

- at most **two** middle primes can divide `u`;
- at most **one** upper prime can divide `u`;
- a middle and an upper prime cannot coexist away from the `beta=7/12` endpoint collar.

The only survivor shapes are:

1. **T-only core:** every prime divisor is tiny;
2. **one-M shape:**
   \[
   u=pr,
   \qquad m_-\lesssim\log_N p\lesssim m_+,
   \]
   with every prime factor of `r` tiny and
   \[
   \log_Nr\le\beta-m_-=m_+;
   \tag{5.7}
   \]
3. **two-M shape:**
   \[
   u=p_1p_2r,
   \qquad p_1,p_2\in M,
   \]
   with every prime factor of `r` tiny and
   \[
   \boxed{
   \log_Nr\le\beta-2m_-=7\beta-4<a;
   }
   \tag{5.8}
   \]
4. **one-U shape:**
   \[
   u=pr,
   \qquad b\lesssim\log_N p\le\beta,
   \]
   with
   \[
   \boxed{
   \log_Nr\le\beta-b=a.
   }
   \tag{5.9}
   \]

There are no three-middle, two-upper, or middle-plus-upper survivor fibers in the fixed-margin open interval `4/7<beta<7/12`.

This completes the requested classification through `beta<7/12`.

---

## 6. Boundary collars: exact interpretation of `o(1)`

No shrinking-margin theorem is being claimed.

Fix a compact beta subinterval lying strictly inside one of the five regimes and fix `eta>0` smaller than every theorem-overlap and multiplicity separation margin. Define `G_eta` to be the union of dyadic prime cells lying at least `eta` inside the good-tag set. All cells intersecting an `eta`-neighborhood of a theorem boundary are declared bad.

Then the preceding anatomy statements hold with each bad endpoint enlarged by `O(eta)`. For example, in Regime I,

\[
P^+(u)\le N^{a+O(\eta)}.
\]

Since `eta` may be chosen arbitrarily small but fixed, it is conventional to summarize the closure as

\[
P^+(u)\le N^{a+o(1)}.
\]

That shorthand means a family of fixed-margin statements, not one estimate uniform at a boundary approaching with `N`.

The endpoint beta lines

\[
15/28,\quad13/24,\quad11/20,\quad4/7,\quad7/12
\]

remain transition collars unless covered by a separate theorem with its own fixed margin.

---

## 7. Multiplicity, `p|r`, logarithms, and fixed `N`

### Selector multiplicity

The selector weights themselves satisfy

\[
\sum_{p\mid u}\lambda_p(u)=1.
\]

Thus there is no factor `omega(u)` in the recombination. Summing theorem-good dyadic cells costs only `O(log N)=N^{o(1)}`.

### `p|r`

On the exact squarefree decomposition `u=pr`, one has `p not\mid r`. To fit the direct FS class, Route153 may enlarge away the coupled condition and subtract the artificial `p|r` diagonal. G391 introduces only the factor `(1+Omega_G(r))^{-1}<=1`, so the certified Route153 diagonal estimate is not worsened.

### Logarithmic prime-peel weights

Identity (1.3) is an alternative exact decomposition of `kappa(u)`, so it need not preserve the old `log p/log u` factor. On a theorem-good dyadic prime cell, constant, smooth, or logarithmic outer weights differ only by standard partial summation/polylogarithmic factors already admitted in the certified tagged interfaces. No positive power is lost.

### Fixed target

The set `G` is deterministic once the fixed scale `N`, beta box, and theorem margins are chosen. The sequence (1.5) may therefore depend on the fixed external parameter `N`, but it is still one fixed inner sequence for each theorem application. No average over target values is taken. The adversarial even target remains pointwise.

---

## 8. Principal terms and factorable/nonfactorable modulus anatomy

The prime selector acts on the squarefree `u` inside the `kappa(m)` anatomy. Factorable/nonfactorable terminology in Routes138/142 refers instead to the physical modulus `a`. These axes must not be conflated.

At `alpha=1/2`, the current Route138 theorem range covers the reduced Maynard-factorable discrepancy for

\[
2/5<\beta<3/5
\]

with fixed source margin. Since

\[
\frac{7}{12}<\frac35,
\]

the entire G391 beta range lies inside that factorable discrepancy polygon. Under the current Route142 principal-term lemma, reduced factorable modulus anatomy is therefore already deleted independently of the selector.

For reduced **nonfactorable** moduli, Route142 removes the principal term but the centered discrepancy remains. It is on this centered nonfactorable side that the selector-compressed `u` survivor list above is strategically relevant.

G391 does not re-prove Route142; this paragraph records the current project-level principal/factorable bookkeeping and keeps its status separate from the newly proved selector/anatomy lemma.

Nonreduced `(a,N)>1` anatomy, squarepart extensions `m=uv^2` with `v>1`, and `u=1` are not silently folded into the primitive squarefree statement.

---

## 9. Reusable parent statement

A scope-correct parent synthesis may now state:

> In a fixed-margin primitive squarefree H5 root cell, let `G` be any deterministic union of prime cells for which the tagged estimates are uniform for divisor-bounded residual coefficients. Then the uniform-good-divisor selector (1.1) deletes the entire `u`-anatomy with `Omega_G(u)>0`. For the certified Route153+Baker+Route143 union, the only `Omega_G(u)=0` fibers are exactly the five beta-regime anatomy classes listed in Section 5.

This is substantially stronger than a tagged-component map, but it is still not a whole-H5 theorem.

## Classification

- selector identity (1.3): **proved lemma**;
- outer-prime independence (1.4)–(1.5): **proved lemma**;
- compatibility with primary FS Lemma 2.4: **literature-dependent + independently source-checked**;
- Baker/Route143 selector reweighting: **proved from their certified tagged estimates**;
- five-regime whole-`u` primitive squarefree anatomy map: **proved anatomy integration from certified tagged inputs**;
- reduced factorable/principal bookkeeping: **imported current project result, status kept separate**;
- whole H5 exterior: **open**;
- Goldbach conjecture: **OPEN**.
