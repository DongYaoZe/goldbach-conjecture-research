# G554 TRACE — blind hostile duplicate of G553 large-cross-gcd I30 component

Date: 2026-08-31
Durable child: `goldbach-g554-260831`
Logical session: `s_7a5554571e4ae1629b82a2a8`

## T00 — protocol, bind, and blind fence

Task packet: `tasks/G554.md`, SHA-256

`95696e7260a5e58571a2faca9235ca9c0990cac290626adab932e00db32b7b85`.

Research protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

The first attempted old-batch bind

`goldbach-g554-260830`

returned `unknown child dispatch`. The current-batch durable id

`goldbach-g554-260831`

then bound successfully to logical session `s_7a5554571e4ae1629b82a2a8`.

The task imposed a strict blind fence. Before freezing `PROVISIONAL.md`, G554 did **not** read:

- `outputs/G553/RESULT.md`;
- `outputs/G553/TRACE.md`;
- Route239;
- Route240;
- any synthesis derived from G553.

The allowed independent proof base read before freeze was:

- Route214, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`;
- G501 RESULT, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`;
- G540 RESULT, SHA-256 `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`;
- G541 RESULT, SHA-256 `4f5fe009b95e990a4eabbf45b996125c73be4d52df1820d1131d4c267e32c510`.

The independent derivation was frozen read-only as

`outputs/G554/PROVISIONAL.md`

with SHA-256

`04F7C0016C8878F69FB0539EF19738737E71FFED3C0E8ADABF8660B9C79BF083`.

Only after that freeze were G553/Route239/Route240 opened.

No Lean/lake. No push. Fixed adversarial even `N` throughout; no target averaging.

---

## T01 — certified starting packet and second-moment target

Route214/G501 leaves the hostile-certified balanced I30 Type-II packet, after all subpower packet parameters have been frozen, in the form

\[
W_C=
\sum_{l\asymp P^{1/2}}\sum_{m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\tag{T1.1}
\]

where:

- `A` is fixed on the packet and `|A|<=P^(2+o(1))` at material frequency;
- `alpha_l,beta_m` are divisor-bounded and independent of `C` after the certified Route214 scalar/twist removal;
- inverses are restricted by `(C,lm)=1`;
- the physical transformed modulus family is injective after short parameters are frozen and may be enlarged to all integers `C~P` for a positive upper bound;
- principal/zero/nonprimitive/prime-power and endpoint pieces were already separated in Route214/G501 and are not reclassified here.

G540/G541 isolate the sufficient balanced second-moment target

\[
\boxed{
\mathcal M:=\sum_{C\asymp P}|W_C|^2
\ll P^{11/4-\delta}
}
\tag{T1.2}
\]

for some fixed `delta>0`. The natural generic scale is `P^(3+o(1))`.

For organization define

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\tag{T1.3}
\]

Divisor-bounded coefficients and product representation multiplicity give

\[
|\gamma_n|\le P^{o(1)},
\qquad
\sum_n|\gamma_n|^2\le P^{1+o(1)}.
\tag{T1.4}
\]

Opening the square gives

\[
\mathcal M^{off}
=
\sum_{n_1\ne n_2}
\gamma_{n_1}\overline{\gamma_{n_2}}
\sum_{C\asymp P\atop(C,n_1n_2)=1}
 e_C(A\bar n_1)e_C(-A\bar n_2).
\tag{T1.5}
\]

The diagonal `n_1=n_2` is only

\[
\ll P\sum_n|\gamma_n|^2
=P^{2+o(1)},
\tag{T1.6}
\]
so it lies far below (T1.2) and is excluded before the off-diagonal no-floor argument.

---

## T02 — dyadic cross gcd and exact lcm reciprocity

On one dyadic component put

\[
g=(n_1,n_2)\asymp G,
\qquad
n_1=ga,
\qquad
n_2=gb,
\qquad
(a,b)=1.
\tag{T2.1}
\]

Then

\[
a,b\asymp X:=P/G
\]

up to harmless dyadic constants, and

\[
\boxed{
L=[n_1,n_2]=gab\asymp P^2/G.
}
\tag{T2.2}
\]

For `(C,n_1n_2)=1`, additive reciprocity gives

\[
e_C(A\bar n_1)e_C(-A\bar n_2)
=
 e_{n_1}(-A\bar C)e_{n_2}(A\bar C)
 e\!\left(
 \frac AC\left(\frac1{n_1}-\frac1{n_2}\right)
 \right).
\tag{T2.3}
\]

Because `L/n_1=b` and `L/n_2=a`, the finite phases combine **exactly**:

\[
\boxed{
 e_{n_1}(-A\bar C)e_{n_2}(A\bar C)
 =e_L(A(a-b)\bar C).
}
\tag{T2.4}
\]

No pairwise-coprime assumption on `g,a,b` is needed; only `(a,b)=1`, which follows from dividing by the exact gcd.

The unit condition is unchanged:

\[
(C,n_1n_2)=1
\iff
(C,L)=1,
\tag{T2.5}
\]

because `n_1n_2` and their lcm have the same prime support.

`checker.py` verified the exact finite-phase identity and lcm formula in 101,620 + 3,600 deterministic finite cases.

---

## T03 — Archimedean reciprocity factor

Write

\[
B=A(a-b).
\]

The continuous factor in (T2.3) is

\[
e\!\left(-\frac{B}{CL}\right).
\tag{T3.1}
\]

On `C~P`, `|a-b|<<P/G`, `L~P^2/G`, and the hostile-certified numerator bound `|A|<=P^(2+o(1))` gives

\[
\frac{|B|}{CL}
\ll
\frac{P^{2+o(1)}(P/G)}{P(P^2/G)}
=P^{o(1)}.
\tag{T3.2}
\]

Every fixed normalized `C`-derivative has the same `P^{o(1)}` scale. Thus partial summation removes (T3.1), together with the inherited smooth dyadic modulus weight, at only subpower cost.

There is no hidden fast Archimedean oscillation and no additional physical-family restoration.

---

## T04 — direct primary-source audit of Irving Lemma 2.1

After the blind provisional was frozen, G554 directly read the cached primary text

`outputs/G483/sources/irving1301.6372.txt`, SHA-256

`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 2.1 states for integers `a,q`, `q>1`, and `Y<Z`:

\[
\sum_{Y<n\le Z\atop(n,q)=1}e_q(a\bar n)
\ll_\varepsilon
\left(
(a,q)\left(\frac{Z-Y}{q}+1\right)+q^{1/2}
\right)q^\varepsilon.
\tag{T4.1}
\]

Crucially, the printed lemma does **not** assume `(a,q)=1`.

Here the interval length is `P` and `L~P^2/G>=P^{1+o(1)}` on every effective dyadic component. Put

\[
D=(B,L).
\tag{T4.2}
\]

Since `D<=L`, (T4.1) safely implies

\[
D(P/L+1)+L^{1/2}
\ll \sqrt{DL}\,P^{o(1)}.
\]

Therefore, after partial summation,

\[
\boxed{
\sum_{C\asymp P\atop(C,L)=1}
V(C/P)e_L(B\bar C)e(-B/(CL))
\ll P^{o(1)}L^{1/2}D^{1/2}
}
\tag{T4.3}
\]

and hence

\[
\boxed{
\ll P^{1+o(1)}G^{-1/2}D^{1/2}.
}
\tag{T4.4}
\]

Thus G553's use of the incomplete reciprocal lemma is source-legal and pays the full nonprimitive numerator gcd explicitly.

---

## T05 — exact fixed-adversarial numerator gcd ledger

The central hostile issue is the average of

\[
D^{1/2}=(A(a-b),gab)^{1/2}.
\]

Since `(a,b)=1`,

\[
(a-b,ab)=1.
\tag{T5.1}
\]

Valuation by valuation this implies

\[
\boxed{
D\le (A,ab)\,(A(a-b),g).
}
\tag{T5.2}
\]

The checker verified (T5.2) in 1,445,068 finite adversarial tuples.

Define

\[
S_1=
\sum_{g\asymp G}
\sum_{a,b\asymp X}
(A,ab),
\tag{T5.3}
\]

\[
S_2=
\sum_{g\asymp G}
\sum_{a,b\asymp X\atop a\ne b}
(A(a-b),g).
\tag{T5.4}
\]

Dropping `(a,b)=1` only enlarges these sums.

### T05a — product gcd `S_1`

Use

\[
(A,ab)=\sum_{d\mid(A,ab)}\varphi(d).
\tag{T5.5}
\]

If `d|ab`, distribute each prime-power factor of `d` between divisors `d_1|a`, `d_2|b`, with `d_1d_2=d`. There are at most `tau(d)` such assignments. Any effective assignment has `d_i<<X`, since `a,b~X`. Therefore

\[
\#\{a,b\asymp X:d_1|a,d_2|b\}
\ll
\frac{X^2}{d_1d_2}
=
\frac{X^2}{d}.
\tag{T5.6}
\]

The endpoint `+1` terms are absorbed because effective `d_i` are at most a fixed multiple of `X`, so `X/d_i+1<<X/d_i`.

Hence

\[
S_1
\ll
G X^2
\sum_{d|A}\frac{\varphi(d)\tau(d)}d
\ll
G X^2 P^{o(1)}
=
\boxed{\frac{P^{2+o(1)}}G}.
\tag{T5.7}
\]

### T05b — difference gcd `S_2` and the hostile floor term

Expand the gcd:

\[
(A(a-b),g)
=
\sum_{d\mid g\atop d\mid A(a-b)}\varphi(d).
\tag{T5.8}
\]

Put

\[
h=d/(d,A).
\]

Then `d|A(a-b)` implies

\[
h|a-b.
\tag{T5.9}
\]

Because this is the **off-diagonal** component `a!=b`, there is no diagonal residue family. If `h` exceeds the interval diameter, there are no solutions. In the effective range,

\[
\boxed{
\#\{a,b\asymp X:a\ne b,\ h|a-b\}
\ll X^2/h.
}
\tag{T5.10}
\]

This is the exact place where a spurious `+X` restoration would destroy the clean ledger; it is absent because the zero difference was removed first.

Summing `g~G` divisible by `d` costs `O(G/d+1)`. Therefore

\[
S_2
\ll
GX^2
\sum_{d\le2G}\frac{\varphi(d)(d,A)}{d^2}
+
X^2
\sum_{d\le2G}\frac{\varphi(d)(d,A)}d.
\tag{T5.11}
\]

For the first divisor sum, standard divisor expansion of `(d,A)` gives only `P^{o(1)}` (at worst polylogarithmic/divisor-function growth).

For the second, use `varphi(d)/d<=1` and

\[
\sum_{d\le2G}(d,A)
=
\sum_{e|A}\varphi(e)\#\{d\le2G:e|d\}
\ll GP^{o(1)}.
\tag{T5.12}
\]

Thus

\[
\boxed{
S_2\ll GX^2P^{o(1)}
=\frac{P^{2+o(1)}}G.
}
\tag{T5.13}
\]

`checker.py` separately verified the off-diagonal congruence/no-floor geometry over 1,848 finite interval/modulus cases.

### T05c — combine the two gcd factors

From (T5.2) and Cauchy,

\[
\sum_{g\asymp G}\sum_{a,b\asymp X\atop a\ne b}D^{1/2}
\le (S_1S_2)^{1/2}
\ll
\boxed{\frac{P^{2+o(1)}}G}.
\tag{T5.14}
\]

This pays the fixed adversarial numerator arithmetic exactly enough for the target. No primitivity or genericity of `A` is used.

---

## T06 — internal product multiplicities and final dyadic bound

The opened coefficient is

\[
\gamma_{n_1}\overline{\gamma_{n_2}}.
\]

For balanced `l,m~P^(1/2)`, every integer `n~P` has only divisor-function many representations `n=lm`; divisor-bounded Type-II arrays therefore give

\[
|\gamma_n|=P^{o(1)}.
\tag{T6.1}
\]

No factor `P^theta` is restored by product compression on this **positive dyadic component**.

Multiplying the pair ledger (T5.14) by the reciprocal completion factor from (T4.4) gives

\[
\boxed{
\mathcal M_G^{off}
\ll
P^{1+o(1)}G^{-1/2}
\cdot
P^{2+o(1)}G^{-1}
=
P^{3+o(1)}G^{-3/2}.
}
\tag{T6.2}
\]

This is exactly the G554 task target.

---

## T07 — deletion threshold

Let

\[
G\ge P^{1/6+\varepsilon}
\]

with fixed `epsilon>0`. Then

\[
3-\frac32\left(\frac16+\varepsilon\right)
=
\frac{11}{4}-\frac32\varepsilon.
\tag{T7.1}
\]

Hence

\[
\boxed{
\mathcal M_G^{off}
\ll
P^{11/4-(3/2)\varepsilon+o(1)}.
}
\tag{T7.2}
\]

The dyadic `G` sum costs only `P^{o(1)}`. Thus all cross-product-gcd layers above the fixed threshold satisfy the G540 sufficient second-moment target with

\[
\boxed{\delta=3\varepsilon/2}.
\]

The checker verifies the exact exponent identity for multiple rational positive `epsilon` values.

---

## T08 — physical-modulus enlargement and exceptional-layer audit

### Physical family

Route214/G501 first freezes the short/cofactor packet and removes/bounds the modulus scalar and finite-character twist. For fixed short parameters the map to the transformed modulus `C` is injective and the Type-II coefficient arrays are independent of `C`.

Since G554 is now estimating a **positive second moment**, the sparse physical family can be enlarged monotonically:

\[
\sum_{C\in\mathcal C_{phys}}|W_C|^2
\le
\sum_{C\asymp P}|W_C|^2.
\tag{T8.1}
\]

The lcm reciprocity argument is performed only after this legal theorem-facing enlargement.

### Coprimality / nonunits

Original inverses already impose `(C,lm)=1`. After opening the square this is `(C,n_1n_2)=1`, exactly equivalent to `(C,L)=1`. Irving Lemma 2.1 sums only over units, so no nonunit term is manufactured or discarded.

### Principal / zero / prime powers / nonprimitive packet layers

The large-cross-gcd lemma acts only on the balanced **off-zero Type-II** object already isolated by Route214/G501. It does not absorb:

- the principal term;
- zero-frequency centered pieces;
- numerator descents/nonprimitive layers;
- prime-power replacements;
- physical endpoint/diagonal repairs.

Those retain their existing hostile-certified ledgers. The only nonprimitive issue inside G554 itself is the gcd `(B,L)`, and that is paid explicitly in T04--T05.

### Möbius/kappa signs

At the G540 second-moment stage the theorem target is already positive. G554 does not invent signed cancellation after squaring. Arbitrary divisor-bounded coefficient signs are retained up to the reciprocal `C` sum, which is estimated oscillatory; only then are product-pair coefficients bounded absolutely.

---

## T09 — post-freeze comparison with G553 and maintained routes

After the provisional freeze, G554 opened:

- G553 RESULT, SHA-256 `5358dc89eadf473e9214db470ad450498fa169144f7173f5b772e71addc8b028`;
- G553 TRACE, SHA-256 `90d5acdf4aad4bfeb71cccdbea8b53d3bcf91a9f7720be16e10f3a0e317b25a4`;
- Route239, SHA-256 `5d48e9b9ceb25998c5d3b66f643799fb53b82e032aa773f21b16cd88cd094ba3`;
- Route240, SHA-256 `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

The independent G554 provisional and G553 agree on:

1. exact lcm conductor `P^2/G`;
2. the nonprimitive reciprocal completion factor;
3. the fixed-adversarial numerator gcd split;
4. the off-diagonal no-floor difference count;
5. `P^(2+o(1))/G` weighted pair mass;
6. final `P^(3+o(1))G^(-3/2)` component bound;
7. threshold `G>=P^(1/6+epsilon)` and `delta=3epsilon/2`;
8. component-only scope.

G553's final proof uses the cleaner `S_1,S_2` Cauchy ledger; G554 adopts that explicit presentation in the final result rather than the compressed combined-gcd sentence in its provisional.

No mathematical repair to G553's large-cross-gcd lemma was found.

G554 did **not** independently audit G553's separate Type-II-imbalance or internal `(l,m)`-gcd reductions, because they are outside this task.

---

## T10 — classification

- hostile-certified Route214/G501 starting packet: **imported certified input**;
- G540/G541 second-moment target: **imported independent project input**;
- lcm reciprocity: **proved_lemma / finite_verified**;
- Irving Lemma 2.1 nonprimitive interface: **primary-source verified literature input**;
- Archimedean weight control: **proved_lemma**;
- fixed-adversarial numerator gcd ledger: **proved_lemma / finite guardrails**;
- product multiplicity restoration: **proved elementary bound**;
- `M_G^off << P^(3+o(1))G^(-3/2)`: **PASS — independently hostile-replayed component lemma**;
- deletion of `G>=P^(1/6+epsilon)`: **PASS component reduction with `delta=3epsilon/2`**;
- whole balanced I30 second moment: **OPEN**;
- small-cross-gcd core: **OPEN**;
- Goldbach conjecture: **OPEN**.

No Lean/lake and no push.
