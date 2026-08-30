# G397 RESULT — exact selector-compressed H5 survivor anatomy for beta >= 13/24

## Verdict

**[proved structural classification, conditional only on the already stated tagged-component inputs and with fixed-margin endpoint collars retained]**

For the primitive squarefree Route153 root \(u\asymp N^\beta\), after applying the theorem-good-prime selector to the exact tagged-good union supplied by Route153 plus the still-legal Baker/Route143 pieces, the survivor anatomy for
\[
\frac{13}{24}<\beta<\frac{7}{12}
\]
is finite and much more rigid than “nonfactorable/all-small”.

Put
\[
a=3\beta-\frac32,\qquad b=\frac32-2\beta.
\]
For \(13/24<\beta<4/7\), **every** selector-surviving squarefree \(u\) is exactly one of:

1. an **ultra-smooth core**: every prime divisor satisfies \(p\le N^{a+o(1)}\);
2. **one and only one** medium/upper survivor prime \(p\), times an ultra-smooth residual \(r\), with
   \[
   u=pr,\qquad r\le N^{a+o(1)}.
   \]

There cannot be two such non-tiny survivor primes because throughout this range
\[
2b>\beta.
\]

For \(4/7<\beta<7/12\), define additionally
\[
d=2-3\beta,\qquad e=4\beta-2.
\]
Then
\[
0<a<d<e<b<\beta,
\]
and the complete selector-survivor list has exactly four shapes:

- **T0:** pure ultra-smooth core;
- **U1:** one upper prime \(p\in[N^{b-o(1)},N^{\beta+o(1)}]\) times a residual \(r\le N^{a+o(1)}\);
- **M1:** exactly one middle prime \(p\in[N^{d-o(1)},N^{e+o(1)}]\), times a residual all of whose prime divisors are tiny \(\le N^{a+o(1)}\), with total residual exponent again in \([d,e]\);
- **M2:** exactly two middle primes \(p_1,p_2\in[N^{d-o(1)},N^{e+o(1)}]\), with \(\tau_1+\tau_2\le\beta\), times a tiny residual of exponent at most
  \[
  \boxed{7\beta-4}.
  \]

No other combination is arithmetically possible. In particular, there is at most one upper prime, at most two middle primes, and an upper prime cannot coexist with a middle prime.

This is an anatomy classification, not a deletion theorem for these survivors. Goldbach remains **OPEN**.

---

## 1. Inputs and status

### Project inputs checked

- `PARENT_ROUTE_153_certified_direct_FS_Lemma24_signed_residual.md`: hostile-certified tagged primitive squarefree direct-FS component.
- `outputs/G382/RESULT.md`: exact tagged interval integration with Baker and Route143, explicitly requested by this task.
- `PARENT_ROUTE_154_good_prime_selector_anatomy_candidate.md`: exact selector identity/interface lemma.
- `PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md` and `PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`: exact Baker/giant tagged components.
- `outputs/G384/RESULT.md`: squarepart extension was not assumed; it was checked separately against the primary FS interface below.

At the time of this child, final `RESULT.md` files for G390/G391/G392/G393 are absent. Therefore this note does **not** claim those hostile-promotion gates have already completed. Instead the selector arithmetic needed here is re-proved below, and squareparts are kept as a separate attachment rather than silently folded into the whole-\(u\) list.

### Primary sources checked directly

1. Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), 351–372, **Theorem 2**, printed p.352. The cached primary text states
   \[
   \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
   \ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
   \]
   for \(Q^{1/2}\le x\le2Q\). This is the source of the Baker prime-window geometry; for \(\beta>13/24\) its fixed-power saving window is gone, so it contributes no open interval here.

2. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285–314.
   - **Lemma 2.4**, p.295, equation (2.3): arbitrary complex inner coefficient \(\beta_m\), variable cutoffs \(M_\ell\), and \(L,M\le q\), with the three Cayley-energy bounds used by Route153.
   - **Theorem 3.3**, p.301: averaged reciprocal-prime estimate
     \[
     \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
     \ll_\varepsilon (Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
     \]
     uniformly for \(1\le x\le Q^{3/2}\) (the OCR text prints the inequality order garbled, but the theorem/range is the same one independently extracted in Route143/G382).

No theorem here averages the Goldbach target \(N\).

---

## 2. Exact selector recombination needed for a whole-\(u\) statement

Let \(G\) be the deterministic union of prime cells already deleted by the tagged theorems, with fixed boundary collars removed from \(G\). For squarefree \(u>1\), define
\[
\Omega_G(u)=\#\{p\mid u:p\in G\}.
\]
If \(\Omega_G(u)>0\), set
\[
\lambda_p(u)=\frac{1_G(p)}{\Omega_G(u)}.
\]
Then
\[
\sum_{p\mid u}\lambda_p(u)=1.
\]
Since \(\kappa(u)=(-2)^{\omega(u)}\) and \(\kappa(u/p)=(-2)^{\omega(u)-1}\) is independent of the choice of \(p\mid u\),
\[
\boxed{\kappa(u)=-2\sum_{p\mid u}\lambda_p(u)\kappa(u/p).}
\]
For a selected good prime \(p\in G\) and \(u=pr\),
\[
\Omega_G(pr)=1+\Omega_G(r),
\]
so
\[
\lambda_p(pr)\kappa(r)=\frac{\kappa(r)}{1+\Omega_G(r)}.
\]
This depends only on the residual \(r\), not on the outer prime \(p\), modulus, Poisson frequency, or target \(N\), and its absolute value is no larger than \(|\kappa(r)|\).

Therefore:

- Route153's literal arbitrary-inner-coefficient interface remains valid;
- Baker/Route143 estimates, whose residual families were restored with \(|\kappa(r)|\)-type weights, are not worsened by the extra bounded factor \(1/(1+\Omega_G(r))\).

Hence, at the primitive squarefree tagged level, every \(u\) containing at least one theorem-good prime divisor is assigned entirely to good tags. A survivor \(u\) has **all** of its prime factors in the exact bad exponent set.

This is the only selector fact used below.

---

## 3. Exact bad prime sets from G382 for beta > 13/24

Write a prime divisor \(p\mid u\) as \(p=N^{\tau+o(1)}\).

The direct-FS intervals are
\[
I_1:\quad 3\beta-\frac32<\tau<2-3\beta,
\]
\[
I_2:\quad 4\beta-2<\tau<\frac32-2\beta.
\]
For \(\beta<4/7\) they overlap and their union is
\[
a<\tau<b.
\]
For \(\beta>4/7\) they separate.

Baker has no open saving window for \(\beta>13/24\). Route143 still has a partial giant window only until \(\beta<11/20\).

### D. 13/24 < beta < 11/20

Put
\[
c=6\beta-\frac{11}{4}.
\]
G382's exact survivor tag set is
\[
\boxed{0<\tau\le a}
\qquad\text{or}\qquad
\boxed{b\le\tau\le c}.
\]
The interval \(c<\tau\le\beta\) is still deleted by Route143.

### E. 11/20 < beta < 4/7

Route143 has disappeared. The survivor tag set is
\[
\boxed{0<\tau\le a}
\qquad\text{or}\qquad
\boxed{b\le\tau\le\beta}.
\]

### F. 4/7 < beta < 7/12

The bad prime set splits into three pieces:
\[
\boxed{T:\ 0<\tau\le a},
\]
\[
\boxed{M:\ d\le\tau\le e},
\]
\[
\boxed{U:\ b\le\tau\le\beta}.
\]
The open gaps \(a<\tau<d\) and \(e<\tau<b\) are the two direct-FS good intervals.

All displayed equality lines are survivor/transition collars unless another theorem supplies its own fixed-margin estimate.

---

## 4. 13/24 < beta < 4/7: exact one-non-tiny-prime theorem

The key identity is
\[
\boxed{\beta-b=a.}
\]
Also
\[
2b>\beta
\iff \beta<\frac35,
\]
which holds throughout the whole requested range \(\beta<7/12<3/5\).

Therefore any survivor \(u\) has **at most one** prime factor with exponent \(\tau\ge b\).

### D1. 13/24 < beta < 11/20

Here the unique possible non-tiny prime lies in \(b\le\tau\le c\). If it exists, write \(u=pr\). Then
\[
\rho:=\log_N r=\beta-\tau,
\]
so exactly
\[
\boxed{\frac{11}{4}-5\beta\le\rho\le a.}
\]
Every prime divisor of \(r\) lies in the tiny set \(T\), because a second \(b\)-prime is impossible.

Thus every survivor is exactly:

- **D-T0:** all prime factors \(\le N^{a+o(1)}\); or
- **D-U1:** \(u=pr\) with \(b\le\tau\le c\), \(r\) ultra-smooth, and
  \[
  N^{11/4-5\beta-o(1)}\lesssim r\lesssim N^{a+o(1)}.
  \]

The lower residual exponent is positive in the open interval, so D-U1 always has a nontrivial residual. At \(\beta=11/20\) it reaches zero.

### E1. 11/20 < beta < 4/7

The unique possible upper prime may range all the way to \(\tau=\beta\). Hence every survivor is exactly:

- **E-T0:** pure ultra-smooth core; or
- **E-U1:**
  \[
  \boxed{u=pr,\qquad b\le\tau\le\beta,\qquad 0\le\rho\le a,}
  \]
  with every prime divisor of \(r\) tiny.

In particular \(r=1\), i.e. a single prime \(u=p\asymp N^\beta\), becomes an allowed survivor as soon as Route143's partial window dies at \(\beta=11/20\).

So the task's proposed dichotomy is correct throughout
\[
\boxed{13/24<\beta<4/7}:
\]
**ultra-smooth core or exactly one upper/medium survivor prime times a total residual of exponent at most \(a=3\beta-3/2\).**

---

## 5. 4/7 < beta < 7/12: exact multiplicity classification

The following exact relations control every multiplicity:
\[
\boxed{a<d<e<b},
\qquad
\boxed{d+e=\beta},
\qquad
\boxed{\beta-b=a}.
\]
Moreover
\[
2b>\beta,
\]
\[
b+d>\beta
\iff \beta<\frac7{12},
\]
\[
3d>\beta
\iff \beta<\frac35.
\]
Therefore, throughout the entire open range:

1. at most **one** upper prime can occur;
2. an upper prime and a middle prime cannot coexist;
3. at most **two** middle primes can occur.

This gives exactly four shapes.

### F-T0: pure ultra-smooth

Every prime factor satisfies
\[
p\le N^{a+o(1)}.
\]
No middle or upper prime occurs.

### F-U1: one upper prime

There is exactly one prime \(p=N^{\tau+o(1)}\) with
\[
b\le\tau\le\beta.
\]
Then
\[
\boxed{0\le\rho=\beta-\tau\le a,}
\]
and all factors of the residual \(r\) are tiny. No middle prime can occur in \(r\), because \(b+d>\beta\).

### F-M1: exactly one middle prime

There is exactly one middle prime with
\[
d\le\tau\le e.
\]
Then
\[
\rho=\beta-\tau.
\]
Because \(d+e=\beta\),
\[
\boxed{d\le\rho\le e.}
\]
All prime factors of \(r\) are tiny by the definition “exactly one middle prime”. Since \(d>a\), the residual is too large to be a single tiny prime:
\[
\boxed{r\text{ contains at least two tiny prime factors}.}
\]
Also \(d<2a\) throughout this range, so size alone does not force three tiny factors.

This is the subtle survivor shape missed by the phrase “one survivor prime times a tiny residual”: its residual is ultra-smooth in **prime support**, but its total exponent can be as large as \(e=4\beta-2\), not merely \(a\).

### F-M2: exactly two middle primes

Write
\[
u=p_1p_2r,
\qquad d\le\tau_1,\tau_2\le e,
\qquad \tau_1+\tau_2\le\beta.
\]
The residual exponent is
\[
\rho=\beta-\tau_1-\tau_2.
\]
It is maximized at the lower endpoints \(\tau_1=\tau_2=d\):
\[
\boxed{\rho\le\beta-2d=7\beta-4.}
\]
Furthermore
\[
7\beta-4<a
\iff \beta<\frac58,
\]
so throughout \(\beta<7/12\),
\[
\boxed{r\le N^{7\beta-4+o(1)}<N^{a-o(1)}.}
\]
Thus the two-middle-prime shape really does have a **tiny total residual**.

No third middle prime is possible because \(3d>\beta\).

---

## 6. Exact endpoint and arithmetic crossing ledger

### beta = 13/24

\[
a=\frac18,\qquad b=\frac5{12},\qquad c=\frac12.
\]
The Baker threshold and Route143 full-giant threshold meet \(1/2\). The theorem equalities themselves are not fixed-power deleted. The D-type anatomy begins continuously above this point.

### beta = 6/11 — internal ultra-smooth multiplicity crossing

For a pure tiny core, if \(k\) is its number of distinct prime factors, then necessarily
\[
k a\ge\beta+o(1).
\]
The equality \(4a=\beta\) occurs exactly at
\[
\boxed{\beta=\frac6{11}}.
\]
Hence away from collars:

- \(13/24<\beta<6/11\): a pure tiny core needs at least **5** prime factors;
- \(6/11<\beta<9/16\): at least **4**.

At the exact equality, four factors can only live at the cap in the exponent skeleton; a fixed-margin implementation retains a collar.

### beta = 11/20

\[
a=\frac3{20},\qquad b=\frac25,\qquad c=\beta=\frac{11}{20}.
\]
The partial Route143 giant window collapses because its lower threshold reaches the physical top \(\tau=\beta\). The one-prime residual minimum \(\beta-c\) becomes zero, and the single-prime \(u=p\) survivor first appears in the exponent skeleton.

### beta = 9/16 — second ultra-smooth multiplicity crossing

The equality \(3a=\beta\) occurs exactly at
\[
\boxed{\beta=\frac9{16}}.
\]
Thus:

- \(6/11<\beta<9/16\): pure tiny core needs at least **4** prime factors;
- \(9/16<\beta<7/12\): at least **3**.

### beta = 4/7

\[
a=\frac3{14},\qquad d=e=\frac27,\qquad b=\frac5{14}.
\]
The two direct-FS intervals touch only at the unproved equality point \(\tau=2/7\). The new middle survivor is born as a single exponent point.

At the exponent skeleton:

- two middle primes of exponent \(2/7\) can exactly fill \(u\) with residual \(1\);
- one middle prime leaves residual exponent \(2/7\), which must be built from at least two tiny primes \(\le N^{3/14+o(1)}\).

### beta = 7/12

\[
a=d=\frac14,\qquad e=b=\frac13.
\]
Both direct-FS open intervals collapse. Also
\[
b+d=\beta,
\]
so the previously impossible upper+middle combination can meet only at this endpoint, at exponents \(1/3\) and \(1/4\). Since the task asks \(\beta<7/12\), no such mixed U+M anatomy occurs in the open range.

The complete internal crossing sequence relevant to G397 is therefore
\[
\boxed{
\frac{13}{24}<\frac6{11}<\frac{11}{20}<\frac9{16}<\frac47<\frac7{12}.
}
\]
The first, third, fifth and sixth are theorem-window crossings; \(6/11\) and \(9/16\) are new arithmetic multiplicity crossings of the selector-compressed tiny core.

---

## 7. Tractability ranking

This ranking is **heuristic/strategic**, not a theorem.

### Rank 1: F-M2 — two middle primes + residual <= N^(7 beta - 4)

Most rigid. There are two genuine prime variables and the remaining total factor is smaller than the tiny cap. This is the best candidate for factorable-modulus, bilinear/dispersion, or a second reciprocal-prime treatment.

### Rank 2: U1 — one upper prime + residual <= N^a

Also very rigid and already resembles the G396 target. For \(\beta\ge11/20\) it includes the limiting residual \(r=1\), so existing Route143 has already exhausted one natural reciprocal-prime theorem and a new estimate is still needed.

### Rank 3: F-M1 — one middle prime + long ultra-smooth residual

The residual has only tiny prime divisors but total exponent lies in \([d,e]\), and it necessarily contains at least two tiny primes. This gives factorization structure, but not a short residual.

### Rank 4: T0 — pure ultra-smooth core

No distinguished medium/upper prime remains. It requires at least 5, 4, or 3 tiny prime factors according to the \(6/11,9/16\) crossings above. This is the most combinatorially rich and currently least directly matched to a one-prime reciprocal theorem.

---

## 8. Squarepart implications: checked, but not silently promoted

G384 decomposes cube-free support uniquely as
\[
m=u v^2,\qquad u,v\text{ squarefree},\quad(u,v)=1,
\]
with
\[
\kappa(m)=\kappa(u).
\]
I rechecked its cited Fouvry–Shparlinski Lemma-2.4 interface and the family-restored exponent algebra. With \(V=N^\nu\), \(P=N^\tau\), and residual \(R=N^{\beta-2\nu-\tau}\), the four displayed exponents are
\[
\frac58+\frac34\beta-\frac12\nu-\frac14\tau,
\quad
\frac12+\frac34\beta-\frac12\nu+\frac14\tau,
\]
\[
\frac58+\frac12\beta+\frac14\tau,
\quad
\frac12+\beta-\nu-\frac14\tau.
\]
Thus the \(v\)-family does not introduce a new positive power loss in that tagged direct-FS component. The \(u=1\) squarepart-only layer has the direct count
\[
N^{1/2+\beta/2+o(1)},
\]
so it is power-saving for every fixed \(\beta<1\).

However, **do not replace \(\beta\) by \(\beta-2\nu\) in the squarefree anatomy list and call the full cube-free anatomy solved.** The exact squarepart FS windows depend on \(\nu\), and the selector × squarepart × nonprimitive interaction has not been hostile-integrated in the available workspace: G392/G393 final results are absent. Therefore the four-shape G397 list is frozen as a primitive squarefree whole-\(u\) anatomy theorem; squareparts remain a checked favorable component attachment, not a promoted whole-anatomy corollary.

---

## 9. Fixed-margin / endpoint rule

Every source theorem is used with a fixed positive exponent margin. The interval formulas above are the exact limiting skeleton. Operationally, choose a small fixed \(\eta>0\): theorem-good intervals are shrunk by \(\eta\), and their endpoints are assigned to survivor collars. All multiplicity inequalities used away from the crossing values are strict by a fixed amount, so the finite anatomy list is stable after taking \(\eta\) sufficiently small relative to the distance from
\[
13/24,\ 6/11,\ 11/20,\ 9/16,\ 4/7,\ 7/12.
\]
At those exact crossings the stated boundary anatomy must be kept explicitly; no equality-line theorem is claimed.

---

## 10. Reusable anatomy lemma

### Lemma G397-A — selector-compressed primitive squarefree H5 survivor list

Fix an adversarial even \(N\), a fixed-margin \(\beta\in(13/24,7/12)\), and a primitive squarefree Route153 root \(u\asymp N^\beta\). Let \(G_\beta\) be the deterministic union of prime exponent cells for which the currently audited tagged estimates Route153 plus legal Route143 (and Baker where nonempty) give a fixed-power saving, and apply the uniform good-divisor selector above.

Then every survivor \(u\) has all prime divisors in the complement of \(G_\beta\), and:

1. if \(13/24<\beta<11/20\), either all primes are \(\le N^{a+o(1)}\), or
   \[
   u=pr,\quad b\le\log_N p\le c,\quad
   \frac{11}{4}-5\beta\le\log_N r\le a,
   \]
   with \(r\) composed only of tiny primes;
2. if \(11/20<\beta<4/7\), either all primes are tiny, or
   \[
   u=pr,\quad b\le\log_N p\le\beta,\quad 0\le\log_N r\le a,
   \]
   with \(r\) tiny-supported;
3. if \(4/7<\beta<7/12\), \(u\) is exactly one of T0, U1, M1, M2 listed in §5, with no upper+middle combination and no third middle prime.

All statements are pointwise in fixed \(N\). This lemma does not estimate any of the listed survivors.

**Goldbach remains OPEN.**
