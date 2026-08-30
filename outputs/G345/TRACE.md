# G345 TRACE — hostile duplicate of the pivotal-prime derivative strategy

Date: 2026-08-30
Role: independent hostile duplicate / theorem-interface audit
Durable child: `goldbach-g345-260830`
Logical session: `s_4f5568477f32a81dd3c6e2cb`

## 0. Scope and isolation

Task: independently test whether the Route123/127 pivotal-prime anatomy gives any genuine cancellation beyond the already-certified actual-modulus Möbius-BV range. Stress points required by G345: nonuniqueness of the `c_R(q) log q` pivotal representation, the coprime `(d,q)=1` survivor, fixed-`k` atoms, pivotal-prime family counts, rough-cofactor Fourier norms, and exact reassembly.

Discipline followed:

- read `00_RESEARCH_PROTOCOL.md` and `tasks/G345.md`;
- read the current parent synthesis routes independently;
- read `tasks/G344.md` only to understand the duplicate assignment, but **did not read `outputs/G344/RESULT.md` or `outputs/G344/TRACE.md`**;
- read the parent-cited primary child `outputs/G295/RESULT.md`, which contains the pivotal factorization and Route127 proof details;
- independently checked the one external analytic theorem actually used by Route127 in the primary Murty--Vatwani paper;
- fixed even `N` remained adversarial throughout;
- no Cauchy-first or positive-BDH closure was accepted;
- no Lean/lake, no push;
- all G345 writes were confined to `outputs/G345`.

## 1. Starting point: exact derivative survivor

Let

\[
R=\exp((\log\log(3N))^3),\qquad L=\log N.
\]

Route118 defines

\[
b_R(s)=\mu(s)1_{s\le R},\qquad h_R(h)=1_{P^+(h)\le R},\qquad c_R=b_R*h_R.
\]

Route123's derivative coefficient is

\[
D_R=((c_R\log)*\mu),
\]
and its first derivative correlation is

\[
\mathcal B_1(N)=\sum_{dk<N}\mu(d)\log k\,D_R(N-dk).
\]

Route127 reassembles this exactly as

\[
\boxed{
\mathcal B_1(N)
=\sum_{q<N}c_R(q)\log q
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
}
\tag{345.1}
\]

Because `log 1=0` and `c_R(q)=0` for `2<=q<=R`, every live derivative slope has

\[
q>R,\qquad P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{345.2}
\]

The certified actual-modulus Type-I deletion leaves, up to arbitrary logarithmic error,

\[
\boxed{
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{dk+qm=N\atop d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}}
\mu(d)\mu(m)\log k,
}
\tag{345.3}
\]

where

\[
\mathcal Q_\partial=\{q:R<q\le Q_\partial,\ P^+(q)\le R,\ \operatorname{rad}(q)>R\},
\quad Q_\partial=N^{o(1)}.
\tag{345.4}
\]

G345 asks whether the pivotal-prime anatomy itself improves this frontier.

## 2. Exact pivotal formula, independently rechecked

From G295, put

\[
r_R(z):=(h_R*\mu)(z)=\mu(z)1_{P^-(z)>R},
\tag{345.5}
\]

and

\[
\beta_R:=(b_R\log)+b_R*\Lambda_{\le R}.
\tag{345.6}
\]

Then

\[
D_R=\beta_R*r_R,
\qquad
c_R\log=\beta_R*h_R.
\tag{345.7}
\]

For each prime `p<=R`, define

\[
P_p(n)=1_{n=p^e,e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1}.
\tag{345.8}
\]

The exact pivotal formula is

\[
\boxed{
\beta_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}),
\qquad
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R).
}
\tag{345.9}
\]

Equivalently,

\[
D_R(y)=
\sum_{p^evz=y\atop p\le R,\ R/p<v\le R,\ (p,v)=1,\ P^-(z)>R}
(\log p)\mu(v)\mu(z).
\tag{345.10}
\]

The finite checker `CHECKER.py` reverified the corresponding formal prime-log coefficients for `R=3,5,7,10`, `q<=500`.

## 3. Nonuniqueness of the slope representation is real

From `c_R log=beta_R*h_R`, a physical slope `q` has the representation

\[
\boxed{
c_R(q)\log q
=
\sum_{p^evh=q\atop p\le R,\ R/p<v\le R,\ (p,v)=1,\ P^+(h)\le R}
(\log p)\mu(v).
}
\tag{345.11}
\]

This representation is not canonical:

- the same pivotal `p` may occur in the smooth completion `h`;
- primes of `v` may also occur in `h`;
- several exponents `e` may contribute;
- several pivotal primes `p` may contribute.

### Finite example 1: multiple representations

For `R=5`, `q=12`, `c_R(12)=-1`. The checker finds three raw representations:

\[
(2,1,3,2),\qquad (2,2,3,1),\qquad (3,1,2,2),
\]
all carrying Möbius sign `-1`. Their formal log-prime coefficient is

\[
-2\log2-\log3=-\log12=c_R(12)\log12.
\]

### Finite example 2: triangle destroys signed overlap

For `R=7`, `q=3750`, the checker finds 14 raw `(p,e,v,h)` representations but `c_R(3750)=-1`. The sum of the absolute raw log weights is about

\[
2.56455\times |c_R(3750)\log3750|.
\]

Thus taking absolute values in the expanded pivotal family before recombining the physical slope `q` provably changes the coefficient size. This is a finite coefficient identity, not an asymptotic heuristic.

**Guardrail:** any theorem whose averaging variable is the physical slope/modulus `q` must first regroup (345.11) to `c_R(q)log q`. A triangle over `(p,e,v,h)` is not an innocent family-count step.

## 4. Main new lemma: post-BV reassembly is a truncated smooth-divisor transform

This is the decisive G345 obstruction.

Let `W(q,d)` be any weight/predicate depending on the physical slope `q` and `d`, and truncate to `q<=Q`. Consider

\[
\mathcal T_W(N):=
\sum_{q\le Q}c_R(q)\log q
\sum_{dk+qm=N}W(q,d)\mu(d)\mu(m)\log k.
\tag{345.12}
\]

Using `c_R log=beta_R*h_R`, write `q=ah`, and then put `z=hm`. Finite rearrangement gives the exact identity

\[
\boxed{
\mathcal T_W(N)
=
\sum_a\beta_R(a)
\sum_{dk+az=N}\mu(d)\log k\,K_{a,d,Q}(z),
}
\tag{345.13}
\]
where

\[
\boxed{
K_{a,d,Q}(z):=
\sum_{hm=z\atop P^+(h)\le R,\ ah\le Q}
W(ah,d)\mu(m).
}
\tag{345.14}
\]

This is a proved finite identity; no analytic theorem is used.

### Full unfiltered special case

If `Q=infinity` and `W=1`, then the full smooth-divisor convolution is restored:

\[
K_{a,d,\infty}(z)
=\sum_{hm=z\atop P^+(h)\le R}\mu(m)
=(h_R*\mu)(z)
=r_R(z).
\tag{345.15}
\]

Thus before the Route127 q-dependent deletion one genuinely has the clean reflected prime--rough-Möbius form

\[
\boxed{
\mathcal B_1(N)
=
\sum_a\beta_R(a)
\sum_{z<N/a}r_R(z)\Lambda(N-az).
}
\tag{345.16}
\]

### Finite q cutoff already breaks roughness

If only `q<=Q` is imposed, even with `W=1`, then

\[
K_{a,Q}(z)
=
\sum_{h\mid z\atop P^+(h)\le R,\ h\le Q/a}
\mu(z/h),
\tag{345.17}
\]
which is generally not `r_R(z)`.

The checker verifies exact low-q reassembly and finds at `R=5,Q=12,y=18` that the exact truncated derivative coefficient is nonzero (formal vector `{log2:1, log3:1}`), while replacing the truncated smooth-divisor family by the full rough selector gives zero.

### Route127 Type-II gate breaks it more strongly

For the actual survivor set,

\[
W(q,d)=1_{d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}}.
\tag{345.18}
\]

Then (345.14) is a `d`-dependent truncated divisor transform. The exact cancellation producing `r_R` requires all smooth divisors `h`, but the physical-q gate may retain some and remove others.

Finite diagnostic (`B=0` only for transparent arithmetic): take

\[
R=5,\quad a=6,\quad z=2,\quad Q=12,\quad N=1200,\quad d=11.
\]

The full rough coefficient is

\[
r_R(2)=0.
\]

But `z=2` has smooth divisors `h=1,2`. The Type-II threshold excludes `q=6` because

\[
11\le\sqrt{1200/6},
\]
and retains `q=12` because

\[
11>\sqrt{1200/12}.
\]

Hence the survivor kernel is `+1`, not zero. This proves coefficientwise that Route082's clean `r_R` Fourier theorem cannot simply be inserted after the Route127 deletion.

## 5. Coprime sector survives the pivotal anatomy

In (345.3), if `(d,q)=1`, the actual modulus is just `d`, and the survivor condition is

\[
\boxed{
d>\sqrt{N/q}(\log(N/q))^{-B}.}
\tag{345.19}
\]

The pivotal factorization concerns only the internal factorization of `q`; it imposes no divisibility relation between `d` and `q`. Therefore it does not force a larger gcd and does not enlarge the certified Möbius-BV modulus range in the coprime sector.

A finite algebraic witness is

\[
R=5,\quad q=6,\quad N=28,\quad d=11,\quad k=2,\quad m=1.
\]

Here

\[
c_R(6)=-1,\quad (11,6)=1,\quad 2\cdot11+6\cdot1=28,
\]
and with the diagnostic `B=0`,

\[
11>\sqrt{28/6}.
\]

This is not an asymptotic population theorem; it only certifies that no algebraic support condition eliminates the coprime fixed-`k` Type-II atom.

## 6. Fixed-k atom audit

If one localizes (only diagnostically) to `k=2`, the derivative survivor contains

\[
(\log2)
\sum_q c_R(q)\log q
\sum_{2d+qm=N}\mu(d)\mu(m)
1_{d/(d,q)>\sqrt{N/q}/L^B}.
\tag{345.20}
\]

This is still an every-fixed-target affine two-Möbius family. Further localizing `q`, or the pivotal `(p,v)` data, produces fixed-slope hard atoms of exactly the kind Route126 warns about.

Therefore a future theorem for the derivative aggregate must not promise ordinary stability under `k`, `q`, or pivotal-prime localizers unless it is genuinely strong enough to solve those fixed-target atoms separately.

This is a theorem-interface warning, not a lower bound for (345.20).

## 7. Pivotal-prime family cardinality ledger

The pivotal-prime index set has the trivial cardinality bound `pi(R)<=R`, with

\[
R=\exp((\log\log N)^3).
\]

Thus a proof that handles the family only by this raw cardinality envelope produces a factor as large as `R` under triangle, or `sqrt(R)` after a crude Cauchy step. Both grow faster than every fixed power of `log N`, so this **particular bookkeeping** cannot be paid by fixed logarithmic savings. This is only a statement about the crude upper-bound implementation; it is not a lower bound for the actual number or size of contributing pivotal terms.

However the cardinality by itself is not the right invariant. If the reciprocal geometry from the physical variable is retained, the pivotal harmonic mass is only poly-`log R`. From (345.9), crudely

\[
\begin{aligned}
\sum_a\frac{|\beta_R(a)|}{a}
&\le
\sum_{p\le R}(\log p)
\sum_{e\ge1}\frac1{p^e}
\sum_{R/p<v\le R}\frac{\mu^2(v)}v\\
&\ll
\sum_{p\le R}\frac{\log p}{p-1}\,\log p
\ll (\log R)^3,
\end{aligned}
\tag{345.21}
\]
using only crude harmonic bounds.

So:

- losing the reciprocal `1/a` before summing the pivotal family can be fatal;
- preserving it makes the family count mild;
- one cannot reject the pivotal strategy merely because there are `pi(R)` primes.

## 8. Rough-cofactor Fourier audit

Route082 is a hostile-certified project lemma: for macroscopic `X` and the present subpower cutoff `R`,

\[
\sup_\theta
\left|
\sum_{z\le X}r_R(z)e(z\theta)
\right|
\ll_A XL^{-A}
\tag{345.22}
\]
for every fixed `A`.

This is a real one-variable gain for the **full** rough cofactor in (345.16). It does not directly apply to the post-BV kernel `K_{a,d,Q}` from (345.14).

Even before deletion, standard separated norm insertions do not close the fixed-N reflected prime correlation.

For fixed pivotal core `a`, define

\[
T_a(N)=\sum_{z<N/a}r_R(z)\Lambda(N-az).
\tag{345.23}
\]

Fourier inversion plus (345.22) and Cauchy/Parseval only on the prime transform gives

\[
\|\widehat\Lambda\|_1\le\|\widehat\Lambda\|_2
=\left(\sum_{n<N}\Lambda(n)^2\right)^{1/2}
\le \sqrt N\,L.
\tag{345.24}
\]

Therefore the `L^infty(r_R)-L^1(Lambda)` insertion gives

\[
|T_a(N)|\ll_A \frac{N^{3/2}}{aL^{A-1}}.
\tag{345.25}
\]

Summing (345.25) using (345.21) still leaves

\[
\ll_A N^{3/2}L^{1-A}(\log R)^3,
\tag{345.26}
\]
which misses the desired `o(N)` derivative scale by a power `N^{1/2}`. No fixed logarithmic saving repairs a power loss.

The direct `L^2-L^2` bound gives only

\[
|T_a(N)|\ll \sqrt{N/a}\,\sqrt N L=\frac{NL}{\sqrt a},
\tag{345.27}
\]
and an absolute pivotal sum then involves `sum |beta_R(a)|/sqrt(a)`, which has a crude size on the order of `R` times polylogarithms, again super-polylogarithmic.

These are failures of these separated norms, not impossibility theorems for a genuinely joint signed estimate.

## 9. Does the pivotal prime itself create a prime-AP averaging family?

At the most favorable prime-power exponent `e=1`, the physical equation after opening the pivotal core has shape

\[
dk+pvh m=N.
\tag{345.28}
\]

In the live coprime Type-II region, the modulus/long variable `d` is already near or above the square-root scale, while

\[
p\le R=N^{o(1)}.
\]

Fixing the other variables determines `p` up to at most one candidate; it does not create a long prime family. Conversely, trying to sum `p` first gives a prime variable of subpower length against a modulus on the square-root scale. Standard prime-in-AP distribution therefore does not attach as a new long averaging theorem. For `e>=2`, the variable is a prime power and is even less suited to an ordinary linear prime-AP theorem.

Thus no new prime-variable Type-I/II region is certified merely from the pivotal label.

## 10. External theorem ledger

Only one external analytic theorem is needed to state the already-certified Route127 baseline against which G345 tests improvement.

### Murty--Vatwani / Siebert--Wolke Möbius BV

Primary source: M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), 111--123, Proposition 3, journal p.115 / primary PDF p.5.

For every fixed `A>0`, there is `B=B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|
\sum_{n\le y\atop n\equiv a\pmod q}\mu(n)
\right|
\ll_A \frac{x}{(\log x)^A}.
\tag{345.29}
\]

Audited hypotheses:

- averaging variable: modulus `q`;
- residue classes: **all** residues, not only reduced residues;
- endpoint: maximal in `y`;
- coefficient: ordinary Möbius `mu(n)`;
- range: square-root modulus with logarithmic retreat;
- fixed Goldbach target: the theorem itself is target-free; Route127 legally maps the fixed-N equation to one Möbius progression with actual modulus `d/(d,q)` before invoking it.

G345 found no new legal application of (345.29) beyond the Route127 actual-modulus condition because pivotal anatomy does not increase `d/(d,q)` coverage in the coprime sector.

No withdrawn Dong--Robles--Zeindler v1 result was used.

## 11. Exact checker ledger

`outputs/G345/CHECKER.py` is an exact integer/formal-log checker; no floating logarithms are used for coefficient equality.

It verifies:

1. `c_R(q)log q` pivotal coefficient identity for `R=3,5,7,10`, `q<=500`;
2. exact truncated-q reassembly (345.13)--(345.14) for several `R,Q` and `y<=300`;
3. explicit nonuniqueness at `R=5,q=12`;
4. explicit signed-overlap amplification at `R=7,q=3750`;
5. finite-q failure of the naive full-rough replacement at `R=5,Q=12,y=18`;
6. a Type-II gate example where `r_R(2)=0` but the survivor kernel equals `+1`;
7. an algebraically possible coprime fixed-`k=2` Type-II atom.

All checks passed.

The checker is evidence for indexing/coefficient identities only; it is not a proof of an asymptotic estimate.

## 12. Classification and final hostile verdict

### Proved in G345

- **PROVED LEMMA:** exact truncated pivotal reassembly (345.13)--(345.14).
- **PROVED LEMMA:** the full `R`-rough cofactor `r_R` is recovered only when the complete smooth-divisor `h` convolution is present.
- **FINITE-VERIFIED COUNTEREXAMPLE TO A SHORTCUT:** finite q truncation can differ from the full rough selector.
- **FINITE-VERIFIED COUNTEREXAMPLE TO A SHORTCUT:** the Route127-type q-dependent survivor gate can destroy the cancellation `h_R*mu=r_R` even when the full coefficient is zero.
- **FINITE-VERIFIED:** physical slopes have nonunique pivotal representations and may contain real signed overlap; absolute summation over raw pivotal tuples is not coefficient-preserving.

### Not obtained

- no new asymptotic deletion beyond Route127's actual-modulus Möbius-BV range;
- no theorem controlling the coprime Type-II sector;
- no legal fixed-`N` theorem for the truncated kernel `K_{a,d,Q}`;
- no closure from rough-Möbius Fourier cancellation by standard separated norms;
- no long prime family produced by the pivotal prime;
- no localization-stable theorem for fixed `k`, `q`, `p`, or `v` atoms.

### Final verdict

**NEGATIVE CERTIFICATE.** The pivotal-prime anatomy is exact and potentially useful only if a future theorem handles the one full signed aggregate before destructive localization. But after the already-certified Route127 BV deletion, the clean rough coefficient has been replaced by the truncated, physical-q-dependent kernel (345.14). Therefore the existing Route082 rough-Möbius Fourier theorem is not a black-box continuation of Route127, and G345 certifies no new positive region beyond the actual-modulus BV wedge.

The remaining H4 obstruction is still the exact signed derivative Type-II aggregate (345.3). This is a theorem-interface obstruction, not a lower bound proving the aggregate large.

Goldbach remains **OPEN**.

## 13. Source hash ledger

- protocol `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G345 task: `9d9ce6ab163cae497904775befc52e8e3fccefc68905e458edcc12d43cdd1b8e`
- G344 task packet only: `ce7fa432c7598dd3316ec209d071eac7115b6945ae15fa8e00e38b7aebf6fa10`
- Route118: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`
- Route120: `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df`
- Route121: `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`
- Route123: `2e2695554de60a9cb3ca008c9dfdca848497d2954b2b099e3e712b6e3cab14d5`
- Route125: `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`
- Route126: `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229`
- Route127: `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`
- Route128: `5d3710eb983071cab6b1311675622e895c71dfc4773fc19405957738d8985918`
- Route129: `b402ecf5c0a92510e21bbb9ab007c02d9b587183759f40866a810d644c38d9ff`
- Route130: `cb342e621d2191520613205f0855728d6b3fcf1b1ed7096cfa61170476b1aa89`
- Route136: `0579f15ea07f8c6af1ba8fa8795e763c97baa0d95d02f37f04f6fffaf19a501c`
- Route082: `2217baad4f125e9146a816c48cda363e046691ebb2468a26f8a2936f4ee235e6`
- cited G295 RESULT: `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`
- primary Murty--Vatwani PDF: `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`

- final `outputs/G345/CHECKER.py`: `e478332f27e5401e16bcfc2d414ab9168ab9b7f5dcd232229f83450f4f70602b`
