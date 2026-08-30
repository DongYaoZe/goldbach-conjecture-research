# G344 RESULT — pivotal-collar averaging deletes a new rough diagonal sector of Route127 Type-II

**Status:** **new partial positive lemma + exact extension no-go.** The hostile-certified pivotal expansion does create one legal averaging direction beyond Route127's actual-modulus Möbius-BV wedge. Inside the derivative Type-II survivor, the representation sector with an `R`-rough first Möbius variable `d`, exact divisibility `d|m`, and long pivotal collar `v>=sqrt(R)` is arbitrary-log negligible. The cancellation comes from the signed collar variable `v`, not from localizing the physical derivative slope `q` or the logarithmic factor `k`.

The same analysis also freezes two exact obstructions to a broad extension: after writing `d=(d,m)D`, any nontrivial complementary modulus `D` is `>R` and therefore longer than the entire collar; and recombining the rough cofactor after the Route127 Type-II projector produces a nonmultiplicative `d,N`-dependent coefficient rather than `r_R`. Current square-root or `20/39` multiplicative-function BV theorems therefore do not close the remaining derivative Type-II aggregate.

Goldbach remains **OPEN**.

Throughout,

\[
R=\exp((\log\log(3N))^3),\qquad L=\log N,
\]

and the even target `N` is fixed and adversarial.

---

## 1. Certified starting point

Route127, hostile-certified by G295/G327/G328, gives

\[
\mathcal B_1(N)=\mathcal T_\partial(N)+O_A(NL^{-A}),
\tag{344.1}
\]

where

\[
\mathcal T_\partial(N)=
\sum_{q\in\mathcal Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}\,(\log(N/q))^{-B}}}
\mu(d)\mu(m)\log k,
\tag{344.2}
\]

and

\[
R<q\le Q_\partial=N^{o(1)},\qquad
P^+(q)\le R,\qquad \operatorname{rad}(q)>R.
\tag{344.3}
\]

The derivative has no `q=1` atom.

G295's exact pivotal factorization is

\[
D_R=\sum_{p\le R}(\log p)(P_p*\eta_{p,R}*r_R),
\tag{344.4}
\]

with

\[
P_p(n)=1_{n=p^e,e\ge1},
\qquad
\eta_{p,R}(v)=\mu(v)1_{R/p<v\le R}1_{(v,p)=1},
\tag{344.5}
\]

and

\[
r_R(z)=\mu(z)1_{P^-(z)>R}.
\tag{344.6}
\]

Equivalently, using `c_R log=beta_R*h_R`, (344.2) may be expanded exactly as

\[
\boxed{
\begin{aligned}
\mathcal T_\partial(N)
={}&\sum_{p\le R}(\log p)
\sum_{e\ge1}
\sum_{\substack{R/p<v\le R\\(v,p)=1}}
\mu(v)
\sum_{\substack{h\ge1\\P^+(h)\le R\\q=p^evh\le Q_\partial}}
\\
&\qquad\qquad\sum_{\substack{dk+qm=N\\
d/(d,q)>\sqrt{N/q}(\log(N/q))^{-B}}}
\mu(d)\mu(m)\log k .
\end{aligned}}
\tag{344.7}
\]

This is the **one exact derivative aggregate**. G344 does not localize `q` or `k` before analysis.

---

## 2. Pivotal representation multiplicity

The pivotal-prime family is not an unaccounted large multiplicity.

For a fixed boundary fiber `y`:

1. if its `R`-small radical `S` is squarefree, every contributing pivot satisfies
   \[
   S/p\le R<S,
   \]
   and its coefficient is
   \[
   (\log p)\mu(S/p)=-(\log p)\mu(S),
   \]
   so **all pivotal contributions on that fiber have the same sign**;
2. if exactly one small prime is repeated, only that repeated prime can contribute;
3. if two or more distinct small primes are repeated, `D_R(y)=0`.

Thus the weighted pivot multiplicity satisfies

\[
\boxed{
\sum_{p\text{ pivotal on }y}\log p
\le \log s_R(y)\le2\log R.}
\tag{344.8}
\]

For absolute reciprocal bookkeeping of the representation (before physical-q regrouping),

\[
\sum_{p\le R}\sum_{e\ge1}\sum_{v\le R}
\frac{(\log p)|\mu(v)|\tau(p^ev)}{p^ev}
\ll(\log R)^3.
\tag{344.9}
\]

Indeed

\[
\sum_{e\ge1}\frac{e+1}{p^e}\ll\frac1p,
\qquad
\sum_{p\le R}\frac{\log p}{p}\ll\log R,
\qquad
\sum_{v\le R}\frac{|\mu(v)|\tau(v)}v\ll(\log R)^2.
\]

The collar restriction only decreases (344.9). The extra smooth factor has

\[
\sum_{P^+(h)\le R}\frac1h
=\prod_{\ell\le R}(1-1/\ell)^{-1}\ll\log R,
\tag{344.10}
\]

an inherited Mertens-product input already used in Routes118/120.

---

## 3. New positive mechanism: the rough `d|m` collar sector

### 3.1 Definition of the sector

Inside the exact survivor (344.7), retain only representation terms satisfying

\[
\boxed{
P^-(d)>R,\qquad d\mid m,\qquad v\ge R^{1/2}.}
\tag{344.11}
\]

Call this contribution `T_diag^long(N)`.

Because `q=p^evh` is `R`-smooth while `d` is `R`-rough,

\[
(d,q)=1.
\tag{344.12}
\]

Hence these terms are genuinely in Route127's **coprime Type-II** geometry: the inherited survivor condition is

\[
d>\sqrt{N/q}(\log(N/q))^{-B}.
\tag{344.13}
\]

Route127's actual-modulus BV cannot estimate them once (344.13) holds.

### 3.2 Exact sign cancellation and new averaging variable

Since a nonzero term has `mu(d)mu(m)!=0` and `d|m`, write

\[
m=dn.
\]

Squarefreeness of `m` forces `(d,n)=1`, and therefore

\[
\boxed{
\mu(d)\mu(m)=\mu(d)\mu(dn)=\mu(n).}
\tag{344.14}
\]

The equation becomes

\[
d(k+qn)=N.
\tag{344.15}
\]

Thus every nonempty term automatically has `d|N`, and after division,

\[
\boxed{
k+p^ehnv=N/d.}
\tag{344.16}
\]

For fixed `(p,e,h,d,n)`, **the pivotal collar variable `v` is now the long signed variable**. There is no progression modulus at all.

The constraints on `v` are intersections of intervals:

- the pivotal collar `R/p<v<=R`;
- a dyadic block `v~V`;
- `v>=sqrt R`;
- `q<=Q_partial`;
- positivity `k>=1`;
- the Type-II condition (344.13).

The last condition is also an interval condition for sufficiently large N. Indeed for `q<=N^{o(1)}`,

\[
q^{-1/2}(\log(N/q))^{-B}
\]

is decreasing in q, since its logarithmic derivative is

\[
-\frac12+\frac{B}{\log(N/q)}<0.
\]

Therefore each dyadic `v` contribution is a genuine interval sum, not an arithmetic sub-selection.

### 3.3 Uniform Mertens estimate with the `p\nmid v` condition

Let

\[
M(X)=\sum_{n\le X}\mu(n),
\qquad
M_p(X)=\sum_{\substack{n\le X\\p\nmid n}}\mu(n).
\]

The classical zero-free region for `zeta(s)`, by standard Perron displacement, gives

\[
M(X)\ll X\exp(-c\sqrt{\log X}).
\tag{344.17}
\]

The restriction `p\nmid n` is exact and costs no new theorem. Splitting the ordinary Mertens sum into `p\nmid n` and `p\mid n` terms gives

\[
M(X)=M_p(X)-M_p(X/p),
\]

hence

\[
\boxed{M_p(X)=M(X)+M_p(X/p).}
\tag{344.18}
\]

Iterate (344.18) until the remaining length is at most `V^{1/2}`. For endpoints `X~V`,

\[
M_p(X)\ll
V\exp(-c'\sqrt{\log V})+V^{1/2}\log V.
\tag{344.19}
\]

Since `V>=R^{1/2}`, define

\[
\varepsilon_R
:=\exp(-c_1\sqrt{\log R})+R^{-1/4}\log R.
\tag{344.20}
\]

Then every relevant interval partial sum is

\[
\ll V\varepsilon_R.
\tag{344.21}
\]

The weight

\[
\log k=\log\bigl(N/d-p^ehnv\bigr)
\]

is monotone on the physical interval and has total variation plus endpoint size `O(L)`. Abel summation therefore gives

\[
\boxed{
\sum_{v\sim V}^{\mathrm{all\ inherited\ interval\ cuts}}
\mu(v)1_{p\nmid v}\log k
\ll L V\varepsilon_R.}
\tag{344.22}
\]

No Cauchy inequality and no positive second moment is used.

### 3.4 Full family-count ledger

For fixed `(p,e,h,d,V)`, positivity in (344.16) gives

\[
n\ll\frac{N}{d p^e h V}.
\tag{344.23}
\]

After applying (344.22), only then taking absolute values in the outer variables gives

\[
\ll
N L\varepsilon_R\frac{\log p}{d p^e h}
\tag{344.24}
\]

per dyadic collar block.

Now restore every outer family:

\[
\sum_{e\ge1}p^{-e}=\frac1{p-1}\ll\frac1p,
\tag{344.25}
\]

\[
\sum_{p\le R}\frac{\log p}{p}\ll\log R,
\tag{344.26}
\]

there are `O(log R)` dyadic `V` blocks, and (344.10) gives another `O(log R)` from `h`.

The `d` family is especially cheap because (344.15) forces `d|N` and `P^-(d)>R`. Since a nonzero Möbius coefficient makes d squarefree,

\[
\begin{aligned}
\sum_{\substack{d\mid N\\P^-(d)>R}}\frac1d
&\le
\prod_{\substack{\ell\mid N\\\ell>R}}(1+1/\ell)\\
&\le
\exp\left(\sum_{\substack{\ell\mid N\\\ell>R}}\frac1\ell\right)\\
&\le
\exp\left(\frac{L}{R\log R}\right)
=1+o(1).
\end{aligned}
\tag{344.27}
\]

Thus

\[
\boxed{
T_{\mathrm{diag}}^{\mathrm{long}}(N)
\ll N L\varepsilon_R(\log R)^3.}
\tag{344.28}
\]

Finally

\[
\log R=(\log\log(3N))^3.
\]

Therefore

\[
L(\log R)^3e^{-c\sqrt{\log R}}=L^{-A}
\]

up to a harmless change of the fixed constant/exponent for every prescribed fixed `A`, and the `R^{-1/4}` term is even smaller. Hence:

\[
\boxed{
\forall A>0,\qquad
T_{\mathrm{diag}}^{\mathrm{long}}(N)
\ll_A N L^{-A}.}
\tag{344.29}
\]

This is the new G344 deletion.

### Why it is genuinely beyond Route127

On this sector `(d,q)=1`, so Route127 sees actual modulus d. But the sector is defined **inside** its survivor, where d already satisfies (344.13), i.e. it lies above the square-root Möbius-BV range. G344 instead uses the exact divisibility `d|m` to make `v` an unmodulated signed variable. Thus (344.29) is not a restatement of the Route127 Type-I deletion.

---

## 4. Exact obstruction to extending the complementary-v mechanism

The preceding mechanism has a sharp arithmetic boundary.

Still assume `P^-(d)>R`, but now let

\[
g=(d,m),\qquad d=gD,\qquad m=gn,\qquad (D,n)=1.
\tag{344.30}
\]

The equation reduces, when nonempty, to a congruence for v modulo the **complementary modulus** D. Because d is R-rough, every prime factor of D is `>R`. Hence

\[
\boxed{D=1\quad\text{or}\quad D>R.}
\tag{344.31}
\]

But the entire pivotal collar has

\[
v\le R.
\tag{344.32}
\]

Therefore if `D>1`, a residue class modulo D contains **at most one collar value v**. There is no nontrivial v-average to which Möbius BV, Siegel–Walfisz, or a zero-free Mertens progression theorem can attach.

Thus:

\[
\boxed{
\text{Within the R-rough d sector, the only genuinely long complementary-v modulus is }D=1,
}
\tag{344.33}
\]

which is exactly `d|m`.

This is an exact obstruction, not an exponent shortfall.

---

## 5. Rough-cofactor BV: an exact projector no-go

A second tempting attack is to recombine the smooth divisor h and the Möbius variable m into

\[
r_R(z)=\sum_{hm=z\atop P^+(h)\le R}\mu(m).
\tag{344.34}
\]

The full derivative aggregate permits (344.34), but Route127's Type-II survivor does not. Fix a pivotal boundary factor

\[
a=p^ev
\]

and a first Möbius variable d. After putting `z=hm`, the projected coefficient is

\[
\boxed{
F_{a,d,N}(z)=
\sum_{hm=z\atop P^+(h)\le R}
\mu(m)
1_{\ d/(d,ah)>\sqrt{N/(ah)}(\log(N/(ah)))^{-B}}.}
\tag{344.35}
\]

The indicator depends on h, so `F_{a,d,N}` depends on `(a,d,N)` and is not multiplicative.

This can be frozen even more sharply on the R-rough fibers. If `P^-(z)>R`, then the only R-smooth divisor h of z is h=1, whence

\[
\boxed{
F_{a,d,N}(z)=
\mu(z)
1_{\ d/(d,a)>\sqrt{N/a}(\log(N/a))^{-B}}.}
\tag{344.36}
\]

Thus whenever the full rough coefficient `r_R(z)` is present in the survivor, its progression modulus is already **above** Route127's square-root threshold. Conversely, in the square-root range where a direct multiplicative-function BV theorem could apply, the h=1 rough fiber has already been deleted by Route127.

This is the **projector no-overlap lemma**:

> The Route127 Type-II projector prevents the full `r_R` convolution from surviving in any region where its natural square-root BV theorem is newly applicable.

So a theorem for `r_R` itself cannot simply be inserted after Route127.

---

## 6. Primary-source multiplicative-function theorem audit

### 6.1 Granville–Shao II: uniform square-root BV

A. Granville and X. Shao, *When does the Bombieri–Vinogradov Theorem hold for a given multiplicative function?*, Forum Math. Sigma 6 (2018), arXiv:1706.05710.

**Theorem 2.1, printed pp.3–4.** For `f` in their class `C` (`|Lambda_f(n)|<=Lambda(n)`), it gives a uniform square-root BV conclusion

\[
Q=\frac{x^{1/2}}{(\log x)^B}
\]

under the displayed prime-restriction BV condition and pointwise Siegel–Walfisz condition; the conclusion has a **max over reduced residue classes**. The paper explicitly introduces Theorem 2.1 because Theorem 1.1 by itself is unsuitable when f depends on the ambient x.

The full rough coefficient

\[
r_R(n)=\mu(n)1_{P^-(n)>R}
\]

is multiplicative and lies in class C: its local logarithmic derivative has coefficient `0` at primes `p<=R` and `-log p` at prime powers over `p>R`.

Hence this theorem is a legitimate candidate for the **unprojected** `r_R`. It nevertheless gives no new Route127 deletion because of the exact no-overlap (344.36): the survivor removes the full rough fiber on the theorem's natural square-root side, and leaves a nonmultiplicative projected coefficient on the other side.

Averaging variable: progression modulus. Target N is not averaged. Primitive/nonprimitive issue: the theorem is stated in terms of reduced residue classes and character corrections/SW hypotheses, not the all-residue formulation of Murty–Vatwani.

### 6.2 Granville–Shao I beyond the square-root barrier

A. Granville and X. Shao, *Bombieri–Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, Adv. Math. 350 (2019), arXiv:1703.06865.

**Theorem 1.8, printed p.8.** For `f in C`, fixed `delta,epsilon>0`, and a common residue parameter satisfying `1<=|a|<<Q`, it reaches

\[
Q\le x^{20/39-\delta}
\]

but its general-f bound is only

\[
\sum_{q\sim Q,(a,q)=1}|\Delta(f,x;q,a)|
\ll \frac{x}{(\log x)^{1-\varepsilon}}
\tag{344.37}
\]

when the stated `1`-Siegel–Walfisz criterion removes the exceptional characters.

It does not attach to G344 for two independent reasons.

1. In the rough-cofactor congruence, after `g=(a,d)` one has
   \[
   a_0z\equiv N/g\pmod D.
   \]
   Solving for z produces the class `(N/g)a_0^{-1} (mod D)`, which varies with D. Theorem 1.8 is not a max-over-residues theorem. Replacing z by `a_0z` changes the coefficient to `r_R(w/a_0)1_{a_0|w}`, which is outside class C.
2. Even ignoring the residue mismatch, (344.37) saves less than one full logarithm. The G344 aggregate carries an outer `log k<=L`, so this estimate cannot yield `o(N)` after the required family restoration.

**Theorem 1.9, printed p.8**, does give arbitrary fixed powers of `log x` beyond the root, but assumes f is supported on `y`-smooth integers. `r_R` is instead supported on integers with **no prime factor <=R**. Thus Theorem 1.9 has the opposite support geometry.

No current audited Granville–Shao theorem therefore extends (344.29) to the remaining Type-II packet.

---

## 7. Pivotal-prime averaging itself: why no prime theorem closes the complement

The pivotal prime p must remain inside the one signed aggregate, but it is not intrinsically oscillatory:

- on a squarefree boundary fiber all pivotal p contributions have the same sign by (344.8);
- on a one-repeated-prime fiber the pivot is unique.

On the complementary small-collar side `v<sqrt R`, the inequality `R/p<v` forces

\[
p>\sqrt R.
\]

For `e=1`, summing p by a prime-in-progressions theorem produces a **principal term**, not a zero-mean cancellation. The signs still sit in `mu(v)`, `mu(m)`, and `mu(d)`, and G344 finds no identity canceling that principal contribution inside the exact derivative Type-II aggregate.

The full prime-power family `e>=1` also has to be restored. For `p>sqrt R`, `e>=2` has small reciprocal mass, but removing those terms does not address the main `e=1` principal term. Equivalently, summing the `p^e` family against the Möbius cofactor is a truncated `Lambda*mu` convolution; the full identity `Lambda*mu=-mu log` shows why prime averaging alone tends to recycle a Möbius boundary rather than create a free cancellation.

Hence no legal prime-variable reciprocal/AP theorem was found that deletes the `v<sqrt R` complement while preserving fixed N and the full signed aggregate.

---

## 8. Reusable statements

### Lemma A — rough diagonal pivotal-collar deletion

Let `T_partial(N)` be the Route127 derivative Type-II survivor in its exact pivotal representation (344.7). Restrict to representation terms satisfying

\[
P^-(d)>R,\qquad d\mid m,\qquad v\ge R^{1/2}.
\]

Then for every fixed `A>0`, uniformly for every sufficiently large fixed even N,

\[
\boxed{
T_{\mathrm{diag}}^{\mathrm{long}}(N)
\ll_A N(\log N)^{-A}.}
\]

The proof uses only the exact sign identity (344.14), the forced divisor relation `d|N`, long Mertens cancellation in the collar variable v, Abel summation for `log k`, and the explicit outer-family ledger (344.25)–(344.27). It does not localize q or k and does not use Cauchy/BDH.

### Lemma B — complementary-modulus dichotomy

Within the same `P^-(d)>R` pivotal representation, write `g=(d,m)`, `d=gD`. Then

\[
D=1\quad\text{or}\quad D>R.
\]

Since `v<=R`, every `D>1` residue class contains at most one collar value. Therefore the only nontrivial long-v complementary-modulus sector is `D=1`, i.e. `d|m`.

### Lemma C — rough-cofactor projector no-overlap

For a fixed pivotal boundary factor `a=p^ev`, the h/m recombination inside Route127 is (344.35), not `r_R`. On an R-rough fiber z it equals (344.36). Consequently the full `r_R` coefficient is present only when its natural modulus is already on the Type-II side of Route127's square-root frontier. Any theorem applied to the full `r_R` after Route127 therefore has no new square-root overlap.

---

## 9. Finite exact checker

`outputs/G344/CHECKER.py` verifies the algebra of Lemma A on finite ranges.

For

\[
R\in\{3,5,7,11\},\qquad 20\le N\le120\text{ even},
\]

with a finite `Q<=min(N-1,R^3)` and the diagnostic survivor condition `d^2q>N` (the `B=0` version), it compares:

1. direct pivotal tuples with `P^-(d)>R`, `d|m`, `v^2>=R`, `dk+qm=N`;
2. the reparameterized tuples with `m=dn`, `d|N`, `k+qn=N/d`;
3. the exact sign identity `mu(d)mu(m)=mu(n)`.

Output:

```text
OK: exact d|m rough-sector reparameterization/sign checked on 204 (R,N) pairs
```

This checker verifies the finite algebra/bijection, not the infinite analytic Mertens estimate.

---

## 10. Primary-source ledger

### Mossinghoff–Trudgian–Yang 2024

Michael J. Mossinghoff, Timothy S. Trudgian, Andrew Yang, *Explicit zero-free regions for the Riemann zeta-function*, Research in Number Theory **10** (2024), article 11, DOI `10.1007/s40993-023-00498-y`.

- Exact input: **Theorem 1.3, printed p.3 of the article/PDF**, equation (1.7).
- Statement: `zeta(s)` has no zeros for `|t|>=2` and
  \[
  \sigma\ge1-\frac1{5.558691\log|t|}.
  \]
- G344 use: standard Perron/`1/zeta` contour displacement, at height `exp(sqrt(log X))`, to obtain the weaker classical consequence `M(X)<<X exp(-c sqrt(log X))` needed in (344.17).
- Averaging variable: none. No arithmetic progression and no target average.
- Fixed-N uniformity: the resulting Mertens estimate is an absolute one-variable estimate, so fixed Goldbach N enters only through the chosen scale `R`.

Murty–Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), printed p.114, independently records this same classical Mertens-scale estimate; p.115 Proposition 3 records the all-residue maximal Möbius BV already inherited by Route127.

### Granville–Shao 2018

Andrew Granville, Xuancheng Shao, *When does the Bombieri–Vinogradov Theorem hold for a given multiplicative function?*, Forum Math. Sigma **6** (2018), e15; arXiv:1706.05710.

- Exact theorem audited: **Theorem 2.1, printed pp.3–4**.
- Coefficient hypothesis: multiplicative `f in C`, i.e. `|Lambda_f(n)|<=Lambda(n)`, plus its displayed prime-restriction BV and pointwise SW hypotheses.
- Averaging variable: progression modulus `q<=sqrt(x)/(log x)^B`; conclusion maximizes over reduced residue classes.
- Primitive/nonprimitive: character formulation uses primitive exceptional characters, but the displayed conclusion is over reduced residue classes; it is not an all-residue theorem.
- G344 outcome: full `r_R` is in C, but the Route127 projector replaces it by nonmultiplicative `F_{a,d,N}`; exact no-overlap (344.36) blocks the attachment.

### Granville–Shao 2019

Andrew Granville, Xuancheng Shao, *Bombieri–Vinogradov for multiplicative functions, and beyond the x^{1/2}-barrier*, Advances in Mathematics **350** (2019), 1009–1070; arXiv:1703.06865.

- **Theorem 1.8, printed p.8:** general class-C function, `Q<=x^{20/39-delta}`, one common residue integer `a` with `1<=|a|<<Q`; under the 1-SW condition the unmodified discrepancy has only `x/(log x)^{1-epsilon}` family saving.
- **Theorem 1.9, printed p.8:** arbitrary-log saving in the same beyond-root range, but only for a multiplicative function supported on `y`-smooth integers and after its stated exceptional-character/SW conditions.
- G344 mismatches: modulus-dependent residue after inversion; insufficient general-f logarithmic saving; opposite smooth-vs-rough support for Theorem 1.9.

### Withdrawn source guardrail

Dong–Robles–Zeindler arXiv:2601.00292 v1 was **not used**. Route132 and the G344 task explicitly forbid its withdrawn bilinear Kloosterman-fraction claim.

---

## 11. Verdict and remaining theorem target

G344 makes a small but genuine advance on H4:

\[
\boxed{
\text{Route127 Type-II}
\quad\supset\quad
\text{R-rough }d\mid m,\ v\ge\sqrt R
\quad\text{is deleted to }O_A(NL^{-A}).}
\]

It also identifies why this mechanism stops exactly where it does:

1. `d/(d,m)>1` in the R-rough sector forces complementary modulus `>R`, so the collar has no averaging length;
2. the full rough-cofactor recombination is destroyed by the Route127 Type-II projector before any square-root multiplicative-function BV theorem can be applied;
3. current beyond-root Granville–Shao input has both a residue-interface mismatch and, for general rough-supported f, insufficient logarithmic saving;
4. pivotal-prime averaging itself has no same-fiber sign cancellation and leaves an uncontrolled prime principal term on the small-v complement.

Thus the full derivative Type-II aggregate remains open. A genuinely stronger theorem would have to exploit the remaining coupled `(p,v,m,d,k)` signs without ordinary q/k localization, or control a modulus-dependent projected rough coefficient rather than the full multiplicative `r_R`.

## Goldbach

**OPEN.**
