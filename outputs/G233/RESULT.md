# G233 RESULT — hostile audit of Routes108/109 sign localization and nonboundary selector

Date: 2026-08-30  
Durable child: `goldbach-g233-260830`  
Logical session: `s_3588fc30574dc7978a3c1a28`

## Verdict

**PASS WITH PROOF/SCOPE REPAIRS; STRUCTURAL REDUCTION ONLY.**

The current core claims of Routes108/109 survive independent adversarial audit. For real `R>=1`, define

\[
Q_R(n)=\sum_{d\mid n,\ d>R}\mu(d)\log(n/d),
\qquad
M_R(m)=\sum_{d\mid m,\ d\le R}\mu(d),
\]

and

\[
s_R(n):=\prod_{p\mid n,\ p\le R}p.
\]

Then the following are exact.

1. If `s_R(n)<=R`, then
   \[
   \boxed{Q_R(n)\le0.}
   \]
2. On that nonboundary support, `Q_R` has the exact three-way form “fully `R`-rough / exactly one distinct small prime / at least two distinct small primes” stated below, with repeated prime powers fully allowed.
3. Hence an ordinary negative product `Q_R(x)Q_R(y)<0` forces at least one threshold-crossing side `s_R(x)>R` or `s_R(y)>R`.
4. For the centered coefficient
   \[
   Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R},
   \]
   the remaining positive nonboundary classes are explicit. In particular the class with **at least two small prime factors but complete small radical `s_R(y)<=R` is genuine and cannot be deleted**.
5. With
   \[
   \nu_R(n)=\mu(n)1_{s_R(n)\le R},\quad
   b_R(s)=\mu(s)1_{s\le R},\quad
   a_R(u)=\mu(u)1_{P^-(u)>R},
   \]
   one has the exact Dirichlet convolution
   \[
   \boxed{\nu_R=b_R*a_R.}
   \]
6. Combining this identity with Route082/G153 gives arbitrary fixed logarithmic Fourier saving on every **uniformly macroscopic** range `log X asymp log N`, with only the reciprocal harmonic loss
   \[
   \sum_{s\le R}\frac{|\mu(s)|}{s}\ll1+\log R.
   \]

These statements are structural. They do **not** estimate the remaining one-sided fixed-`N` boundary/centered-exception mass at the `N/log N` scale. Goldbach remains **OPEN**.

---

## 1. Exact nonboundary sign and trichotomy

Route102 gives, coefficientwise,

\[
Q_R(n)=-\sum_{\substack{m\mid n\\m>1}}M_R(m)\Lambda(n/m).
\tag{1.1}
\]

Route105's support identity is

\[
M_R(m)=B_R(s_R(m)),
\qquad
B_R(s)=\sum_{d\mid s,\ d\le R}\mu(d).
\tag{1.2}
\]

If `s_R(n)<=R`, then every divisor `m|n` satisfies `s_R(m)|s_R(n)` and hence `s_R(m)<=R`. Therefore

\[
M_R(m)=
\begin{cases}
1,&s_R(m)=1,\\
0,&1<s_R(m)\le R.
\end{cases}
\tag{1.3}
\]

Substitution into (1.1) gives the exact formula

\[
\boxed{
Q_R(n)=-\sum_{\substack{m\mid n\\m>1\\P^-(m)>R}}\Lambda(n/m)\le0.
}
\tag{1.4}
\]

No squarefree assumption occurs here.

Write uniquely

\[
n=a u,
\tag{1.5}
\]

where `a` contains, with their **full exponents**, all prime-power factors of `n` whose base is `<=R`, while `u` is `R`-rough. Assume throughout this section that `s_R(n)<=R`.

### 1.1 No small prime: `a=1`

Then every divisor of `n` is rough, and

\[
\boxed{Q_R(n)=\Lambda(n)-\log n.}
\tag{1.6}
\]

Thus:

- if `n=p>R` is prime, `Q_R(n)=0`;
- if `n=p^e`, `p>R`, then `Q_R(n)=-(e-1)\log p`;
- if `n` has at least two distinct rough prime factors, `Q_R(n)=-\log n`.

### 1.2 Exactly one distinct small prime: `a=\ell^e`

If `u=1`, then every rough divisor `m>1` is absent and

\[
\boxed{Q_R(\ell^e)=0.}
\tag{1.7}
\]

If `u>1`, the only rough divisor `m` for which `n/m` can be a prime power is `m=u`, leaving `\ell^e`. Hence

\[
\boxed{Q_R(\ell^e u)=-\log\ell.}
\tag{1.8}
\]

This is independent of the exponent `e` and remains true if `u` contains repeated powers of primes `>R`.

### 1.3 At least two distinct small primes

Every quotient `n/m` by a rough divisor still contains at least two distinct small primes, so its von Mangoldt weight vanishes. Therefore

\[
\boxed{Q_R(n)=0.}
\tag{1.9}
\]

Importantly, this includes the case where there are several small primes but their **product remains below the cutoff**, e.g. `s_R(n)=2\cdot3=6<=10`. Multiple small primes do not by themselves create a boundary.

### 1.4 Endpoint and real-cutoff audit

All preceding arguments use only the literal inequalities `p<=R`, `d<=R`, `d>R`; `R` need not be integral. If the integer `n<=R`, every divisor of `n` is `<=R`, so

\[
\boxed{Q_R(n)=0.}
\tag{1.10}
\]

This endpoint is distinct from the centered atom, which occurs only when `y>R`.

---

## 2. Ordinary negative support is forced to a threshold-crossing side

The ordinary strict-high-high packet is

\[
\mathcal H_R^{(0)}(N)=\sum_{x+y=N}Q_R(x)Q_R(y).
\tag{2.1}
\]

If both `s_R(x)<=R` and `s_R(y)<=R`, (1.4) gives `Q_R(x),Q_R(y)<=0`, hence their product is nonnegative. Therefore

\[
\boxed{
Q_R(x)Q_R(y)<0
\Longrightarrow
s_R(x)>R\ \text{or}\ s_R(y)>R.
}
\tag{2.2}
\]

This is a genuine one-sided support reduction. It does **not** say:

- every threshold-crossing pair is negative;
- the threshold-crossing set has small total mass;
- either one of the two individual coefficients has a fixed sign on the boundary.

Routes104/G225 remain relevant: `Q_R` has both signs globally, so (2.2) is the maximal conclusion supplied by the nonboundary sign lemma alone.

---

## 3. Centered nonboundary sign classes

For the even Goldbach target `N`, the centered Route086 coefficient is

\[
Q_R^G(y)=Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}.
\tag{3.1}
\]

The classical Goldbach singular series is positive for even `N` and has the standard product

\[
\mathfrak S(N)=2\Pi_2
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}.
\tag{3.2}
\]

Moreover

\[
\frac{p-1}{p-2}
=rac{p}{p-1}
\left(1+\frac1{p(p-2)}\right).
\tag{3.3}
\]

The second product over primes is absolutely convergent, while the first is bounded by a constant multiple of `N/phi(N)`. Thus the standard maximal-order estimate gives

\[
\boxed{\mathfrak S(N)\ll\log\log(3N).}
\tag{3.4}
\]

This independently justifies the size input used by Route108.

Now assume

\[
y>R,\qquad s_R(y)\le R.
\tag{3.5}
\]

Then `Q_R(y)<=0`.

- If `mu(y)=0`, then `Q_R^G(y)=Q_R(y)<=0`.
- If `mu(y)=-1`, then, for an even target where `mathfrak S(N)>0`,
  \[
  Q_R^G(y)=Q_R(y)-\mathfrak S(N)<0.
  \]
- Positive centered coefficients can therefore occur only when `mu(y)=+1`, hence `y` is squarefree.

For `mu(y)=+1`, the nonboundary trichotomy becomes exact.

### 3.1 Fully rough squarefree branch

Here `Q_R(y)=-\log y`. Since `mu(y)=+1` and `y>R`, `y` has at least two distinct prime factors, all `>R`, so in fact

\[
\log y>2\log R.
\tag{3.6}
\]

With the promoted cutoff

\[
R=\exp((\log\log(3N))^3),
\tag{3.7}
\]

(3.4) implies

\[
Q_R^G(y)=\mathfrak S(N)-\log y<0
\tag{3.8}
\]

for all sufficiently large `N`.

**Scope qualification:** this exclusion is asymptotic, not a bare finite algebraic identity. For an arbitrary synthetic positive constant `S`, the coefficient `S-log y` can be positive if `S>log y`.

### 3.2 Exactly one small prime

For squarefree `y` with one small prime `\ell`, the condition `y>R` forces a nontrivial rough cofactor. Therefore

\[
Q_R^G(y)=\mathfrak S(N)-\log\ell.
\tag{3.9}
\]

It is positive exactly when

\[
\boxed{\ell<\exp(\mathfrak S(N)).}
\tag{3.10}
\]

By (3.4), this places `\ell` below a fixed power of `log N` for sufficiently large `N`.

### 3.3 At least two small primes with complete radical

If `y` has at least two distinct small primes but

\[
s_R(y)\le R,
\tag{3.11}
\]

then (1.9) gives `Q_R(y)=0`. Hence

\[
\boxed{Q_R^G(y)=\mathfrak S(N)\mu(y).}
\tag{3.12}
\]

For squarefree `mu(y)=+1`, this is **strictly positive** for every even target.

This is a real exception class, not a notational corner. For example, with `R=10`,

\[
y=2\cdot3\cdot11\cdot13,
\qquad s_R(y)=6\le10,
\qquad \mu(y)=+1,
\]

and exactly

\[
Q_R(y)=0,
\qquad
Q_R^G(y)=\mathfrak S(N)>0.
\tag{3.13}
\]

Therefore any claimed further narrowing of the centered nonboundary exceptions to “only one polylogarithmically small prime” is **false**.

---

## 4. Exact nonboundary Möbius selector

Define

\[
\nu_R(n):=\mu(n)1_{s_R(n)\le R},
\qquad
b_R(s):=\mu(s)1_{s\le R},
\qquad
 a_R(u):=\mu(u)1_{P^-(u)>R},
\tag{4.1}
\]

with `P^-(1)=infinity`. Then

\[
\boxed{\nu_R=b_R*a_R.}
\tag{4.2}
\]

### 4.1 Squarefree `n`

For a nonzero convolution term `s u=n`:

- `u` must be `R`-rough, so `s` must contain **every** prime factor of `n` that is `<=R`;
- `s<=R`, so `s` cannot contain any prime `>R`.

Thus the only possible nonzero divisor is

\[
s=s_R(n).
\tag{4.3}
\]

It is present iff `s_R(n)<=R`, and then

\[
\mu(s_R(n))\mu(n/s_R(n))=\mu(n).
\tag{4.4}
\]

### 4.2 Nonsquarefree `n`: proof repair

The parent Route109 sentence that a square factor “lies in one factor or the other” is not, by itself, sufficient: arithmetically `p^2` can be split as `p\cdot p`.

The identity nevertheless survives because the **cutoff plus roughness conditions forbid the split**.

- If a repeated prime `p<=R`, then a nonzero `mu(s)` allows at most one copy of `p` in `s`; at least one copy remains in `u`, contradicting `P^-(u)>R`. Taking `p^2|s` instead gives `mu(s)=0`.
- If a repeated prime `p>R`, then `s<=R<p`, so no copy of `p` can enter `s`; the quotient `u` retains `p^2` and hence `mu(u)=0`.

Thus **every** convolution term vanishes when `mu(n)=0`, as required.

This is the main proof-level repair found in Route109. The factorization statement itself is exact.

### 4.3 Real cutoffs

Nothing changes for nonintegral `R`: an integer divisor `s<=R` is simply `s<=floor(R)`, while any prime `p>R` is too large to divide such an `s`. The squarefree uniqueness and repeated-power argument remain literal.

---

## 5. Fourier inheritance and the `X/s` uniformity issue

Let

\[
L=\log N,\qquad \ell=\log\log(3N),\qquad R=e^{\ell^3}.
\]

Assume a uniformly macroscopic range

\[
c_0L\le\log X\le C_0L
\tag{5.1}
\]

for fixed constants `0<c_0<=C_0`. From (4.2), exactly,

\[
\sum_{n\le X}\nu_R(n)e(n\theta)
=
\sum_{s\le R}\mu(s)
\sum_{u\le X/s}a_R(u)e(su\theta).
\tag{5.2}
\]

The possible hidden issue is that Route082/G153 is a macroscopic theorem for the inner length `Y=X/s`. But uniformly for every `s<=R`,

\[
\log(X/s)\ge c_0L-\ell^3.
\tag{5.3}
\]

Since `ell^3=o(L)`, for sufficiently large `N`,

\[
\frac{c_0}{2}L\le\log(X/s)\le C_0L.
\tag{5.4}
\]

Thus **all** inner lengths remain in one fixed macroscopic range, uniformly in `s`. Route082/G153 can therefore be applied at the phase `s theta`, uniformly because its estimate is uniform over every real phase:

\[
\sup_\beta\left|
\sum_{u\le X/s}a_R(u)e(u\beta)
\right|
\ll_B \frac{X/s}{L^B}.
\tag{5.5}
\]

Summing in `s` gives

\[
\begin{aligned}
\sup_\theta\left|
\sum_{n\le X}\nu_R(n)e(n\theta)
\right|
&\ll_B \frac{X}{L^B}
\sum_{s\le R}\frac{|\mu(s)|}{s}\\
&\le \frac{X}{L^B}(1+\log R)\\
&\ll \frac{X\ell^3}{L^B}.
\end{aligned}
\tag{5.6}
\]

Choosing one fixed spare logarithmic power proves, for every fixed `A`,

\[
\boxed{
\sup_{\theta\in\mathbb R}
\left|
\sum_{n\le X}\nu_R(n)e(n\theta)
\right|
\ll_A \frac{X}{L^A}.
}
\tag{5.7}
\]

So the parent claim of only a reciprocal/harmonic loss is correct. There is no factor `R` from naively counting selector values.

**Scope qualification:** (5.7) is not supplied by this argument if `X` is itself subpower or allowed to approach the cutoff scale so that `log(X/R)` is no longer comparable with `L`. This is exactly consistent with G153's warning that its Davenport inheritance is macroscopic, not a subpower-endpoint theorem.

Dyadic fixed-ratio intervals follow by differencing initial sums; fixed-BV smooth weights follow by partial summation with spare logarithmic powers.

---

## 6. What narrowing is valid, and what narrowing is false

### Certified current Route108/109 narrowing

For the ordinary packet, every negative summand has a threshold-crossing side. For the centered packet and sufficiently large even `N`, every negative summand is confined to the union of:

1. a threshold-crossing side `s_R(x)>R` or `s_R(y)>R`; or
2. a **nonboundary centered positive exception on the `y` side**, paired with a negative `Q_R(x)`.

The latter positive exception is squarefree with `mu(y)=+1` and, after the fully rough branch is excluded asymptotically, has either

- exactly one small prime `ell<exp(mathfrak S(N))=(log N)^{O(1)}`; or
- at least two small primes whose product `s_R(y)` is still `<=R`.

This is a genuine support theorem.

### Narrowing that is false or must stay excluded

1. **Deleting the multi-small complete-radical centered class is false**, by (3.13).
2. A prior statement in G221 that in its centered stopping construction `p_j>R` forces `j=1` is false (e.g. `R=10`, `y=22=2*11`). Route106 already carries the G232 guardrail repairing this; G233 confirms that no argument here may reintroduce it.
3. The fully rough centered exclusion is not an exact finite identity; it uses `mathfrak S(N)<<loglog N` versus `log R=(loglog N)^3` and is therefore a sufficiently-large-`N` statement.
4. Projecting `nu_R` to the `mu=+1` parity class does **not** inherit (5.7). The Fourier gain is a signed Möbius cancellation statement. A positive-parity projection introduces a nonoscillating squarefree component and cannot be estimated by simply reusing Route109.

---

## 7. The exact one-sided fixed-`N` problem that remains

Let

\[
\mathcal B_R:=\{n:s_R(n)>R\}
\tag{7.1}
\]

be the threshold-crossing set, and let `C_R(N)` denote the nonboundary centered-positive exception class described in Section 6. For sufficiently large even `N`, a negative term in

\[
\mathcal H_R(N)=\sum_{x+y=N}Q_R(x)Q_R^G(y)
\tag{7.2}
\]

can occur only if

\[
x\in\mathcal B_R,
\quad\text{or}\quad
y\in\mathcal B_R,
\quad\text{or}\quad
\bigl(y\in C_R(N)\ \text{and}\ Q_R(x)<0\bigr).
\tag{7.3}
\]

This is the correct new one-sided target. What is **not** proved is that the total negative mass on (7.3) is `o(N/log N)` or otherwise small enough for Goldbach.

Route109's Fourier theorem controls the signed nonboundary sequence

\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\]

and hence can be inserted into the signed correlation

\[
\mathcal E_{R,\mathrm{nb}}(N)
=\sum_{x+y=N}Q_R(x)\nu_R(y).
\tag{7.4}
\]

But one-variable `L^infinity` Fourier cancellation does not control this special coefficient by itself: pairing it with a generic `L^1`/`L^2` norm for the `Q_R` polynomial incurs a power-sized loss, exactly as G153 warned for the analogous simultaneous-prime problem. More importantly, the one-sided dangerous subset in (7.3) is a **positive-parity projection** of (7.4), which discards the Möbius signs responsible for (5.7).

G228 provides a complementary no-escape warning: completing short-divisor sums far enough to make standard BV theorems apply restores reflected fixed-`N` correlations such as `Lambda oplus mu` and, in the PP case, essentially the binary Goldbach asymptotic itself.

Therefore the remaining problem is not another one-variable selector lemma. It is a **fixed-`N`, sign-preserving estimate for the threshold-crossing boundary plus the centered complete-radical exception**, without taking absolute values or parity projections before the useful cancellation has occurred.

No cited theorem currently supplies that estimate.

---

## 8. Independent finite audit

A new checker was written independently under

`outputs/G233/independent_check.py`.

It does not import the Route108/109 parent checkers. It uses formal integer coefficients of the symbols `log p` for all exact `Q_R` identities, so those comparisons do not rely on floating-point logarithms.

It tested:

- direct divisor `Q_R` versus the Route102 `M_R`--`Lambda` form;
- the complete nonboundary trichotomy;
- `s_R(n)<=R => Q_R(n)<=0`;
- real cutoffs, including `1.5, 2.5, 3.7, 5.5, 7.25, 10.5, 29.5, 50.25`;
- all integer endpoints `n<=R` in the tested ranges;
- ordinary negative-product support;
- centered nonboundary sign classification for several positive synthetic singular-series constants;
- repeated prime powers;
- exact selector factorization and uniqueness/zero-term structure;
- finite Fourier equality induced by `nu_R=b_R*a_R`;
- reciprocal harmonic aggregation and the `log(X/s)` macroscopic-uniformity loss.

Preserved output:

```text
G233 exact coefficient audit: PASS (8450 Q checks; 8450 selector checks; 142 real-cutoff n<=R endpoints).
Ordinary negative-support implication: PASS (372801 additive pairs; 26222 negative pairs inspected).
Centered nonboundary classification: PASS (34555 cases; 5440 positive synthetic-S cases).
Finite Fourier factorization nu=b*a: PASS (48 phase/range cases).
```

The parent Route108 and Route109 checkers also printed `PASS` when rerun. Finite computation is corroboration only; the proofs are Sections 1--5 above.

---

## 9. Final classification

- `s_R(n)<=R => Q_R(n)<=0`: **PROVED LEMMA**.
- Exact rough / one-small-prime / multi-small-prime nonboundary trichotomy: **PROVED LEMMA**, including repeated powers and real cutoffs.
- Ordinary negative product forces at least one threshold-crossing side: **PROVED LEMMA**.
- Centered `mu<=0` sign statement for even target: **PROVED LEMMA**.
- Fully rough `mu=+1` centered branch negative for sufficiently large `N`: **PROVED LEMMA**, using `mathfrak S(N)<<loglog N`.
- One-small-prime centered exception has `ell<exp(mathfrak S(N))=(log N)^{O(1)}`: **PROVED LEMMA**.
- Multi-small complete-radical centered positive exception: **REAL / PROVED**, not deletable.
- Exact selector `nu_R=b_R*a_R`: **PROVED LEMMA**, with nonsquarefree proof repair above.
- Arbitrary-log Fourier cancellation for `nu_R` on uniformly macroscopic ranges: **PROVED from Route082/G153**, with only reciprocal harmonic loss.
- Same Fourier estimate on arbitrary subpower ranges: **NOT ESTABLISHED / outside theorem scope**.
- Positive-parity projection inherits the signed Fourier saving: **FALSE as an inference**.
- One-sided support narrowing alone bounds the remaining negative mass: **NO**.
- Strong Goldbach conjecture: **OPEN**.

## Bottom line

Routes108/109 achieve a real and exact structural simplification: away from the small-radical threshold, the ordinary coefficient is never positive, and the centered Möbius support has an exact rough-selector convolution with excellent one-variable Fourier cancellation on macroscopic scales. The surviving negative fixed-`N` problem is therefore more localized than the original high-high packet.

But the localization is **support-level, not estimate-level**. The threshold-crossing boundary remains uncontrolled, the centered multi-small complete-radical positive class is genuinely present, and selecting the dangerous positive parity destroys the signed cancellation that Route109 proves. No Goldbach closure follows.
