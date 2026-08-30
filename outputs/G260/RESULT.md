# G260 - Vaughan identity attack B (independent hostile duplicate)

Date: 2026-08-30
Role: adversarial / exploratory
Status tags used below: `proved_lemma`, `literature`, `open`, `negative_certificate`.

## Verdict

**Verdict: partial region + negative certificate.**

A two-parameter Vaughan decomposition does give one genuine structural gain: after choosing the two Vaughan cutoffs at the fourth-root scale attached to the all-residue Mobius Bombieri-Vinogradov threshold, every low-actual-modulus Vaughan piece is `o(N/log N)` (indeed arbitrary-log small except for a tiny endpoint), and for the isolated `q=1` selector atom the survivor has both multiplicative coordinates in the window

\[
N^{1/4}(\log N)^{-O(1)}<d,t<N^{3/4}(\log N)^{O(1)}.
\]

However the survivor is exactly a fixed-target bivariate two-Mobius correlation

\[
\boxed{
\sum_{d>W}\mu(d)\sum_{t>W}\gamma_W(t)\mu(N-dt),
\qquad
\gamma_W(t):=\sum_{r\mid t,\ r>W}\Lambda(r),
}
\tag{G260.1}
\]

with `dt<N`, `0<=gamma_W(t)<=log t`, and fixed even target `N`. Thus Vaughan's extra factor does **not** create an independent average over the Goldbach target. Cauchy in either multiplicative variable does not close the problem: in the cleanest orientation it produces off-diagonal sums

\[
\boxed{
C_{t_1,t_2}(N;D)
=\sum_{d\asymp D}\mu(N-dt_1)\mu(N-dt_2),
}
\tag{G260.2}
\]

(up to interval endpoints), which are fixed-`N` parallel-linear Chowla-type correlations. The diagonal loss is harmless in the canonical Vaughan range; the off-diagonal is the first exact obstruction.

So the hostile conclusion is not “Vaughan gives no extra variable.” It gives a real `t`-average, but after the legal Type-I deletion the exact object is the same fixed-target bivariate polynomial Mobius geometry already isolated in Routes 111/117/121/122. No currently audited theorem turns this average into the required pointwise `o(N/log N)` estimate.

Goldbach remains **OPEN**.

---

## Averaging source

The only new averaging family supplied by Vaughan is the internal factorization of the prime-side variable.

For fixed `q`, define

\[
S_q(N):=\sum_{m\ge1,\ qm<N}\mu(m)\Lambda(N-qm),
\qquad X_q:=N/q.
\tag{G260.3}
\]

For real cutoffs `U,V>=1`, write `mu_{<=U}(d)=mu(d)1_{d<=U}`, and similarly for `Lambda_{<=V}`. From

\[
\log=\Lambda*1,\qquad \mu*1=\varepsilon,
\]

one gets, by pure convolution algebra,

\[
\boxed{
\Lambda
=\Lambda_{\le V}
+\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1.
}
\tag{G260.4}
\]

Indeed

\[
\mu_{>U}*\Lambda_{\le V}*1
=(\mu-\mu_{\le U})*\Lambda_{\le V}*1
=\Lambda_{\le V}-\mu_{\le U}*\Lambda_{\le V}*1.
\]

I also checked (G260.4) numerically for all `n<=100` for several independent `(U,V)` pairs; this was only a sign sanity check, not part of the proof.

Inserting (G260.4) into (G260.3) gives exactly

\[
S_q=E_0+T_1-T_2+T_{II},
\tag{G260.5}
\]

where

\[
E_0
=\sum_{qm<N}\mu(m)\Lambda_{\le V}(N-qm),
\tag{G260.6}
\]

\[
T_1
=\sum_{d\le U}\mu(d)
\sum_{dk+qm=N}\mu(m)\log k,
\tag{G260.7}
\]

\[
T_2
=\sum_{d\le U}\mu(d)
\sum_{r\le V}\Lambda(r)
\sum_{drk+qm=N}\mu(m),
\tag{G260.8}
\]

and

\[
T_{II}
=\sum_{d>U}\mu(d)
\sum_{r>V}\Lambda(r)
\sum_{drk+qm=N}\mu(m).
\tag{G260.9}
\]

Thus the Vaughan “extra average” is the pair `(d,r)` (or, after `t=rk`, the pair `(d,t)`). There is **no average in `N`** anywhere in (G260.5)-(G260.9).

---

## Fixed-N audit

### 1. Exact actual modulus for `T_1`

Fix `q,d` in (G260.7), and put

\[
g=(d,q),\qquad a=d/g,\qquad q_0=q/g.
\]

The equation `dk+qm=N` has no solution unless `g|N`. If `g|N`, write `N_0=N/g`. Since `(a,q_0)=1`, the Mobius variable lies in the single residue class

\[
\boxed{
m\equiv N_0 q_0^{-1}\pmod a.}
\tag{G260.10}
\]

The class need **not** be primitive: its gcd with `a` is `gcd(N_0,a)`, which can be larger than one. This is why the all-residue version of Mobius Bombieri-Vinogradov is essential.

The endpoint is

\[
1\le m\le (N-d)/q<X_q,
\]

and the logarithmic weight is

\[
w_{d,q}(m)=\log\frac{N-qm}{d}.
\]

It is monotone on the allowed interval, has supremum `O(log N)`, and total variation `O(log N)`. Abel summation therefore gives

\[
\left|
\sum_{dk+qm=N}\mu(m)\log k
\right|
\ll L\,
\max_{Y\le X_q}
\left|
\sum_{\substack{m\le Y\\m\equiv b\ (a)}}\mu(m)
\right|,
\tag{G260.11}
\]

with `L=log N` and a possibly nonprimitive `b`.

For fixed `a`, the map `d -> (a,g)` has `g|q` and hence multiplicity at most `tau(q)`. Thus the part with

\[
a=d/(d,q)\le H_q
\]

costs at most

\[
\ll L\tau(q)\sum_{a\le H_q}
\max_{b\pmod a}\max_{Y\le X_q}
\left|\sum_{m\le Y,\ m\equiv b(a)}\mu(m)\right|.
\tag{G260.12}
\]

No reduced-residue assumption has been inserted.

### 2. Exact actual modulus for `T_2`

Group **before taking absolute values** by

\[
D=dr,
\qquad
\alpha_{U,V}(D)
:=\sum_{\substack{dr=D\\d\le U,\ r\le V}}\mu(d)\Lambda(r).
\tag{G260.13}
\]

The coefficient has the elementary bound

\[
|\alpha_{U,V}(D)|
\le\sum_{r\mid D}\Lambda(r)
=\log D.
\tag{G260.14}
\]

Then

\[
T_2=\sum_D\alpha_{U,V}(D)
\sum_{Dk+qm=N}\mu(m).
\tag{G260.15}
\]

For fixed `D`, if `h=(D,q)` does not divide `N` there is no solution. Otherwise `m` is one residue class modulo

\[
\boxed{A=D/(D,q).}
\tag{G260.16}
\]

Again it may be nonprimitive. For fixed `A`, possible `D=A h` are indexed by divisors `h|q` satisfying the gcd compatibility, so there are at most `tau(q)` of them. Therefore the part `A<=H_q` obeys the same Mobius-BV majorant as (G260.12), with one factor `L` from (G260.14).

This grouping is important: taking absolute values over `(d,r)` first would create an unnecessary pair-counting loss. The exact identity `sum_{r|D}Lambda(r)=log D` prevents it.

### 3. The same actual modulus controls the Vaughan Type-II term

Likewise define

\[
\beta_{U,V}(D)
:=\sum_{\substack{dr=D\\d>U,\ r>V}}\mu(d)\Lambda(r),
\qquad
|\beta_{U,V}(D)|\le\log D.
\tag{G260.17}
\]

Then the subrange of `T_{II}` with

\[
D/(D,q)\le H_q
\]

is also controlled by the same all-residue Mobius-BV sum. Therefore Vaughan does **not** manufacture a new modulus: after exact regrouping, the analytic modulus is always the product divisor divided by its gcd with the selector dilation `q`.

This is the first “modulus conservation” no-go.

### 4. Canonical cutoffs

Let the maximal all-residue Mobius-BV theorem be used with enough spare logarithms and define

\[
H_q:=X_q^{1/2}(\log X_q)^{-B},
\qquad
W_q:=H_q^{1/2}
=X_q^{1/4}(\log X_q)^{-B/2}.
\tag{G260.18}
\]

Choose

\[
U_q=V_q=W_q.
\tag{G260.19}
\]

Then:

- every `T_1` modulus satisfies `d/(d,q)<=d<=W_q<H_q`;
- every `T_2` product satisfies `D=dr<=W_q^2=H_q`, hence `D/(D,q)<=H_q`;
- the portion of `T_{II}` with `D/(D,q)<=H_q` is also deleted by the same theorem;
- only `T_{II}` with `d,r>W_q` and `D/(D,q)>H_q` survives.

Thus this choice is the cleanest possible use of the available BV theorem: it pushes all hard mass into one Vaughan Type-II object rather than leaving an earlier hard Type-I slice.

For `q=1` there is no gcd rescue. Since `d>W_1` and `r>W_1`, automatically `dr>H_1`, so the complete `q=1` survivor is simply (G260.9).

### 5. Reassembly of the isolated `q=1` survivor

Put

\[
W:=W_1=N^{1/4}L^{-B/2},
\qquad
\gamma_W(t):=\sum_{\substack{r\mid t\\r>W}}\Lambda(r).
\tag{G260.20}
\]

Combining `t=rk` gives the exact identity

\[
\boxed{
T_{II,1}(N)
=\sum_{\substack{d>W,\ t>W\\dt<N}}
\mu(d)\gamma_W(t)\mu(N-dt).
}
\tag{G260.21}
\]

Moreover

\[
0\le\gamma_W(t)\le\sum_{r\mid t}\Lambda(r)=\log t.
\tag{G260.22}
\]

Because both `d,t>W` and `dt<N`, both coordinates lie below `N/W`. Hence

\[
N^{1/4}L^{-B/2}<d,t<N^{3/4}L^{B/2}.
\tag{G260.23}
\]

This is a real positive localization: the extreme multiplicative wings disappear. But the target `N` is still fixed, and the two signed factors are still

\[
\mu(d)\mu(N-dt).
\]

This is precisely the fixed-target bivariate polynomial pair from the Route122 obstruction, now with the explicit Vaughan weight `gamma_W(t)`.

---

## Quantitative ledger

The required theorem-scale target is

\[
\boxed{o(N/L).}
\tag{G260.24}
\]

### Selector inputs inherited from Route118

For the reflected selector face,

\[
\mathcal P_R(N)=\sum_{q\le Q_A}c_R(q)S_q(N)+O_A(NL^{-A}),
\tag{G260.25}
\]

where `Q_A=N^{o(1)}` and, on the retained range,

\[
\sum_q\frac{|c_R(q)|}{q}\ll(\log R)^2,
\qquad
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4.
\tag{G260.26}
\]

These are project-certified Route118 inputs, not newly imported literature claims.

Since `q<=Q_A=N^{o(1)}`, one has `log X_q=(1+o(1))L` uniformly.

### Endpoint term `E_0`

Trivially

\[
|E_0(q)|
\le\sum_{\substack{n\le V_q\\n\equiv N(q)}}\Lambda(n)
\le (V_q/q+1)L.
\tag{G260.27}
\]

With `V_q=W_q`, (G260.26) and `sum_{q<=Q}|c_q| <= Q sum |c_q|/q` give

\[
\sum_{q\le Q_A}|c_R(q)E_0(q)|
\ll N^{1/4+o(1)}+Q_A L(\log R)^2
=o(N/L).
\tag{G260.28}
\]

No cancellation is used here.

### `T_1`, `T_2`, and small-actual-modulus `T_{II}`

The verified all-residue maximal Mobius-BV theorem gives, for every desired fixed `A_0`, a fixed `B=B(A_0)` such that

\[
\sum_{a\le X^{1/2}/(\log X)^B}
\max_{b\pmod a}\max_{Y\le X}
\left|\sum_{n\le Y,\ n\equiv b(a)}\mu(n)\right|
\ll_{A_0}X(\log X)^{-A_0}.
\tag{G260.29}
\]

Equations (G260.12)-(G260.17) therefore give, after choosing `A_0` with spare powers,

\[
|T_{1,q}^{\rm BV}|+|T_{2,q}^{\rm BV}|+|T_{II,q}^{\rm small\ actual\ modulus}|
\ll_{A_0}
\frac{N}{q}L^{-A_0+1}\tau(q).
\tag{G260.30}
\]

Summing against `|c_R(q)|` and using (G260.26), the total is

\[
\ll_{A}NL^{-A}
\tag{G260.31}
\]

for any prescribed final `A`, after asking for enough spare logarithms in (G260.29). This is a legal absolute-value step because the exact reciprocal selector coefficient moment has already quantified the loss.

### Canonical survivor

Thus with (G260.18)-(G260.19),

\[
\boxed{
\mathcal P_R(N)
=\sum_{q\le Q_A}c_R(q)
\!\!\sum_{\substack{d>W_q,\ r>W_q,\ k,m\ge1\\
drk+qm=N\\
dr/(dr,q)>H_q}}
\mu(d)\Lambda(r)\mu(m)
+o(N/L).
}
\tag{G260.32}
\]

This is the positive Vaughan region. It is stronger than a mere prose restatement because all actual moduli, gcds, and coefficient multiplicities are explicit.

### Cauchy ledger on the `q=1` atom

Take a dyadic block of (G260.21):

\[
B_{D,T}
=\sum_{d\asymp D}\mu(d)
\sum_{t\asymp T,\ dt<N}\gamma_W(t)\mu(N-dt).
\tag{G260.33}
\]

Cauchy in `d` gives

\[
|B_{D,T}|^2
\le D\sum_{d\asymp D}
\left|\sum_{t\asymp T,\ dt<N}
\gamma_W(t)\mu(N-dt)\right|^2.
\tag{G260.34}
\]

After expansion, the diagonal `t_1=t_2` contributes at most

\[
D\cdot (DTL^2)=D^2TL^2.
\tag{G260.35}
\]

Therefore its contribution to `|B_{D,T}|` is at most

\[
D\sqrt{T}\,L
\le \sqrt{DN}\,L
\le \frac{N L}{\sqrt W}
=N^{7/8}L^{1+B/4}
=o(N/L).
\tag{G260.36}
\]

So the diagonal is **not** the obstruction.

The off-diagonal is controlled by the family

\[
C_{t_1,t_2}(N;D)
:=\sum_{d\in I(t_1,t_2)}
\mu(N-dt_1)\mu(N-dt_2),
\tag{G260.37}
\]

where `I(t_1,t_2)` is the relevant dyadic interval intersected with the two positivity conditions. The two Mobius arguments satisfy the fixed-target affine relation

\[
t_2(N-dt_1)-t_1(N-dt_2)=(t_2-t_1)N.
\tag{G260.38}
\]

Thus fixing `N` remains fatal: Cauchy has not produced a free average in the additive target; it has produced a family of two parallel one-variable affine Mobius forms with the same fixed intercept `N`.

If one now takes termwise absolute values and uses only `|C_{t_1,t_2}|<=D`, then

\[
|B_{D,T}|
\ll DTL\le NL,
\tag{G260.39}
\]

which misses the desired `N/L` scale by two logarithmic powers even before summing dyadic boxes.

For orientation, a uniform bound of the schematic strength

\[
|C_{t_1,t_2}(N;D)|
\ll D L^{-4-\delta}
\tag{G260.40}
\]

(with enough additional spare logarithms for dyadic summation) would make the off-diagonal harmless. But (G260.40) is itself an unproved pointwise fixed-target Chowla-type statement in a growing two-slope family. No such theorem is imported or assumed here.

---

## Why changing Vaughan parameters does not remove the obstruction

For `q=1`, let

\[
H=N^{1/2}L^{-B}
\]

be the largest modulus range supplied by the audited Mobius-BV theorem.

There is a simple parameter trichotomy.

1. **If `U>H`**, then `T_1` itself contains the uncontrolled slice
   \[
   \sum_{H<d\le U}\mu(d)
   \sum_{dk+m=N}\mu(m)\log k,
   \]
   which is already the fixed-target two-Mobius core.

2. **If `U<=H` but `UV>H`**, then the second Type-I decomposition reaches physical products `D=dr>H`. Any nonzero grouped coefficient on that large-product range lies outside the direct `q=1` BV modulus window. Thus separate termwise BV deletion is no longer a complete argument; one must either exploit cancellation in those grouped coefficients / between Vaughan pieces, or estimate another fixed-target two-sign range by new input. This is an interface obstruction, not a claim that every `D>H` coefficient is nonzero.

3. **If `U<=H` and `UV<=H`**, the two Type-I components are BV-removable. After those proved estimates and the small endpoint bound, the only unresolved theorem-scale contribution is `T_{II}`. The symmetric choice `U=V=sqrt(H)` maximizes the lower bounds on both Type-II factors and yields (G260.21).

Therefore Vaughan cutoffs can **repartition** where the unresolved fixed-`N` two-sign geometry appears. Using only separate applications of the available actual-modulus Mobius-BV theorem, the clean choice is `U=V=sqrt(H)`, which pushes the entire unresolved part into the single Type-II survivor (G260.21). This is the second no-go statement; it does not exclude cancellations obtained by recombining Vaughan pieces in some genuinely new way.

For `q>1`, gcds may lower an individual actual modulus from `D` to `D/(D,q)`, and G260 explicitly exploits that favorable effect. But the selector has the isolated atom `q=1`, where no gcd reduction exists. By Route121's support-gap localizer criterion, any proposed theorem stable under ordinary smooth/dyadic localization in `q` must therefore handle this `q=1` survivor. A theorem for only the one fixed signed selector aggregate could still exploit global cancellation between the `q=1` atom and `q>R` correction band; G260 does **not** rule that out.

---

## Primary-source ledger

### External theorem actually used

**Primary source:** H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. **122** (1971), 327-341, **Korollar 1, p. 328** (DOI `10.1007/BF01110168`).

I followed the EuDML full-text link to the Göttingen Digitalisierungszentrum (GDZ) scan and visually inspected printed p. 328. A copy of that primary-source page is retained at `outputs/G260/sources/siebert_wolke_p328.jpg`. Korollar 1 states, in the paper's notation, that for every `A>0` there is `B=B(A)>0` such that

\[
\boxed{
\sum_{k\le x^{1/2}/(\log x)^B}
\max_{l\pmod k}\max_{y\le x}
\left|\sum_{\substack{n\le y\\n\equiv l\pmod k}}\mu(n)\right|
\ll \frac{x}{(\log x)^A}.
}
\]

The scan makes the two points most important for this task explicit: `max_l` is over residue classes modulo `k` with **no** coprimality restriction, and `max_{y<=x}` is present. The modulus limit is exactly the square-root Bombieri-Vinogradov range with a fixed logarithmic loss; `B` depends on the prescribed fixed `A`.

**Independent modern cross-check:** M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111-123, Proposition 3, p. 115. I independently inspected the local paper `literature/murty_vatwani_chowla.pdf` and visually checked p. 115. Proposition 3 reproduces the same estimate, explicitly attributing it to Corollary 1 of Siebert-Wolke.

Audit points required by G260:

- original theorem/page: Siebert-Wolke, Korollar 1, printed p. 328;
- independent restatement/page: Murty-Vatwani, Proposition 3, p. 115;
- endpoint: `max_{y<=x}` is present in both inspected statements;
- residue classes: `max_{l (mod k)}` / `max_{a (mod q)}` with **no** `(l,k)=1` or `(a,q)=1` condition, so nonprimitive classes are permitted;
- modulus range: `k<=x^{1/2}/(log x)^B`;
- uniformity: residue and endpoint maxima occur inside the modulus sum;
- coefficients/weights: the theorem is unweighted in the progression variable, so G260 first performs Abel summation for `log k` and exact grouping for divisor coefficients;
- dependence: `B` depends on the desired fixed `A`, not on `N`; G260 chooses `A` first with spare logarithms and then fixes `B`;
- fixed target: the theorem itself does not average the Goldbach target. It is applied to the `m` progression after fixing `N,q,d` (or `N,q,D`), so it is legal for each fixed `N`.

No external Vaughan theorem was used: identity (G260.4) was derived directly from convolution identities. No external Chowla-type theorem was used in the negative certificate.

### Project inputs used

- Route116: reduction of the nonboundary problem to the reflected selector face `P_R(N)`.
- Route118: `nu_R=c_R*mu`, high-`q` tail, and reciprocal coefficient moments (G260.26).
- Route121: `q=1` is an isolated selector-support atom; localization-stable theorems inherit the `q=1` hard slice.
- Routes111/117/122: comparison target showing that the fixed-target two-Mobius bivariate geometry is the already recognized central obstruction.

G259 RESULT/TRACE was **not read**.

---

## Reusable statement

### Lemma (Vaughan fourth-root reduction with actual-modulus audit)

Let `N` be fixed, `q>=1`, `X_q=N/q`, and suppose the all-residue maximal Mobius-BV estimate (G260.29) is available up to

\[
H_q=X_q^{1/2}(\log X_q)^{-B}.
\]

Set `W_q=H_q^{1/2}` and apply the exact Vaughan identity (G260.4) with `U=V=W_q` to `S_q(N)`.

Then:

1. the small-`Lambda` endpoint is `O((W_q/q+1)log N)`;
2. the entire first Type-I term is bounded through progression moduli `d/(d,q)<=H_q`;
3. after grouping `D=dr`, the entire second Type-I term is bounded through progression moduli `D/(D,q)<=H_q`, with coefficient loss at most `log D` and gcd multiplicity at most `tau(q)`;
4. the Type-II subrange `D/(D,q)<=H_q` is bounded identically;
5. the only survivor is

\[
\boxed{
\sum_{\substack{d>W_q,\ r>W_q,\ k,m\ge1\\
drk+qm=N\\
dr/(dr,q)>H_q}}
\mu(d)\Lambda(r)\mu(m).
}
\tag{G260.41}
\]

For the selector aggregate of Route118, the reciprocal coefficient moment `sum |c_R(q)|tau(q)/q << (log R)^4` makes all deleted pieces `O_A(NL^{-A})` after spare logs, and the endpoint is `o(N/L)`.

For `q=1`, (G260.41) reassembles exactly to (G260.21), a bivariate fixed-target two-Mobius correlation with both multiplicative coordinates between fourth-root and three-quarter-root scales up to logarithms.

**Status:** `proved_lemma` from the exact Vaughan algebra plus the source-verified Mobius-BV theorem and the project-certified selector coefficient moments.

### No-go (Cauchy does not make the new average free)

In a dyadic block of the `q=1` survivor, Cauchy in `d` has a diagonal contribution `o(N/L)` in the canonical range, but its off-diagonal is the fixed-target family (G260.37). Trivial absolute bounds give only `O(NL)`. Therefore any Cauchy-based closure must import a genuinely new pointwise/averaged theorem for these parallel-linear two-Mobius correlations; Vaughan's identity and the existing Mobius-BV input alone do not supply it.

**Status:** `negative_certificate` for the claim that Vaughan identity itself creates a currently usable extra average.

---

## Goldbach

**OPEN.** G260 proves no Goldbach closure. It supplies a legal positive Vaughan localization and identifies the earliest exact fixed-`N` obstruction after all presently justified Type-I deletions.
