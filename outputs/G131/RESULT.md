# G131 RESULT — the least-prime Möbius coefficient is SW/Type-I friendly, but not well-factorable and does not remove the simultaneous-prime barrier

Date: 2026-08-29  
Durable child: `goldbach-g131-260829`  
Logical session: `s_4b6a9ab6d27a48717b261f18`

## Executive verdict

**Verdict: (B) partial structural gain, no closure of G126.**

The canonical outer coefficient

\[
\lambda_t(q)=\sum_{pc=q\atop p\le \alpha,\ p<P^-(c)}\omega_p\mu(c)c^{-t},
\qquad \alpha=N^{1/10-\varepsilon_0},
\tag{1}
\]

has substantially more structure than an arbitrary modulus weight:

1. its least-prime parameter is unique;
2. it is supported on squarefree `q` and has an exact closed form;
3. for the exact centered weight `omega_p=1` (and also for the `log p` stress-test after harmless logarithmic normalization), it satisfies a **Siegel--Walfisz condition** of the Wright/Maynard type;
4. its moving roughness condition admits exact Buchstab/Type-I/II decompositions.

But the hostile conclusions are stronger:

- `lambda_t` is **not** a classical well-factorable coefficient of its full level, nor a bounded sum of such coefficients; the same balanced-support obstruction rules out triply well-factorable representations.
- Siegel--Walfisz here means **equidistribution relative to the sequence's own nonzero mean**, not cancellation of the `q`-sum. In an explicit range, `lambda_0` has a prime-sized mean `~-Q/log Q`.
- the G126 packet still contains the simultaneous-prime/additive-product object
  \[
  \sum_q\lambda_t(q)\sum_d\Lambda(d)d^{-t}\gamma(N-qd),
  \tag{2}
  \]
  or equivalently `ab+pcd=N`. Wright, Maynard, and ABL place their SW/divisor-bounded coefficients on **multiplicative convolution variables inside an AP theorem**. In (2), `q` is an outer dilation/modulus parameter while `d` remains prime and `gamma(N-qd)` retains the reflected prime-product information. Relabelling `lambda_t` as a theorem coefficient does not change that geometry.
- globally recombining the `c,d` variables exactly reverses the Möbius peel:
  \[
  \sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
  =r^{-t}(\mu*\Lambda)(r)
  =-r^{-t}\mu(r)\log r.
  \tag{3}
  \]
  Thus the special structure does not secretly annihilate the second prime; it reconstructs the original rough Möbius parity packet.
- the G126 Mellin parameter includes `t=0` (`t=tau/log R`, `tau>=0`). Hence any extra `c^{-t}` decay for positive `t` cannot bypass the endpoint `lambda_0`.

So G131 **removes one uncertainty** from theorem (47): the outer coefficient itself is not an arbitrary pathological sequence; it has provable SW/Buchstab structure and legal divisor bounds after normalization. It does **not** remove the analytic core. The weakest missing theorem remains a signed pre-Cauchy estimate retaining the `q`-average, the prime `d`, the reflected Vaughan coefficient, and an explicit diagonal/main term before a Cauchy step destroys the Möbius sign.

Goldbach remains open.

---

## 1. Exact simplification of the canonical coefficient

Take the canonical support from G126:

\[
pc=q,\qquad p\le\alpha,\qquad p<P^-(c),\qquad \mu(c)\ne0.
\tag{4}
\]

Because every prime factor of `c` is larger than `p`, one has

\[
p=P^-(q),\qquad (p,c)=1.
\tag{5}
\]

Because `mu(c) != 0`, `c` is squarefree; then `(p,c)=1` implies that `q=pc` is squarefree. Conversely, for every squarefree `q` with `P^-(q)<=alpha`, there is exactly one admissible choice

\[
p=P^-(q),\qquad c=q/p.
\tag{6}
\]

Hence, with `P^-(1)=infinity`, the exact formula is

\[
\boxed{
\lambda_t(q)
=\omega_{P^-(q)}\mu\!\left(\frac q{P^-(q)}\right)
\left(\frac q{P^-(q)}\right)^{-t}
=-\omega_{P^-(q)}\mu(q)
\left(\frac q{P^-(q)}\right)^{-t}
}
\tag{7}
\]

on squarefree `q` with `P^-(q)<=alpha`, and `lambda_t(q)=0` otherwise. The second equality also holds for prime `q`, since `mu(q)=-1` and `c=1`.

In particular, for the exact centered packet `omega_p=1`,

\[
\boxed{\lambda_0(q)=-\mu(q)\mathbf 1_{P^-(q)\le\alpha}.}
\tag{8}
\]

This is the cleanest structural fact in G131.

### Hostile warning: canonical does not mean unique small prime

The canonical condition is only

\[
P^-(c)>p.
\tag{9}
\]

It does **not** say `P^-(c)>alpha`. Thus `q` may contain several primes at most `alpha`; e.g. `q=2*3`, `2*5*17`, etc. The least prime is unique, but the small prime factor is not.

This distinction matters whenever a proof tries to treat `p` as the sole small factor of `q`.

---

## 2. Canonical selector versus the stronger clean selector

Define the clean coefficient by imposing

\[
P^-(c)>\alpha.
\tag{10}
\]

Then `q=pc` is squarefree and has **exactly one** prime factor at most `alpha`. One gets the same pointwise formula (7), but only on the smaller support

\[
P^-(q)\le\alpha<P^-\!\left(q/P^-(q)\right).
\tag{11}
\]

This has a genuine algebraic advantage: with

\[
a(p)=\omega_p\mathbf 1_{p\le\alpha,\ p\ {m prime}},
\qquad
b_t(c)=\mu(c)c^{-t}\mathbf 1_{P^-(c)>\alpha},
\tag{12}
\]

one has the exact fixed convolution

\[
\lambda_t^{\rm clean}=a*b_t.
\tag{13}
\]

The threshold in `b_t` no longer depends on `p`.

But this is **not an exact replacement for the canonical packet**. The difference is supported on squarefree `q` with at least two prime factors at most `alpha`, and is not a negligible set by structure alone. For example

\[
q=p_1p_2,\qquad p_1<p_2\le\alpha
\tag{14}
\]

is present canonically and absent cleanly. The family of such products already has macroscopic size on the `alpha^2` scale. Any use of (13) in place of (1) therefore requires a separate estimate for the multiple-small-prime boundary; it cannot be silently deleted.

Finite checks in `outputs/G131/check_lambda.py` verify (7) for several `alpha,t` and exhibit this support difference explicitly.

---

## 3. `lambda_0` has a large interval mean: SW is not Möbius cancellation

The strongest easy hostile counterexample to a naive “Möbius coefficient should cancel in `q`” claim occurs for `omega_p=1,t=0`.

Assume

\[
\alpha<Q,\qquad 2Q<\alpha^2.
\tag{15}
\]

Every composite `q in (Q,2Q]` has

\[
P^-(q)\le\sqrt q<\alpha,
\tag{16}
\]

while every prime `q in (Q,2Q]` has `P^-(q)=q>alpha`. Therefore, exactly on this interval,

\[
\lambda_0(q)=-\mu(q)-\mathbf 1_{q\ {m prime}}.
\tag{17}
\]

Consequently

\[
\sum_{Q<q\le2Q}\lambda_0(q)
=-\sum_{Q<q\le2Q}\mu(q)-\bigl(\pi(2Q)-\pi(Q)\bigr).
\tag{18}
\]

Classical Mertens/PNT zero-free-region estimates give

\[
\boxed{
\sum_{Q<q\le2Q}\lambda_0(q)
=-(1+o(1))\frac{Q}{\log Q}.
}
\tag{19}
\]

Thus `lambda_0` does not have a small dyadic mean. The finite script checks the exact identity (18) at `(alpha,Q)=(101,1500)` and `(53,500)`.

The same phenomenon is compatible with Siegel--Walfisz. In a reduced residue class modulo a small `k`, both the prime main term and the corresponding coprime total are divided by `phi(k)`; SW controls the **difference from that local mean**, not the size of the mean itself.

This prevents one especially dangerous inference:

> `lambda` is SW  **does not imply**  `sum_q lambda(q) E_q` is small for an arbitrary slowly varying or positive `E_q`.

---

## 4. A uniform rough-Möbius SW lemma

The coefficient (1) reduces its AP problem to rough Möbius sums. The needed auxiliary sequence is

\[
\rho_{y,t}(n)=\mu(n)n^{-t}\mathbf 1_{P^-(n)>y}.
\tag{20}
\]

For the G126 range it is enough to use `t>=0`, and ultimately `t=tau/log R` with `tau=O(loglog N)`.

### Lemma (logarithmic-modulus SW for rough Möbius)

For fixed `A,B,C>0`, uniformly for a dyadic interval `n~X`, `0<=t<=C loglog N`, `1<=y<=2X`, `k<=(log X)^B`, `(a,k)=1`, and an auxiliary coprimality integer `s>=1`,

\[
\sum_{\substack{n\sim X\\ n\equiv a\ (k)\\(n,s)=1}}
\rho_{y,t}(n)
=
\frac1{\phi(k)}
\sum_{\substack{n\sim X\\(n,ks)=1}}
\rho_{y,t}(n)
+O_{A,B,C}\!\left(\frac{X\,\tau(s)^{O(1)}}{(\log X)^A}\right).
\tag{21}
\]

The constant is ineffective in the usual Siegel--Walfisz sense.

### Proof architecture

This can be obtained from standard classical inputs without a new dispersion theorem. A convenient hostile split is as follows.

#### Small roughness threshold

Let

\[
Y_0=\exp((\log X)^{1/4}).
\tag{22}
\]

For `y<=Y_0`, the twisted Dirichlet series is

\[
\sum_n\frac{\mu(n)\mathbf 1_{P^-(n)>y}\chi(n)}{n^z}
=
\frac1{L(z,\chi)}
\prod_{\substack{\ell\le y\\\ell\nmid k}}
(1-\chi(\ell)\ell^{-z})^{-1}.
\tag{23}
\]

On the standard zero-free/Siegel--Walfisz contour, the finite Euler product costs only `exp(O((log X)^{1/4+o(1)}))`, while the classical zero-free displacement supplies an `exp(-c sqrt(log X))`-type saving (or stronger modern variants). Hence one retains arbitrary powers of `log X`.

A possible exceptional real character does not invalidate the logarithmic-modulus statement: for conductor `<=log^B X`, Siegel's theorem forces its exceptional zero far enough from 1, with an ineffective constant, to retain arbitrary logarithmic saving. This is exactly the standard source of ineffectivity in SW.

Partial summation inserts `n^{-t}` at a cost polynomial in `1+t`, harmless for `t=O(loglog N)`.

#### Large roughness threshold

For `y>Y_0`, every squarefree `y`-rough integer is a product of distinct primes greater than `y`. Expand according to the number of prime factors and order the primes. Fixing all but one prime reduces the AP condition to one prime in a reduced residue class modulo `k`. The remaining prime has size at least `y`, so the classical prime Siegel--Walfisz theorem gives an error exponentially smaller than any log power.

The total reciprocal mass of all fixed prime products is controlled by

\[
\prod_{y<\ell\le2X}\left(1+\frac1\ell\right)
\ll \frac{\log X}{\log y}
\ll (\log X)^{3/4},
\tag{24}
\]

so summing the individual prime-AP errors preserves arbitrary logarithmic saving. Repeated-prime exclusions are absent on the squarefree support; exclusions coming from `(n,s)=1` cost at most a divisor-function factor plus `X/y`, also log-power negligible here.

This proves (21). For moduli larger than a sufficiently large power of `log X`, the full Wright/Maynard-style SW definition follows by the trivial bound per residue class, choosing the logarithmic threshold exponent in terms of the requested `A`.

Maynard's primary source explicitly records that `mu(n)` and the prime indicator satisfy his SW definition (`literature/maynard_2006.08250_source.tar`, `Uniform.tex`, lines 305--317). The argument above is the threshold-uniform rough extension needed here; it does not require a power-modulus prime number theorem.

---

## 5. SW for the actual `lambda_t`

Fix a dyadic block `q~Q`. Separate `c=1` from `c>1` in (1).

### Prime term `c=1`

This gives `q=p<=alpha`. For `omega_p=1` it is the prime indicator; for `omega_p=log p` it is the prime von-Mangoldt weight (with prime-power terms absent). Both have classical SW in small moduli; deleting prime powers is negligible at this scale.

### Composite term `c>1`

Since `p<P^-(c)`, one has `c>p`, hence

\[
p<\sqrt q\ll\sqrt Q,
\qquad
c\asymp Q/p\gg\sqrt Q.
\tag{25}
\]

For a reduced residue `a mod k`, a contributing `p` is coprime to `k`, and

\[
pc\equiv a\pmod k
\iff
c\equiv a\bar p\pmod k.
\tag{26}
\]

Apply (21) to the `c`-sum with threshold `y=p`. The individual error is at most

\[
\ll_A \frac{(Q/p)\tau(s)^{O(1)}}{(\log Q)^A},
\tag{27}
\]

where using the unweighted scale is safe because `c^{-t}<=1`. Summing over primes `p<=sqrt(2Q)` costs only

\[
\sum_{p\le\sqrt{2Q}}\frac1p\ll\log\log Q.
\tag{28}
\]

For `omega_p=log p`, one additional `log Q` factor is lost and is absorbed by requesting two more powers of logarithmic saving in (21).

Therefore the canonical `lambda_t` satisfies the Wright/Maynard Siegel--Walfisz condition uniformly over the G126 Mellin range, with the usual divisor-factor dependence in auxiliary coprimality restrictions.

### Divisor-boundedness

- For the centered packet `omega_p=1`,
  \[
  |\lambda_t(q)|\le1,
  \tag{29}
  \]
  so the divisor-bounded hypothesis is immediate.
- For the hostile `omega_p=log p` stress-test,
  \[
  |\lambda_t(q)|\le\log q.
  \tag{30}
  \]
  This is **not literally `k`-fold divisor-bounded for fixed `k`**: at `q=2r` with `r` prime, `tau_k(q)=k^2` while `log q` grows. Thus a direct theorem invocation would fail its written coefficient hypothesis.

The repair is harmless if the rest of the theorem matched: on `q~Q`, replace `lambda_t` by `lambda_t/log(2Q)`, which is 1-bounded, apply an arbitrary-log-saving theorem with `A` increased by 1 or 2, then restore the scalar. Equivalently, dyadically localize `p` and pull out `log P` by partial summation. Hence the `log p` size is a bookkeeping issue, not the structural G126 obstruction.

### Average-modulus corollary

For the centered normalized sequence, Maynard's Barban--Davenport--Halberstam lemma (`Uniform.tex`, lines 1261--1265) is then available for **new AP moduli acting on the integer variable `q`**. This is a genuine consequence of G131.

It must not be confused with theorem (47): there, `q` itself is the outer dilation/modulus variable. A BDH theorem for the distribution of the sequence `lambda(q)` in yet another modulus does not estimate `gamma(N-qd)`.

---

## 6. Exceptional characters and the limit of the AP result

The strongest unconditional pointwise conclusion proved above is of Siegel--Walfisz type: arbitrary logarithmic saving for logarithmic moduli, with the standard ineffective constant.

It does **not** extend pointwise to all moduli `k<=Q^delta` for fixed `delta>0` by classical zero-free-region arguments. The reason is the same exceptional-character obstruction already present for `mu` and the primes:

- `mu(n)chi(n)` has Dirichlet series `1/L(s,chi)`;
- a real zero very close to 1 becomes a pole of `1/L`, producing a potentially large twisted Möbius sum;
- Siegel's theorem is strong enough when the conductor is only a power of `log Q`, but not to furnish a uniform arbitrary-log error for every power-sized conductor.

One may obtain average-modulus information (BV/BDH-type statements) or statements with an exceptional modulus removed, but that is categorically weaker than a uniform power-range pointwise SW assertion.

Accordingly, G131 does **not** promote `lambda` to a magical power-range equidistributed coefficient. Its unconditional strength is exactly in the classical SW / averaged-dispersion category.

---

## 7. Exact failure of well-factorability

Runbo Li's primary text (`outputs/G38/runbo_li_2602.20917.txt`, lines 197--199) states the standard notion: a level-`D` well-factorable weight must, for every split `D=D_1D_2`, be expressible as a convolution of weights supported on `[1,D_1]` and `[1,D_2]`.

The least-prime coefficient fails this by support alone.

Take a large level `D` with `D>>alpha`, choose a prime

\[
\sqrt D<r\le D/2,
\tag{31}
\]

and put `q=2r<=D`. For both canonical and clean selectors (the latter once `r>alpha`),

\[
\lambda_t(2r)=\omega_2\mu(r)r^{-t}=-\omega_2r^{-t}\ne0.
\tag{32}
\]

Now choose the balanced split

\[
D_1=D_2=\sqrt D.
\tag{33}
\]

The divisors of `2r` are only `1,2,r,2r`. There is no factorization

\[
2r=ab,\qquad a\le\sqrt D,\quad b\le\sqrt D,
\tag{34}
\]

because one factor must contain the prime `r>sqrt D`. Thus every convolution of sequences supported on the two balanced ranges vanishes at `2r`, contradicting (32).

Therefore

\[
\boxed{\lambda_t\text{ is not a classical well-factorable weight of its full level.}}
\tag{35}
\]

The same point proves more:

- every finite or bounded linear combination of level-`D` well-factorable weights also vanishes at this `2r`, so it cannot equal `lambda_t`;
- a balanced three-factor split gives the same obstruction to triply well-factorable representation.

`outputs/G131/check_lambda.py` finite-checks the balanced support obstruction at three levels.

This is an exact obstruction, not a failure to discover a clever factorization.

---

## 8. What Type-I/II structure does survive

Failure of well-factorability does **not** mean the sequence lacks useful decomposition.

### Clean selector

Equation (13) gives a literal short-long convolution: the prime factor has length at most

\[
P\le\alpha=N^{1/10-\varepsilon_0},
\tag{36}
\]

and the rough Möbius factor carries the complementary length.

### Canonical selector

On a dyadic prime block `P<p<=2P`, write exactly

\[
\mathbf1_{P^-(c)>p}
=
\mathbf1_{P^-(c)>2P}
+\mathbf1_{p<P^-(c)\le2P}.
\tag{37}
\]

In the second term put `ell=P^-(c)`, so

\[
c=\ell c_1,\qquad p<\ell\le2P,\qquad P^-(c_1)>\ell,
\tag{38}
\]

and `mu(c)=-mu(c_1)`. This converts the moving-threshold piece into a trilinear `p,ell,c_1` piece. Iterating or applying the standard Buchstab separation produces bounded Type-I/II/multilinear families while preserving the least-prime signs.

This is exactly the kind of mechanism Maynard uses when he decomposes roughness into Type-II pieces (`Uniform.tex`, lines 727--741 and 904--908). Runbo Li likewise records that prime-product coefficients satisfy Condition A/SW and repeatedly uses Buchstab Type-I/II decompositions (`outputs/G38/runbo_li_2602.20917.txt`, around lines 385--417 and later Type-I/II lemmas).

So the correct G131 statement is:

\[
\boxed{\text{Buchstab/Type-I/II decomposable: YES; classically well-factorable: NO.}}
\tag{39}
\]

---

## 9. Exact comparison with Wright, Maynard, and ABL

### Wright 2026

Wright defines SW at `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, lines 45--50. His unbalanced-convolution corollaries require

\[
|\alpha_m|,|\beta_n|\le\tau_k,
\qquad \beta\text{ SW},
\tag{40}
\]

and estimate the discrepancy of

\[
mn\equiv a\pmod q
\tag{41}
\]

after averaging over the **external AP modulus** `q` (lines 54--80 and 128--148).

For centered `lambda_t`, G131 verifies the abstract SW/divisor-bound side. But theorem (47) is not (41): if one fixes the G126 outer `q=pc`, then the Vaughan expansion gives

\[
ab\equiv N\pmod q
\quad\text{with the compulsory weight}\quad
\Lambda\!\left(\frac{N-ab}{q}\right).
\tag{42}
\]

Wright controls the product congruence only after this reflected prime quotient is absent. G126 identified deleting it as the first illegal step; G131's SW result for `lambda` does not change (42).

Wright's own introduction also warns that even for the multiplicative convolution `alpha=mu`, `beta=log`, no fixed positive Elliott--Halberstam excess is known in full generality (line 43). Thus “Möbius + logarithm” is not automatically a power-range product-AP theorem even in the geometry Wright actually treats.

### Maynard, *Primes in AP to large moduli III*

Maynard's SW definition and examples are in `Uniform.tex`, lines 305--317. His main Type-II proposition (`Uniform.tex`, lines 337--347) assumes divisor-bounded `alpha_n,beta_m`, one of them SW, and controls

\[
nm\equiv a\pmod{qr}
\tag{43}
\]

with explicit length restrictions. The near-`x^{2/5}` and Zhang variants retain the same multiplicative-congruence interface.

The roughness decompositions at lines 727--741 and 904--908 confirm that a moving rough selector can be Buchstab-separated into Type-II pieces. This supports G131's positive decomposition claim.

But Maynard's theorem still has no slot for a second prime `d` tied by

\[
ab+qd=N.
\tag{44}
\]

Making `lambda_t` one of the legal `alpha_n` sequences would require moving it from the **outer dilation `q`** to a multiplicative convolution variable `n`; that is a variable-side change, not a theorem application.

### Assing--Blomer--Li

ABL Proposition `TypeII` (`literature/assing_blomer_li_2005.13915.tex`, lines 582--625) permits two divisor-bounded coefficient sequences `alpha_m,beta_n` and large Goldbach-sized `a_1`, but again estimates a multiplicative AP/dispersion object in `mn`. Their `PrimeAP` argument then handles one prime in a progression and allows the large shift/residue.

Thus ABL solves the **large residue** issue that obstructs some other theorems, but not the simultaneous reflected-prime quotient. G126's conclusion remains exact: ABL has one-prime/AP and post-dispersion Kloosterman technology, not an estimate for (2) preserving both `lambda(q)` and the second prime.

### Coefficient-hypothesis table

| input | coefficient side after G131 | remaining mismatch |
|---|---|---|
| Wright | centered `lambda_t`: SW + 1-bounded; `log p` version normalizable | theorem controls multiplicative `mn mod q`, not `Lambda((N-ab)/q)` |
| Maynard | SW + divisor-bound legal after normalization; Buchstab roughness legal in principle | `lambda` is on outer dilation side; additive equation `ab+qd=N` remains |
| ABL Type II | arbitrary divisor-bounded multiplicative coefficients are allowed | still only one-prime/AP or post-dispersion structure, not simultaneous prime quotient |
| classical well-factorable prime-AP theorems | **not applicable:** `lambda` is not well-factorable/triply well-factorable | exact support obstruction (32)--(35) |

---

## 10. Why convolving with the second prime returns the parity problem

There is an exact identity that makes the surviving obstruction especially transparent.

On the squarefree support of G126, sum over all `c,d` with `r=cd`. Since `Lambda(d)` is nonzero only when `d` is a prime divisor of squarefree `r`,

\[
\begin{aligned}
\sum_{cd=r}\mu(c)c^{-t}\Lambda(d)d^{-t}
&=r^{-t}\sum_{cd=r}\mu(c)\Lambda(d)\\
&=r^{-t}(\mu*\Lambda)(r)\\
&=-r^{-t}\mu(r)\log r.
\end{aligned}
\tag{45}
\]

This is exactly the identity used by G126 in the opposite direction. Therefore the pair

\[
\lambda_t(q)\quad\text{and}\quad\Lambda(d)d^{-t}
\tag{46}
\]

is not two independent sources of cancellation. Globally it is a partition of the original Möbius parity coefficient.

Dyadic localization and Buchstab splitting are analytically useful because they expose ranges, but any argument that claims a gain merely from “Möbius cancellation in `lambda` plus prime cancellation in `d`” must survive the recombination identity (45). Without a theorem exploiting the joint additive geometry before absolute values, such a gain is illusory.

---

## 11. The `t=0` endpoint cannot be escaped

G126 separates

\[
\frac1{\log(cd)}
=
\frac1{\log R}\int_0^\infty c^{-\tau/\log R}d^{-\tau/\log R}\,d\tau,
\tag{47}
\]

so

\[
t=\tau/\log R,\qquad 0\le\tau\ll\log\log N.
\tag{48}
\]

The interval `0<=tau<=1` contributes a fixed positive fraction of the natural `1/log R` scale. Hence theorem (47) must control `lambda_t` uniformly arbitrarily close to

\[
t=0.
\tag{49}
\]

Any attractive `l^1` saving from `c^{-t}` at a fixed positive `t` therefore does not eliminate the hard case. The large-mean example (19) sits exactly at the unavoidable endpoint.

---

## 12. First Type-I/II / diagonal failure inside the G126 packet

Once (37)--(38) are used, the coefficient itself can be fed into ordinary Type-I/II algebra. The first failure is **not** a lack of such a decomposition.

It occurs when one tries to convert the G126 expression to an existing dispersion theorem. One must either:

1. fix/group `q` and delete the reflected quotient prime, which changes the problem; or
2. Cauchy the outer `q` family to create a standard second moment/Kloosterman kernel.

The first option is exactly illegal by (42). The second option produces a diagonal containing

\[
|\lambda_t(q)|^2,
\tag{50}
\]

which erases the `mu(c)` sign. G126 already records that this diagonal is not known to be below the `N/log N` global margin, and G118 supplies an explicit warning that some physical transition packets are sign-definite of order `N`. Therefore an off-diagonal power saving alone is insufficient: a legal new theorem must state an explicit main/diagonal and show how it recombines with the original Route064/Route006 centering.

So the ordering of failures is:

\[
\boxed{
\text{coefficient SW: passes}
\;\to\;
\text{Buchstab Type-I/II: passes}
\;\to\;
\text{existing theorem interface: fails}
\;\to\;
\text{outer Cauchy diagonal: sign is lost.}
}
\tag{51}
\]

This is sharper than saying merely “parity problem”.

---

## 13. Exact reduction of the G126 theorem target

G126 proposed the sufficient local statement

\[
\left|
\sum_{q\sim Q}\lambda_t(q)
\left(
\sum_{d\sim D}\Lambda(d)d^{-t}\gamma(N-qd)\Xi(q,d)-M_q
\right)
\right|
\ll_A \frac{N}{(\log N)^A}.
\tag{52}
\]

G131 does not prove (52). It does, however, allow its hypotheses to be sharpened:

- `lambda_t` may be assumed explicitly squarefree and least-prime structured via (7);
- it already satisfies SW, so **no new small-modulus equidistribution hypothesis for `lambda` is needed**;
- it already admits exact Buchstab short-long decompositions, so a future theorem may exploit `p<=N^{1/10-epsilon_0}` and the rough `c` factor rather than treating `q` as arbitrary;
- one should **not** demand classical well-factorability, because that is false by (35);
- the theorem must retain the simultaneous prime/Vaughan factor and an explicit local main before Cauchy.

A parent-safe revised target is therefore:

> Prove (52) only for the explicit coefficient (7), allowing its canonical Buchstab decomposition (37)--(38), using its already-established SW property, but without assuming well-factorability. The new content must be cancellation in the **joint additive equation** `ab+pcd=N` (or equivalent pre-Cauchy dispersion) and compatible diagonal/main-term recombination.

This is a real narrowing of the desired theorem, but not a reduction to an existing theorem.

---

## 14. Adversarial failure modes resolved

1. **Losing least-prime uniqueness:** refuted. `p=P^-(q)` is exact on canonical support.
2. **Replacing `lambda_0` by ordinary `mu(q)`:** illegal. For unit weight, `lambda_0=-mu(q)1_{P^-(q)<=alpha}`; the deleted rough/primes can carry a main term.
3. **Calling canonical support “unique small prime”:** false. Canonical permits several primes `<=alpha`; only the clean selector forbids them.
4. **Ignoring `omega_p`:** unsafe. `omega_p=log p` violates a literal fixed divisor-bound until normalized, though the loss is only logarithmic.
5. **Ignoring `c^{-t}`:** unnecessary for SW, and positive `t` cannot remove the `t=0` endpoint.
6. **Claiming interval Möbius cancellation:** false by (19).
7. **Claiming SW implies power-range pointwise AP control:** false; exceptional characters remain.
8. **Claiming SW implies theorem (52):** false; SW acts on `lambda` as an integer sequence, not on the simultaneous-prime additive correlation.
9. **Claiming well-factorability from the `p*c` representation:** false by the balanced `q=2r` support obstruction.
10. **Treating a Buchstab decomposition as well-factorability:** false. It is a finite/multilinear range decomposition, not an arbitrary-level convolution split.
11. **Cauchying the `q` family first:** destroys exactly the `mu(c)` sign to be exploited and leaves a nontrivial diagonal/main.
12. **Multiplying “Möbius cancellation” and “prime cancellation” independently:** contradicted by the exact recombination identity (45).

---

## Classification

- exact least-prime formula (7): **proved**;
- canonical vs clean support distinction: **proved; clean replacement is not free**;
- finite formula/support checks: **passed** (`check_lambda.py`);
- centered `lambda_0` small dyadic mean: **refuted** by exact identity (17)--(19);
- logarithmic-modulus Siegel--Walfisz for canonical `lambda_t`: **proved from classical Möbius/prime SW plus rough-threshold decomposition**;
- uniform pointwise power-modulus SW: **not proved / obstructed by the classical exceptional-character problem**;
- centered divisor-bound: **proved (`|lambda_t|<=1`)**;
- `log p` stress-test literal divisor-bound: **fails**, but **repairable by local logarithmic normalization**;
- classical well-factorability: **refuted exactly**;
- bounded sum of classical well-factorable weights: **refuted by the same support obstruction**;
- triply well-factorable representation: **refuted by balanced support**;
- Buchstab/Type-I/II decomposability: **yes, exact structural decomposition available**;
- direct Wright applicability to G126 theorem (47): **no**;
- direct Maynard applicability: **no**;
- direct ABL applicability: **no**;
- simultaneous-prime quotient/additive-product bottleneck: **survives**;
- Goldbach conjecture: **open**.

## Bottom line

The special least-prime Möbius coefficient is analytically respectable: it is squarefree, SW, short-long/Buchstab decomposable, and bounded in the centered packet. That is useful because a future theorem does **not** need to solve an arbitrary-coefficient problem.

But its nicest one-variable properties stop one layer too early. `lambda_t` is not well-factorable, has a nonzero prime-sized mean in natural ranges, and when paired with the `d`-prime its Möbius structure exactly reconstructs the original parity coefficient. Existing Wright/Maynard/ABL theorems control the wrong multiplicative/AP interface. The first genuinely new input is still joint, pre-Cauchy cancellation for `ab+pcd=N` with the exact least-prime signs and explicit main/diagonal retained.

That is a **partial narrowing, not a proof advance past the G126 core obstruction**.

---

## Primary/local provenance used

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G131.md`.
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`.
- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`.
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`.
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`.
- `outputs/G99/RESULT.md`, `G106/RESULT.md`, `G112/RESULT.md`, `G114/RESULT.md`, `G117/RESULT.md`, `G118/RESULT.md`, `G119/RESULT.md`, `G120/RESULT.md`, `G122/RESULT.md`, `G126/RESULT.md` and the relevant G126 trace.
- Thomas Wright primary TeX: `literature/wright_2604.25177/b-c_with_fixed_R_4.tex`.
- James Maynard primary source: `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.
- Assing--Blomer--Li primary TeX: `literature/assing_blomer_li_2005.13915.tex`, especially Proposition `TypeII` / `PrimeAP` route.
- Runbo Li cached primary text used only for the explicit standard well-factorable definition and coefficient conditions: `outputs/G38/runbo_li_2602.20917.txt`.

No Lean/lake command was used. No push was performed.
